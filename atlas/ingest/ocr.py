r"""OCR: turn a picture of text (a scanned PDF page, a photographed form) into text.

Three modes, one interface (an **adapter**), so the pipeline does not care which one runs:
  replay     read the text an OCR engine produced earlier: build\ocr-replay\<kind>\<file>.txt. Deterministic,
             free and offline. The default, and the only mode the tests use.
  tesseract  run the open-source Tesseract engine (pip install pytesseract, plus the tesseract program).
  vision     send the page image to a vision-capable model through Atlas's model adapter. Costs tokens.
OCR output is noisy: 0 for O, rn for m, broken lines. clean.ocr_noise() measures how noisy, so a person
can decide whether a scan is good enough to answer from.
"""
import base64
import io
from pathlib import Path

MODES = ("replay", "tesseract", "vision")


class OCRMissing(Exception):
    """No OCR text is available for this file in this mode."""


class Replay:
    """Reads the text an OCR engine wrote earlier. For build\\raw\\scans\\kb-1.pdf that is
    build\\ocr-replay\\scans\\kb-1.txt (pages split by a form feed); <stem>.txt and <source id>.txt also work."""
    mode = "replay"

    def __init__(self, replay_dir: Path):
        self.dir = Path(replay_dir)

    def read(self, path: Path, source: str = "", images=None) -> str:
        path = Path(path)
        raw = self.dir.parent / "raw"
        tries = []
        if path.is_relative_to(raw):
            tries.append(self.dir / path.relative_to(raw).with_suffix(".txt"))
        tries += [self.dir / (name + ".txt") for name in (path.stem, source) if name]
        for t in tries:
            if t.exists():
                return t.read_text(encoding="utf-8").replace("\f", "\n\n")
        raise OCRMissing("no OCR replay text for %s" % path.name)


class Tesseract:
    mode = "tesseract"

    def __init__(self):
        try:
            import pytesseract  # noqa: F401
        except ImportError:
            raise OCRMissing("tesseract mode needs: pip install pytesseract, and the tesseract program") from None

    def read(self, path: Path, source: str = "", images=None) -> str:
        import pytesseract
        from PIL import Image
        return "\n\n".join(pytesseract.image_to_string(Image.open(io.BytesIO(img))) for img in images or [])


class Vision:
    """Asks a vision-capable model to transcribe each page, through atlas.adapter (LLM_MODEL must accept images)."""
    mode = "vision"
    PROMPT = "Transcribe all text on this page exactly. Keep line breaks. Write [illegible] for what you cannot read."

    def __init__(self, adapter, model: str = ""):
        if adapter is None:
            raise OCRMissing("vision mode needs a model adapter")
        self.adapter, self.model = adapter, model

    def read(self, path: Path, source: str = "", images=None) -> str:
        out = []
        for img in images or []:
            url = "data:image/png;base64," + base64.b64encode(img).decode("ascii")
            msg = [{"role": "user", "content": [{"type": "text", "text": self.PROMPT},
                                                {"type": "image_url", "image_url": {"url": url}}]}]
            out.append(self.adapter.complete({"model": self.model, "messages": msg})["text"] or "")
        return "\n\n".join(out)


def make(mode: str, build_dir: Path, adapter=None, model: str = ""):
    if mode not in MODES:
        raise ValueError("OCR mode must be one of " + ", ".join(MODES))
    if mode == "replay":
        return Replay(Path(build_dir) / "ocr-replay")
    return Tesseract() if mode == "tesseract" else Vision(adapter, model)
