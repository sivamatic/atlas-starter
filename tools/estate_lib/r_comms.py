"""Renderers for conversations: e-mail (.eml), Slack-style chat export (JSON) and meeting transcripts (.vtt/.txt)."""
from __future__ import annotations

import datetime as dt
import email.policy
import email.utils
import json
import re
from email.message import EmailMessage

from .core import stable_int, to_datetime
from .helpers import slug


def email_domain(est) -> str:
    dom = est.meta.get("email_domain")
    if dom:
        return str(dom)
    word = re.sub(r"[^a-z0-9]", "", est.company.split()[0].lower()) or "company"
    return "%s.example" % word


def persona_by_key(est, key):
    key = str(key).strip()
    for p in est.personas:
        if str(p.get("id")) == key or str(p.get("name")) == key:
            return p
    return None


def address(est, who) -> tuple:
    """persona id | 'Name' | 'Name <a@b>' | 'a@b' -> (display name, email)."""
    s = str(who).strip()
    name, addr = email.utils.parseaddr(s)
    if addr and "@" in addr:
        return (name or addr.split("@")[0].replace(".", " ").title(), addr)
    p = persona_by_key(est, s)
    if p:
        nm = str(p.get("name") or s)
        return nm, str(p.get("email") or "%s@%s" % (slug(nm), email_domain(est)))
    if "@" in s:
        return s.split("@")[0].replace(".", " ").title(), s
    return s, "%s@%s" % (slug(s) or "unknown", email_domain(est))


def _addr_list(est, v) -> list:
    if not v:
        return []
    items = v if isinstance(v, (list, tuple)) else [x for x in re.split(r"[;,]\s*", str(v)) if x.strip()]
    return [address(est, x) for x in items]


def _fmt(pairs) -> str:
    return ", ".join(email.utils.formataddr(p) for p in pairs)


def _role(est, who) -> str:
    p = persona_by_key(est, who)
    return str(p.get("role", "")) if p else ""


def signature(est, who, n: int) -> str:
    name, addr = address(est, who)
    role = _role(est, who)
    area = ("206", "312", "415", "512", "617", "646")[n % 6]
    lines = ["", "--", name]
    if role:
        lines.append(role)
    lines.append(est.company)
    if n % 3 != 2:
        lines.append("T: +1 %s-555-01%02d" % (area, n % 100))
    if n % 4 == 0:
        lines.append("Pronouns: %s" % ("she/her", "he/him", "they/them")[n % 3])
    if n % 5 == 1:
        lines = ["", "Sent from my phone"]
    return "\n".join(lines)


def disclaimer(est) -> str:
    return ("\n\n" + "-" * 70 + "\nCONFIDENTIALITY NOTICE: This e-mail and any attachments are confidential and intended"
            " solely for the use of the addressee(s). If you are not the intended recipient, please notify the sender "
            "immediately by replying to this message and delete it from your system. Any unauthorised use, "
            "disclosure, copying or distribution is strictly prohibited. %s accepts no liability for any damage "
            "caused by any virus transmitted by this e-mail. Please consider the environment before printing this "
            "e-mail.\n" % est.company + "-" * 70)


def _quote(prev_text: str, prev_from, prev_at: dt.datetime, prev_to, subject: str, outlook: bool) -> str:
    name, addr = prev_from
    if outlook:
        head = ("\n\n________________________________\nFrom: %s <%s>\nSent: %s\nTo: %s\nSubject: %s\n\n"
                % (name, addr, prev_at.strftime("%A, %B %d, %Y %I:%M %p").replace(" 0", " "), _fmt(prev_to),
                   subject))
        return head + prev_text
    head = "\n\nOn %s, %s <%s> wrote:\n" % (prev_at.strftime("%a, %b %d, %Y at %I:%M %p").replace(" 0", " "),
                                           name, addr)
    return head + "\n".join(("> " + ln) if ln else ">" for ln in prev_text.split("\n"))


def render_email_thread(thread: dict, est, kinds: set, get_attachment) -> list:
    """-> [(file name, eml bytes, text chars)] one .eml per message, each quoting the chain before it."""
    tid = str(thread.get("id"))
    subject = str(thread.get("subject") or thread.get("channel") or tid)
    msgs = [m for m in (thread.get("messages") or []) if isinstance(m, dict)]
    outlook = stable_int("mailstyle", tid) % 2 == 0
    heavy = "boilerplate-heavy" in kinds or "long-thread-low-signal" in kinds
    tz_unknown = "timezone-ambiguity" in kinds
    dom = email_domain(est)
    out = []
    prev = None
    ids = []
    for i, m in enumerate(msgs):
        sender = address(est, m.get("from", "unknown"))
        to = _addr_list(est, m.get("to")) or [("", "helpdesk@%s" % dom)]
        cc = _addr_list(est, m.get("cc"))
        at = to_datetime(m.get("at"), dt.datetime.combine(est.as_of, dt.time(9, 0), tzinfo=dt.timezone.utc))
        n = stable_int("sig", sender[1])
        body = str(m.get("body") or "").rstrip()
        internal = sender[1].endswith("@" + dom)
        text = body + "\n" + signature(est, m.get("from", ""), n)
        if heavy or (internal and n % 2 == 0):
            text += disclaimer(est)
        if not internal and heavy:
            text = ("CAUTION: This email originated from outside of the organization. Do not click links or open "
                    "attachments unless you recognize the sender and know the content is safe.\n\n") + text
        subj = m.get("subject") or (subject if i == 0 else ("RE: " if not m.get("forward") else "FW: ") + subject)
        if prev is not None and not m.get("no_quote"):
            text += _quote(prev["text"], prev["from"], prev["at"], prev["to"], prev["subject"], outlook)
        msg = EmailMessage(policy=email.policy.SMTP)
        msg["From"] = email.utils.formataddr(sender)
        msg["To"] = _fmt(to)
        if cc:
            msg["Cc"] = _fmt(cc)
        msg["Subject"] = str(subj)
        if tz_unknown:
            msg["Date"] = email.utils.format_datetime(at.replace(tzinfo=None))     # "-0000": local time unknown
        else:
            msg["Date"] = email.utils.format_datetime(at)
        mid = "<%x.%s@%s>" % (stable_int("mid", tid, i), tid.lower(), sender[1].split("@")[1])
        msg["Message-ID"] = mid
        if ids:
            msg["In-Reply-To"] = ids[-1]
            msg["References"] = " ".join(ids[-8:])
        if outlook:
            msg["Thread-Topic"] = subject
            msg["X-MS-Has-Attach"] = "yes" if m.get("attachments") else ""
            msg["X-Mailer"] = "Microsoft Outlook 16.0"
        if thread.get("_acl"):
            msg["X-Atlas-ACL"] = ", ".join(thread["_acl"])
        msg["MIME-Version"] = "1.0"
        # 8bit, not quoted-printable: QP soft line breaks split words and addresses (as=\r\n        # mple.com), which breaks naive grep-style scanners and PII checks on the raw file.
        msg.set_content(text, cte="8bit")
        for att in (m.get("attachments") or []):
            got = get_attachment(att)
            if got:
                fname, mime, data = got
                maintype, subtype = mime.split("/", 1)
                msg.add_attachment(data, maintype=maintype, subtype=subtype, filename=fname)
        _fix_boundaries(msg, "%s-%d" % (tid, i))
        raw = msg.as_bytes()
        out.append(("%02d.eml" % (i + 1), raw, len(text)))
        ids.append(mid)
        prev = {"text": text, "from": sender, "at": at, "to": to, "subject": str(subj)}
    return out


def _fix_boundaries(msg, key: str):
    for k, part in enumerate(msg.walk()):
        if part.is_multipart():
            part.set_boundary("===============%019d==" % (stable_int("boundary", key, k) % 10 ** 19))


def render_doc_email(doc, est, get_attachment) -> bytes:
    """A document that lives only as an e-mail attachment (the 'it's in someone's inbox' problem)."""
    owner = str(doc.fm.get("owner") or "")
    groups = doc.acl or ["all-staff"]
    thread = {"id": doc.id, "subject": "FW: %s (%s)" % (doc.title, doc.fm.get("version", "")), "_acl": list(doc.acl),
              "messages": [{"from": owner or "noreply", "to": ["%s@%s" % (g, email_domain(est)) for g in groups],
                            "at": "%sT08:30:00+00:00" % doc.effective.isoformat(),
                            "body": "Hi all,\n\nPlease find attached the %s, version %s, effective %s. Replace any"
                                    " earlier copies you have saved locally.\n\nThanks," % (
                                        doc.title, doc.fm.get("version", ""), doc.effective.isoformat()),
                            "attachments": [doc.id]}]}
    return render_email_thread(thread, est, est.defect_kinds(doc.defects), get_attachment)[0][1]


# ---------------------------------------------------------------- Slack-style export

def slack_uid(name: str) -> str:
    return "U0%08X" % (stable_int("slack", name) % 0xFFFFFFFF)


def _slack_text(est, text: str) -> str:
    def mention(m):
        p = persona_by_key(est, m.group(1))
        return "<@%s>" % slack_uid(str(p.get("name"))) if p else m.group(0)
    text = re.sub(r"(?<![\w.])@([A-Za-z][\w.-]*)", mention, text)
    text = re.sub(r"(?<![<|])(https?://[^\s>]+)", r"<\1>", text)
    return text


def render_chat(threads: list, est, kinds_for) -> dict:
    """threads (kind=chat) -> {relative path: (json bytes, sources, defects, text chars)}."""
    channels, users, days = {}, {}, {}
    for th in threads:
        ch = str(th.get("channel") or th.get("subject") or "general").lstrip("#").lower().replace(" ", "-")
        msgs = [m for m in (th.get("messages") or []) if isinstance(m, dict)]
        threaded = bool(th.get("threaded"))
        first_ts = {}
        for i, m in enumerate(msgs):
            who = m.get("from", "unknown")
            name = address(est, who)[0]
            uid = slack_uid(name)
            users.setdefault(uid, {"name": name, "role": _role(est, who)})
            at = to_datetime(m.get("at"), dt.datetime.combine(est.as_of, dt.time(9, 0), tzinfo=dt.timezone.utc))
            at_utc = at.astimezone(dt.timezone.utc)
            ts = "%d.%06d" % (int(at_utc.timestamp()), stable_int("ts", th.get("id"), i) % 1000000)
            first_ts[i] = ts
            entry = {"client_msg_id": "%08x-%04x-%04x-%04x-%012x" % (
                stable_int("cm", th.get("id"), i) % 16 ** 8, i, 0x4000 | stable_int("a", i) % 0xfff,
                0x8000 | stable_int("b", th.get("id")) % 0x3fff, stable_int("c", th.get("id"), i) % 16 ** 12),
                "type": "message", "text": _slack_text(est, str(m.get("body") or "")), "user": uid, "ts": ts,
                "team": "T0ESTATE1", "user_team": "T0ESTATE1", "source_team": "T0ESTATE1",
                "user_profile": {"real_name": name, "display_name": name.split()[0].lower(),
                                 "first_name": name.split()[0], "name": slug(name)}}
            reply_to = m.get("reply_to")
            if threaded and i > 0 and reply_to is None:
                reply_to = 0
            if reply_to is not None and int(reply_to) in first_ts:
                entry["thread_ts"] = first_ts[int(reply_to)]
                entry["parent_user_id"] = slack_uid(address(est, msgs[int(reply_to)].get("from"))[0])
            if m.get("edited"):
                entry["edited"] = {"user": uid, "ts": "%d.000000" % (int(at_utc.timestamp()) + 95)}
            if m.get("reactions"):
                entry["reactions"] = [{"name": str(r), "users": [uid], "count": 1} for r in m["reactions"]]
            if m.get("attachments"):
                entry["files"] = [{"id": "F0%08X" % (stable_int("file", a) % 0xFFFFFFFF), "name": "%s" % a,
                                   "title": str(a), "mimetype": "application/pdf", "filetype": "pdf",
                                   "url_private": "https://files.slack.example/files-pri/T0ESTATE1/%s" % a}
                                  for a in m["attachments"]]
            day = at_utc.date().isoformat()
            key = "%s/%s.json" % (ch, day)
            rec = days.setdefault(key, {"msgs": [], "sources": set(), "defects": set()})
            rec["msgs"].append(entry)
            rec["sources"].add(str(th.get("id")))
            rec["defects"].update(str(x) for x in (th.get("defects") or []))
            info = channels.setdefault(ch, {"members": set(), "created": int(at_utc.timestamp()), "creator": uid,
                                            "purpose": str(th.get("purpose") or ""), "first_day": key,
                                            "acls": {}})
            info["acls"][str(th.get("id"))] = tuple(th.get("_acl") or ())
            info["members"].add(uid)
            info["created"] = min(info["created"], int(at_utc.timestamp()))
    # thread metadata on parents
    for rec in days.values():
        by_ts = {e["ts"]: e for e in rec["msgs"]}
        for e in rec["msgs"]:
            if "thread_ts" in e and e["thread_ts"] in by_ts:
                p = by_ts[e["thread_ts"]]
                p.setdefault("thread_ts", p["ts"])
                p["reply_count"] = p.get("reply_count", 0) + 1
                p.setdefault("reply_users", [])
                if e["user"] not in p["reply_users"]:
                    p["reply_users"].append(e["user"])
                p["latest_reply"] = max(p.get("latest_reply", "0"), e["ts"])
        rec["msgs"].sort(key=lambda e: e["ts"])
    acl = {c: _channel_acl(v["acls"].values()) for c, v in channels.items()}
    out = {}
    for key, rec in sorted(days.items()):
        data = json.dumps(rec["msgs"], indent=4, ensure_ascii=False).encode("utf-8")
        chars = sum(len(e["text"]) for e in rec["msgs"])
        out[key] = (data, sorted(rec["sources"]), sorted(rec["defects"]), chars, acl[key.split("/")[0]])
    users_json = [{"id": uid, "team_id": "T0ESTATE1", "name": slug(u["name"]), "deleted": False,
                   "real_name": u["name"], "tz": "America/Los_Angeles",
                   "profile": {"title": u["role"], "real_name": u["name"], "display_name": u["name"].split()[0].lower(),
                               "email": "%s@%s" % (slug(u["name"]), email_domain(est))},
                   "is_bot": False} for uid, u in sorted(users.items())]
    chans = [{"id": "C0%08X" % (stable_int("chan", c) % 0xFFFFFFFF), "name": c, "created": v["created"],
              "creator": v["creator"], "is_archived": False, "is_general": c == "general",
              "members": sorted(v["members"]), "topic": {"value": "", "creator": "", "last_set": 0},
              "purpose": {"value": v["purpose"], "creator": v["creator"] if v["purpose"] else "", "last_set": 0},
              **({"acl": acl[c]} if acl[c] else {})}
             for c, v in sorted(channels.items())]
    out["users.json"] = (json.dumps(users_json, indent=4, ensure_ascii=False).encode("utf-8"), [], [], 0, [])
    out["channels.json"] = (json.dumps(chans, indent=4, ensure_ascii=False).encode("utf-8"), [], [], 0, [])
    return out


def _channel_acl(acls) -> list:
    """One channel holds several threads. Its acl is the groups EVERY thread allows; if any thread has no
    acl the channel has none either, so nothing is shown to more people than its strictest thread allows."""
    acls = list(acls)
    if not acls or not all(acls):
        return []
    return sorted(set.intersection(*(set(a) for a in acls)))


# ---------------------------------------------------------------- transcripts

def _speaker_name(est, tr, key) -> str:
    for s in tr.get("speakers") or []:
        if isinstance(s, dict) and str(s.get("id")) == str(key):
            return str(s.get("name") or key)
    p = persona_by_key(est, key)
    return str(p.get("name")) if p else str(key)


def _ts(sec: float) -> str:
    ms = int(round(sec * 1000))
    return "%02d:%02d:%02d.%03d" % (ms // 3600000, ms // 60000 % 60, ms // 1000 % 60, ms % 1000)


def render_transcript(tr: dict, est) -> tuple:
    """-> (vtt bytes, txt bytes, text chars). VTT is Teams-style with voice tags; TXT is a Zoom-style log."""
    turns = [t for t in (tr.get("turns") or []) if isinstance(t, dict)]
    start = to_datetime(tr.get("at"), dt.datetime.combine(est.as_of, dt.time(15, 0), tzinfo=dt.timezone.utc))
    vtt = ["WEBVTT", ""] + (["NOTE acl: " + ", ".join(tr["_acl"]), ""] if tr.get("_acl") else [])
    txt = [str(tr.get("title") or tr.get("id")), start.strftime("%B %d, %Y, %I:%M%p").replace(" 0", " ") + " UTC",
           "", ]
    tid = str(tr.get("id"))
    chars = 0
    for i, t in enumerate(turns):
        name = _speaker_name(est, tr, t.get("speaker", "Unknown"))
        t0 = float(t.get("t") or 0)
        words = str(t.get("text") or "").split()
        nxt = float(turns[i + 1].get("t") or t0) if i + 1 < len(turns) else None
        dur = max(1.2, len(words) / 2.6)
        if nxt is not None and nxt > t0:
            dur = min(dur, max(0.8, nxt - t0 - 0.12))
        chunks = [words[j:j + 14] for j in range(0, len(words), 14)] or [[]]
        per = dur / len(chunks)
        for c, chunk in enumerate(chunks):
            cue_id = "%08x-%04x-%04x-%04x-%012x/%d-%d" % (
                stable_int("cue", tid) % 16 ** 8, stable_int("c1", tid) % 16 ** 4, 0x4000 | i % 0xfff,
                0x8000 | c, stable_int("c2", tid, i) % 16 ** 12, i * 10 + c, 0)
            vtt += [cue_id, "%s --> %s" % (_ts(t0 + c * per), _ts(t0 + (c + 1) * per)),
                    "<v %s>%s</v>" % (name, " ".join(chunk)), ""]
        stamp = (start + dt.timedelta(seconds=t0)).strftime("%H:%M:%S")
        txt += ["[%s] %s" % (name, stamp), " ".join(words), ""]
        chars += len(" ".join(words))
    return "\n".join(vtt).encode("utf-8"), "\n".join(txt).encode("utf-8"), chars
