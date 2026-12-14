"""Look for real data before it leaves your laptop: personal data, internal names and secrets.

The course rule is "no real work data, ever". Your pod pack, examples and recordings must be
synthetic look-alikes. This scan catches the common slips:

  email      an address outside the reserved test domains: example.com / .org / .net (and their subdomains)
             and anything ending in .example, .test or .invalid (RFC 2606)
             (git@github.com style SSH remotes are not emails and are allowed)
  phone      phone numbers, including Indian mobiles with or without +91 (US 555-01xx numbers are fictional and allowed)
  national-id  Aadhaar-like (NNNN NNNN NNNN) and SSN-like (NNN-NN-NNNN) numbers
  account    an account, loan, card or IBAN label followed by a number of 8 or more digits
  hostname   internal host names: *.corp, *.internal, *.local, *.lan, *.intranet
             (in .py files only inside a string, so code such as settings.local is not a finding)
  secret     API keys: sk-..., AKIA..., ghp_..., github_pat_..., xoxb-..., lab_... (course lab key),
             and private key blocks (-----BEGIN ... PRIVATE KEY-----)

It scans every file git tracks (plus new files git does not ignore), and always recordings/tape.json
and examples/. Binary files and files over 2 MB are skipped.

  python tools/scan_data.py                 scan this repo; exit 0 = clean, 1 = findings, 2 = setup error
  python tools/scan_data.py path/to/file    scan only these files or folders

A finding prints as file:line: kind: value. Secrets are masked in the output.
False alarm? Add a line to .scan-data-allow (or pass --allow FILE):
  value <regex>     ignore findings whose value matches the regex, e.g.  value ^support@meridian\\.example$
  file <glob>       skip files that match the glob, e.g.  file docs/old-notes/*.md
Lines starting with # are comments. Keep the list short, and say why in a comment.
"""
import argparse
import fnmatch
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ALLOW_FILE = ".scan-data-allow"
MAX_BYTES = 2_000_000
SKIP_DIRS = {".git", ".venv", ".venv-x64", "__pycache__", ".pytest_cache", "node_modules", "var", "reports"}
SKIP_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".pdf", ".zip", ".gz", ".whl", ".pyc",
                 ".mp3", ".mp4", ".wav", ".woff", ".woff2", ".ttf", ".db", ".sqlite"}

PATTERNS = [
    ("email", re.compile(r"(?<![\w.+-])[A-Za-z0-9._%+-]+@([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,})\b")),
    ("phone", re.compile(r"(?<![\w.+-])(?:\+\d{1,3}[ .-]?)?(?:\(\d{3}\)\s?|\d{3}[ .-])\d{3}[ .-]\d{4}(?![\w-])"
                         r"|(?<![\w.])\+91[ -]?[6-9]\d{4}[ -]?\d{5}(?!\d)"
                         r"|(?<![\w.+/-])0?[6-9]\d{4}[ -]?\d{5}(?![\w-])"
                         r"|(?<![\w.])\+\d{2,3}(?:[ -]\d{2,5}){2,4}(?![\w-])")),
    ("national-id", re.compile(r"(?<![\w-])\d{3}-\d{2}-\d{4}(?![\w-])|(?<![\w-])(?<!\d )[2-9]\d{3} \d{4} \d{4}(?![\w-])(?! \d)")),
    ("account", re.compile(r"(?i)\b(?:account|acct|a/c|loan|card|iban)\b[\s\w.#:/-]{0,20}?\b[A-Z]{0,4}\d[\d -]{6,30}\d\b")),
    ("hostname", re.compile(r"(?i)\b(?:[a-z0-9-]+\.)+(?:corp|internal|local|lan|intranet)\b(?![.\w-]*\.[a-z]{2,}\b)")),
    ("secret", re.compile(r"\b(?:sk-(?:proj-|ant-)?[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{36}"
                          r"|github_pat_[A-Za-z0-9_]{40,}|xox[abprs]-[A-Za-z0-9-]{10,}|lab_[A-Za-z0-9_-]{20,})"
                          r"|-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----")),
]

SAFE_EMAIL_DOMAINS = ("example.com", "example.org", "example.net", "users.noreply.github.com")
RESERVED_TLDS = {"example", "test", "invalid"}
# Allowed everywhere: standard placeholders that are never real data.
DEFAULT_ALLOW = [
    re.compile(r"^(?:\+1[ .-]?)?(?:\(\d{3}\)\s?|\d{3}[ .-])555[ .-]01\d\d$"),  # US fictional range 555-0100..0199
    re.compile(r"(?i)^[a-z0-9-]+(?:\.[a-z0-9-]+)*\.svc\.cluster\.local$"),  # Kubernetes service DNS
    re.compile(r"(?i)^host\.docker\.internal$"),                          # Docker's name for the host machine
    re.compile(r"(?i)^git@(?:github\.com|gitlab\.com|bitbucket\.org|ssh\.dev\.azure\.com)$"),  # SSH git remotes
]


def mask(kind: str, value: str) -> str:
    if kind == "secret" and "PRIVATE KEY" in value:
        return value  # only the header line is matched; the key itself is never printed
    return value[:6] + "..." + value[-2:] if kind == "secret" and len(value) > 10 else value


def _in_string(line: str, pos: int) -> bool:
    """True if pos sits inside a '...' or "..." on this line. Good enough for code: names, not parsing."""
    quote = None
    for ch in line[:pos]:
        if quote and ch == quote:
            quote = None
        elif not quote and ch in "'\"":
            quote = ch
    return quote is not None


def load_allow(path: Path) -> tuple[list, list]:
    values, files = [], []
    if not path.is_file():
        return values, files
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        kind, _, rest = line.partition(" ")
        rest = rest.strip()
        if kind == "value" and rest:
            try:
                values.append(re.compile(rest))
            except re.error as e:
                raise SystemExit("scan_data: %s:%d: bad regex: %s" % (path, n, e))
        elif kind == "file" and rest:
            files.append(rest.replace("\\", "/"))
        else:
            raise SystemExit("scan_data: %s:%d: expected 'value <regex>' or 'file <glob>'" % (path, n))
    return values, files


def _git_files(root: Path) -> list[str] | None:
    try:
        out = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=root,
                             capture_output=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return None
    if out.returncode != 0:
        return None
    return [p for p in out.stdout.decode("utf-8", "replace").split("\0") if p]


def _walk(root: Path, start: Path) -> list[str]:
    if start.is_file():
        return [start.relative_to(root).as_posix()]
    found = []
    for dirpath, dirnames, filenames in os.walk(start):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        found += [(Path(dirpath) / f).relative_to(root).as_posix() for f in filenames]
    return found


def list_files(root: Path, paths: list[str] | None = None) -> list[str]:
    if paths:
        return sorted({f for p in paths for f in _walk(root, (root / p).resolve())})
    files = _git_files(root)
    files = set(files if files is not None else _walk(root, root))
    for extra in ("recordings/tape.json", "examples"):
        if (root / extra).exists():
            files |= set(_walk(root, root / extra))
    return sorted(f for f in files if not set(Path(f).parts[:-1]) & SKIP_DIRS)


def safe_email(address: str) -> bool:
    """True for a reserved test address (example.com/.org/.net, *.example, *.test, *.invalid) or a git SSH remote."""
    domain = address.rsplit("@", 1)[-1].lower()
    if domain.rsplit(".", 1)[-1] in RESERVED_TLDS or any(domain == d or domain.endswith("." + d) for d in SAFE_EMAIL_DOMAINS):
        return True
    return any(p.search(address) for p in DEFAULT_ALLOW)


def _allowed(kind: str, value: str, allow_values: list) -> bool:
    if kind == "email" and safe_email(value):
        return True
    return any(p.search(value) for p in DEFAULT_ALLOW + allow_values)


def scan_text(text: str, allow_values: list | None = None, code: bool = False):
    """Yield (line_number, kind, value) for every finding in text.

    code=True (a .py file): a host name only counts inside a string literal, so attribute access
    such as request.local or self.settings.internal is not reported."""
    for n, line in enumerate(text.splitlines(), 1):
        for kind, pattern in PATTERNS:
            for m in pattern.finditer(line):
                if code and kind == "hostname" and not _in_string(line, m.start()):
                    continue
                value = m.group(0).strip()
                if not _allowed(kind, value, allow_values or []):
                    yield n, kind, value


def scan(root: Path, paths: list[str] | None = None, allow: Path | None = None) -> list[str]:
    """Return one "file:line: kind: value" string per finding."""
    root = Path(root).resolve()
    allow_values, allow_files = load_allow(allow if allow is not None else root / ALLOW_FILE)
    findings = []
    for rel in list_files(root, paths):
        p = root / rel
        if (p.suffix.lower() in SKIP_SUFFIXES or rel == ALLOW_FILE
                or any(fnmatch.fnmatch(rel, g) for g in allow_files)):
            continue
        try:
            if p.stat().st_size > MAX_BYTES:
                continue
            data = p.read_bytes()
        except OSError:
            continue
        if b"\0" in data[:4096]:
            continue
        for n, kind, value in scan_text(data.decode("utf-8", "replace"), allow_values, code=p.suffix.lower() == ".py"):
            findings.append("%s:%d: %s: %s" % (rel, n, kind, mask(kind, value)))
    return findings


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("paths", nargs="*", help="files or folders to scan (default: the whole repo)")
    p.add_argument("--root", default=str(ROOT), help="repo root (default: this repo)")
    p.add_argument("--allow", help="allowlist file (default: <root>/%s)" % ALLOW_FILE)
    a = p.parse_args(argv)
    root = Path(a.root).resolve()
    if not root.is_dir():
        print("scan_data: %s is not a folder" % root, file=sys.stderr)
        return 2
    findings = scan(root, a.paths or None, Path(a.allow) if a.allow else None)
    for f in findings:
        print(f)
    if findings:
        print("scan_data: %d finding(s). Replace them with synthetic look-alikes, or allowlist a false alarm "
              "in %s (see the top of tools/scan_data.py)." % (len(findings), ALLOW_FILE))
        return 1
    print("scan_data: clean (%d files)" % len(list_files(root, a.paths or None)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
