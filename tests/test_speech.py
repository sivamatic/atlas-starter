"""Speech stretch: word error rate for a speech-to-text step (tools/speech_eval.py).

Run:  pytest -m speech
Pure Python, offline. No STT model needed: the sample transcripts are hand-made.
"""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import speech_eval  # noqa: E402

pytestmark = [pytest.mark.speech, pytest.mark.stretch]
SAMPLE = ROOT / "examples" / "_speech"


def test_normalize_ignores_case_and_punctuation():
    assert speech_eval.normalize("My VPN keeps dropping. What should I do?") == \
        ["my", "vpn", "keeps", "dropping", "what", "should", "i", "do"]
    assert speech_eval.normalize("Re-image the VPN-gateway, don't wait 3.5 hours") == \
        ["re", "image", "the", "vpn", "gateway", "don't", "wait", "3.5", "hours"]


@pytest.mark.parametrize("ref, hyp, s, d, i", [
    ("open a ticket", "open a ticket", 0, 0, 0),
    ("open a ticket", "open the ticket", 1, 0, 0),
    ("open a ticket", "open ticket", 0, 1, 0),
    ("open a ticket", "please open a ticket", 0, 0, 1),
])
def test_align_counts_each_kind_of_error(ref, hyp, s, d, i):
    a = speech_eval.align(ref.split(), hyp.split())
    assert (a["substitutions"], a["deletions"], a["insertions"], a["words"]) == (s, d, i, 3)


def test_wer_values():
    assert speech_eval.wer("open a ticket", "open the ticket") == pytest.approx(1 / 3, abs=1e-4)
    assert speech_eval.wer("open a ticket", "") == 1.0
    assert speech_eval.wer("ok", "ok ok ok") == 2.0, "insertions can push WER above 1"


def test_sample_corpus_wer_and_the_gate():
    r = speech_eval.evaluate(speech_eval.read_jsonl(SAMPLE / "references.jsonl"),
                             speech_eval.read_jsonl(SAMPLE / "hypotheses.jsonl"))
    assert r["words"] == 42 and r["wer"] == pytest.approx(4 / 42, abs=1e-4)
    assert max(r["utterances"], key=lambda u: u["wer"])["id"] == "call-02"
    args = [str(SAMPLE / "references.jsonl"), str(SAMPLE / "hypotheses.jsonl")]
    assert speech_eval.main(args + ["--max-wer", "0.20"]) == 0
    assert speech_eval.main(args + ["--max-wer", "0.05"]) == 1


def test_a_missing_transcript_is_a_setup_error():
    with pytest.raises(ValueError):
        speech_eval.evaluate({"a": "hello"}, {})
