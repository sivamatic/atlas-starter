"""Check that this computer is ready for the course. Prints one line per check, then one summary line.

  python tools/doctor.py              all checks (the proxy check calls the network only if a key is set)
  python tools/doctor.py --offline    skip every network check

Paste the last line (it starts with "doctor:") in the course chat when you ask for help.
It never prints a key, a password or a database URL.

Results: ok = ready; info = optional, nothing to fix; warn = fine for now, read the hint; fail = fix this first;
skip = not checked.
Docker is optional. You use it for the Week 2 Postgres stretch (pg) and to build and run the container in Week 5; the graded tests don't need it.
"""
import argparse
import importlib
import json
import os
import shutil
import subprocess
import sys
import sysconfig
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAB_PROXY = "https://ai4e.phenome.app/api/lab/v1"
REQUIRED = {"fastapi": "fastapi", "uvicorn": "uvicorn", "pydantic": "pydantic", "httpx": "httpx", "pytest": "pytest",
            "yaml": "pyyaml",
            # live week 2: the estate engine (tools/estate.py) and ingest (atlas/ingest) read and write these formats
            "pypdf": "pypdf", "openpyxl": "openpyxl", "PIL": "Pillow", "fpdf": "fpdf2"}   # import name: pip name
# The same User-Agent Atlas sends (atlas/adapter.py), so this check sees what Atlas would see.
try:
    sys.path.insert(0, str(ROOT))
    from atlas.adapter import USER_AGENT
except Exception:   # an older or broken adapter.py must not stop the doctor
    USER_AGENT = "atlas-starter/0.6.0 (+https://github.com/sivamatic/atlas-starter)"
ARM64_TIP = ("this is an ARM64 Python, and Windows on ARM has no psycopg binary wheel and no ARM64 libpq. "
             "For the Postgres tests use an x64 Python venv: see README.md, 'Windows on ARM: Postgres'. Or use a codespace.")
DOCKER_NOTE = ("Docker is optional. You use it for the Week 2 Postgres stretch (pg) and to build and run the container "
               "in Week 5; the graded tests don't need it.")
X64_ON_WINDOWS_TIP = "in this venv run: python -m pip install \"psycopg[binary]\""


def build_platform() -> str:
    """What this Python was built for, e.g. win-arm64, win-amd64, linux-x86_64, macosx-11.0-arm64.

    platform.machine() can report the machine, not the interpreter: an x64 Python running under emulation on
    Windows on ARM is still x64, and needs x64 wheels."""
    return sysconfig.get_platform()


class Doctor:
    def __init__(self):
        self.results = []   # (name, status, short, detail)

    def add(self, name, status, short, detail=""):
        self.results.append((name, status, short, detail))
        print("%-10s %-4s %s%s" % (name, status, short, ("  " + detail) if detail else ""), flush=True)


def check_python(d):
    v = sys.version_info
    short = "%d.%d.%d" % v[:3]
    arch = build_platform()
    if v >= (3, 11):
        d.add("python", "ok", short + " " + arch)
    else:
        d.add("python", "fail", short, "Atlas needs Python 3.11 or later (" + arch + ")")


def check_deps(d):
    missing = []
    for module, package in REQUIRED.items():
        try:
            importlib.import_module(module)
        except Exception:
            missing.append(package)
    if missing:
        d.add("deps", "fail", "missing " + ",".join(missing), "run: python -m pip install -r requirements.txt")
    else:
        d.add("deps", "ok", "all installed")


def psycopg_impl():
    """Return (implementation or None, error text)."""
    try:
        import psycopg
        return psycopg.pq.__impl__, ""
    except ImportError as e:
        return None, str(e)


def check_ocr(d):
    """Optional. Ingest reads scans with --ocr replay by default (the estate's own transcripts), so no OCR engine
    is needed. --ocr tesseract (a stretch) needs the tesseract program on PATH."""
    if shutil.which("tesseract"):
        try:
            importlib.import_module("pytesseract")
            d.add("ocr", "ok", "tesseract found", "python -m atlas.ingest core --ocr tesseract works")
        except Exception:
            d.add("ocr", "info", "tesseract found, pytesseract missing", "for the stretch: python -m pip install pytesseract")
    else:
        d.add("ocr", "info", "no tesseract", "optional: ingest uses --ocr replay by default; tesseract is a stretch")


def check_psycopg(d):
    impl, err = psycopg_impl()
    if impl in ("binary", "c"):
        d.add("psycopg", "ok", impl)
    elif impl == "python":
        d.add("psycopg", "ok", "python", "uses the system libpq")
    elif err.startswith("No module named"):
        d.add("psycopg", "warn", "missing", "python -m pip install -r requirements.txt (needed from week 2)")
    else:
        build = build_platform()
        if build == "win-arm64":
            tip = ARM64_TIP
        elif build.startswith("win"):
            tip = X64_ON_WINDOWS_TIP
        else:
            tip = "install the Postgres client library (libpq), or: python -m pip install \"psycopg[binary]\""
        d.add("psycopg", "warn", "no libpq", "offline tests still pass; " + tip)


def check_docker(d):
    exe = shutil.which("docker")
    if not exe:
        hint = ("in a codespace Postgres already runs next to you; Docker is not needed" if os.environ.get("CODESPACES")
                else DOCKER_NOTE)
        d.add("docker", "info", "not installed", hint)
        return
    try:
        out = subprocess.run([exe, "info", "--format", "{{.ServerVersion}}"], capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.TimeoutExpired):
        d.add("docker", "info", "not running", DOCKER_NOTE)
        return
    if out.returncode == 0 and out.stdout.strip():
        d.add("docker", "ok", "running " + out.stdout.strip())
    else:
        d.add("docker", "info", "not running", DOCKER_NOTE)


def check_postgres(d, offline):
    url = os.environ.get("ATLAS_TEST_PG_URL", "")
    if not url:
        d.add("postgres", "skip", "not set", "set ATLAS_TEST_PG_URL to check it (week 2)")
        return
    p = urllib.parse.urlparse(url)
    where = "%s:%s" % (p.hostname or "?", p.port or 5432)
    if offline and p.hostname not in ("localhost", "127.0.0.1", "db"):
        d.add("postgres", "skip", "offline", where)
        return
    impl, _ = psycopg_impl()
    if impl is None:
        d.add("postgres", "warn", "no driver", "psycopg can't load, see the psycopg line")
        return
    try:
        import psycopg
        with psycopg.connect(url, connect_timeout=5) as conn:
            row = conn.execute("SELECT count(*) FROM pg_available_extensions WHERE name = 'vector'").fetchone()
    except Exception as e:
        d.add("postgres", "fail", "unreachable", "%s: %s (is the container up? docker compose up -d)" % (where, type(e).__name__))
        return
    if row and row[0]:
        d.add("postgres", "ok", "reachable", where + ", pgvector available")
    else:
        d.add("postgres", "fail", "no pgvector", where + " has no 'vector' extension; use the pgvector/pgvector image")


def check_proxy(d, offline):
    key = os.environ.get("LLM_API_KEY", "")
    base = os.environ.get("LLM_BASE_URL", "").rstrip("/")
    if not key:
        in_file = (ROOT / ".env").is_file() and any(
            line.strip().startswith("LLM_API_KEY=") and line.strip() != "LLM_API_KEY="
            for line in (ROOT / ".env").read_text(encoding="utf-8", errors="replace").splitlines())
        hint = ("LLM_API_KEY is in .env but not in your environment; Atlas reads environment variables" if in_file
                else "no key set; replay needs none. For the lab proxy see README, 'Use the course model proxy'")
        d.add("proxy", "skip", "no key", hint)
        return
    if not base:
        base = LAB_PROXY if key.startswith("lab_") else ""
    if not base:
        d.add("proxy", "warn", "no base url", "LLM_API_KEY is set but LLM_BASE_URL is empty")
        return
    host = urllib.parse.urlparse(base).hostname or "?"
    if offline:
        d.add("proxy", "skip", "offline", host)
        return
    req = urllib.request.Request(base + "/models", headers={"Authorization": "Bearer " + key, "User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            status = r.status
            body = json.loads(r.read().decode("utf-8") or "{}")
    except urllib.error.HTTPError as e:
        hints = {401: "the key was rejected: make a new one on the Account page",
                 402: "this month's budget is spent", 429: "rate limited: wait a minute",
                 403: "the site firewall (Cloudflare) refused this client. Check that atlas/adapter.py sends USER_AGENT, then tell the instructor"}
        d.add("proxy", "fail", "HTTP %d" % e.code, host + ": " + hints.get(e.code, "see README, 'Use the course model proxy'"))
        return
    except (urllib.error.URLError, OSError, ValueError) as e:
        d.add("proxy", "fail", "unreachable", "%s: %s" % (host, type(e).__name__))
        return
    models = [m.get("id") for m in body.get("data", []) if isinstance(m, dict)] if isinstance(body, dict) else []
    model = os.environ.get("LLM_MODEL", "")
    if model and models and model not in models:
        d.add("proxy", "warn", "200, model?", "%s: LLM_MODEL is not in the allowed list (%d models)" % (host, len(models)))
    else:
        d.add("proxy", "ok", "200", "%s, %d models" % (host, len(models)))


def check_replay(d):
    tape = ROOT / "recordings" / "tape.json"
    try:
        entries = len(json.loads(tape.read_text(encoding="utf-8")))
    except (OSError, ValueError) as e:
        d.add("replay", "fail", "no tape", "recordings/tape.json can't be read: %s" % type(e).__name__)
        return
    env = {**os.environ, "LLM_MODE": "replay"}
    try:
        out = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-m", "week0", "-k", "replay"],
                             cwd=ROOT, env=env, capture_output=True, text=True, timeout=180)
    except subprocess.TimeoutExpired:
        d.add("replay", "fail", "timeout", "the replay tests took over 3 minutes")
        return
    last = (out.stdout.strip().splitlines() or ["no output"])[-1]
    if out.returncode == 0:
        d.add("replay", "ok", "ok", "%d recordings; %s" % (entries, last))
    elif "TODO(week0)" in out.stdout or "NotImplementedError" in out.stdout:
        d.add("replay", "warn", "todo", "tests run; the week0 adapter TODO is not done yet (that is your first task)")
    else:
        d.add("replay", "fail", "failing", last)


def summary(d) -> str:
    counts = {s: sum(1 for r in d.results if r[1] == s) for s in ("ok", "info", "warn", "fail", "skip")}
    parts = ["%s %s" % (name, short if status == "ok" else status + ":" + short) for name, status, short, _ in d.results]
    return "doctor: %s | %d ok, %d info, %d warn, %d fail, %d skip" % (
        " | ".join(parts), counts["ok"], counts["info"], counts["warn"], counts["fail"], counts["skip"])


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--offline", action="store_true", help="skip every network check")
    a = p.parse_args(argv)
    d = Doctor()
    check_python(d)
    check_deps(d)
    check_ocr(d)
    check_psycopg(d)
    check_docker(d)
    check_postgres(d, a.offline)
    check_proxy(d, a.offline)
    check_replay(d)
    print()
    print(summary(d))
    return 1 if any(r[1] == "fail" for r in d.results) else 0


if __name__ == "__main__":
    sys.exit(main())
