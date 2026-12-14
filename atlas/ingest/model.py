"""The two things the pipeline passes around: a Doc (prose) and a Finding (a problem it noticed)."""
from dataclasses import dataclass, field


def tokens(text: str) -> int:
    """Estimated tokens: characters / 4. Good enough for budgets and cost; a real tokenizer differs by ~10-20%."""
    return (len(text) + 3) // 4


@dataclass
class Doc:
    """One piece of prose on its way to the knowledge base.

    id      the source id (kb-vpn-drops). Copies of one document in several formats share it.
    fmt     where this copy came from: md, wiki, pdf, scan, docx, email, attachment, chat, transcript
    text    markdown-ish text: "## " starts a section
    meta    owner, version, effective, status, supersedes, kind (from the document catalogue, not the file)
    acl     the groups that may read it. Empty means nobody: deny by default.
    """
    id: str
    title: str
    fmt: str
    path: str
    text: str
    meta: dict = field(default_factory=dict)
    acl: list = field(default_factory=list)
    dropped: str = ""            # why it is not in the curated KB ("" = kept)
    conflicts_with: list = field(default_factory=list)

    @property
    def tokens(self) -> int:
        return tokens(self.text)


@dataclass(frozen=True)
class Finding:
    """A problem the pipeline detected. kind uses the defect kinds of defects.yaml (exact-duplicate, ...)."""
    kind: str
    where: str          # a source id or a raw file path
    detail: str = ""
    action: str = ""    # what the pipeline did about it: dropped, quarantined, fixed, redacted, flagged
