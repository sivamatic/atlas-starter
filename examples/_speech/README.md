# Speech stretch: measure a speech-to-text step

Optional. Some Atlas users phone the help desk. A **speech-to-text** (STT) model turns the call into text, and
Atlas answers the text. If the transcript is wrong, the answer is wrong, so measure the transcript first.

The measure is **word error rate** (WER): the share of reference words the transcript got wrong
(substituted, deleted or inserted). 0.0 is perfect.

| File | What it is |
|---|---|
| `references.jsonl` | The correct text of each synthetic call, and the audio file name it belongs to. |
| `hypotheses.jsonl` | What an STT model heard. These four are hand-made, to show typical errors. |

```bash
python tools/speech_eval.py examples/_speech/references.jsonl examples/_speech/hypotheses.jsonl --max-wer 0.20
pytest -m speech
```

The sample has a corpus WER of 0.095 (4 errors in 42 words). Look at `call-02`: "INC-2041" became "ink 2041"
and "EU-West" became "you west". A hyphen splits words (so "INC-2041" is the two words "inc" and "2041"),
so each is one substitution, and `call-02` has a WER of 0.182 (2 errors in 11 words).
The wrong words are exactly the ones Atlas needs.
A low corpus WER can hide a bad error on the words that matter, so also check your key terms.

## Plug in a real model

1. Record the reference sentences yourself (synthetic only: no real calls) as `call-01.wav` and so on.
2. Transcribe each file with any STT model, for example Whisper:
   `pip install openai-whisper`, then `whisper.load_model("base").transcribe("call-01.wav")["text"]`,
   or any OpenAI-compatible `/audio/transcriptions` endpoint.
3. Write the results to `hypotheses.jsonl` as `{"id": "call-01", "text": "..."}` and run `speech_eval.py` again.
