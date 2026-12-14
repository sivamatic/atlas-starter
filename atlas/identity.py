"""Who is asking (provided, not a TODO). A stand-in for the API gateway.

SIMULATED: the caller puts their own name in the X-Atlas-User header.
We look that name up in data/users.json.

A real gateway checks a signed token instead.
The token comes from your identity provider and uses the OIDC and JWT standards.
The gateway reads the user's groups from that token.
Never trust a header that the user can type in production.

What IS real here:
  - Every request that reads data or takes an action carries a user.
  - That user's groups decide what retrieval may return and who may approve what.
"""
import json
from dataclasses import dataclass

from .config import ROOT


@dataclass(frozen=True)
class User:
    id: str
    name: str
    groups: tuple
    role: str = ""


def load_directory(path=ROOT / "data" / "users.json") -> dict:
    raw = json.loads(path.read_text(encoding="utf-8"))
    return {uid: User(uid, u["name"], tuple(u["groups"]), u.get("role", "")) for uid, u in raw.items()}


def lookup(directory: dict, header_value: str | None) -> User | None:
    return directory.get((header_value or "").strip().lower())
