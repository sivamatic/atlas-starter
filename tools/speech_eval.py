"""Word error rate (WER) for a speech-to-text (STT) step. Stretch, dependency-free.

**Word error rate** is the share of reference words the transcript got wrong:

  WER = (S + D + I) / N
  S = substitutions (a word replaced), D = deletions (a word missed), I = insertions (an extra word),
  N = the number of words in the reference (the correct transcript).

0.0 is perfect. 0.10 means about one word in ten is wrong. It can go above 1.0 if the transcript adds many words.
S, D and I come from the **edit distance** between the two word lists: the fewest single-word changes
that turn the transcript into the reference.

  python tools/speech_eval.py examples/_speech/references.jsonl examples/_speech/hypotheses.jsonl
  python tools/speech_eval.py REFS HYPS --max-wer 0.15     exit 1 if the corpus WER is above 0.15

Both files are JSON lines: {"id": "...", "text": "..."}. The ids must match.

Plug in a real STT model: write its transcripts to hypotheses.jsonl, then run this file. For example with
Whisper (pip install openai-whisper, or faster-whisper for CPU), for each audio file in references.jsonl:
    import whisper; model = whisper.load_model("base")
    text = model.transcribe("call-01.wav", language="en")["text"]
or call any OpenAI-compatible /audio/transcriptions endpoint. Keep this script as the eval: it does not care
which model made the text. Use synthetic recordings only (read the reference text aloud yourself).
"""
import argparse
import json
import re
import sys
from pathlib import Path

WORD = re.compile(r"[a-z0-9]+(?:['.][a-z0-9]+)*")


def normalize(text: str) -> list[str]:
    """Lower case, drop punctuation, split into words. "VPN-drops, again!" -> ["vpn", "drops", "again"].

    A hyphen splits words: STT models write "e-mail", "email" or "e mail" for the same speech, and a
    hyphenated word counted as one word would turn a small spelling difference into a whole wrong word.
    Apostrophes and decimal points stay inside a word: "don't", "3.5"."""
    return WORD.findall((text or "").lower())


def align(ref: list[str], hyp: list[str]) -> dict:
    """Edit distance between word lists, split into substitutions, deletions and insertions."""
    rows, cols = len(ref) + 1, len(hyp) + 1
    # d[i][j] = (cost, S, D, I) to turn hyp[:j] into ref[:i]
    d = [[(0, 0, 0, 0)] * cols for _ in range(rows)]
    for i in range(1, rows):
        d[i][0] = (i, 0, i, 0)
    for j in range(1, cols):
        d[0][j] = (j, 0, 0, j)
    for i in range(1, rows):
        for j in range(1, cols):
            if ref[i - 1] == hyp[j - 1]:
                d[i][j] = d[i - 1][j - 1]
                continue
            c, s, de, ins = d[i - 1][j - 1]
            sub = (c + 1, s + 1, de, ins)
            c, s, de, ins = d[i - 1][j]
            dele = (c + 1, s, de + 1, ins)
            c, s, de, ins = d[i][j - 1]
            add = (c + 1, s, de, ins + 1)
            d[i][j] = min(sub, dele, add)
    _, s, de, ins = d[-1][-1]
    return {"substitutions": s, "deletions": de, "insertions": ins, "words": len(ref)}


def wer(reference: str, hypothesis: str) -> float:
    a = align(normalize(reference), normalize(hypothesis))
    errors = a["substitutions"] + a["deletions"] + a["insertions"]
    return round(errors / a["words"], 4) if a["words"] else float(errors > 0)


def read_jsonl(path) -> dict:
    out = {}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            out[row["id"]] = row["text"]
    return out


def evaluate(refs: dict, hyps: dict) -> dict:
    """Per-utterance WER and the corpus WER (total errors / total reference words, not a mean of WERs)."""
    missing = sorted(set(refs) - set(hyps))
    if missing:
        raise ValueError("no transcript for: " + ", ".join(missing))
    rows, totals = [], {"substitutions": 0, "deletions": 0, "insertions": 0, "words": 0}
    for rid, ref in refs.items():
        a = align(normalize(ref), normalize(hyps[rid]))
        for k in totals:
            totals[k] += a[k]
        rows.append({"id": rid, "wer": wer(ref, hyps[rid]), **a})
    errors = totals["substitutions"] + totals["deletions"] + totals["insertions"]
    return {"utterances": rows, **totals, "wer": round(errors / totals["words"], 4) if totals["words"] else 0.0}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("references")
    ap.add_argument("hypotheses")
    ap.add_argument("--max-wer", type=float, help="exit 1 if the corpus WER is above this")
    a = ap.parse_args(argv)
    try:
        r = evaluate(read_jsonl(a.references), read_jsonl(a.hypotheses))
    except (OSError, ValueError, KeyError) as e:
        print("speech eval setup error: %s" % e, file=sys.stderr)
        return 2
    for u in r["utterances"]:
        print("%-12s WER %.3f  (S %d, D %d, I %d of %d words)" % (u["id"], u["wer"], u["substitutions"],
                                                               u["deletions"], u["insertions"], u["words"]))
    print("corpus       WER %.3f  (S %d, D %d, I %d of %d words)" % (r["wer"], r["substitutions"], r["deletions"],
                                                                  r["insertions"], r["words"]))
    if a.max_wer is not None and r["wer"] > a.max_wer:
        print("SPEECH GATE: FAIL - WER %.3f > max %.3f" % (r["wer"], a.max_wer))
        return 1
    if a.max_wer is not None:
        print("SPEECH GATE: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
