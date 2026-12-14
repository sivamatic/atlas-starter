"""Answer a question from the knowledge base, with citations (Unit 3 project).

The rule: Atlas answers only from sources the user is allowed to read.
Every answer **cites** them, which means it points at them with numbers like [1].

Atlas says it could not find the answer, instead of guessing, in three cases:
  - Retrieval finds nothing.
  - The model's answer cites nothing.
  - The answer cites a source that does not exist.

This check does NOT prove that each sentence is supported by the source it cites.
That needs an eval or a grounding guardrail (Unit 4).
"""
import re

from .budget import cost_usd

SYSTEM_ASK = ("You are Atlas, the IT help assistant for Meridian Systems. Answer only from the numbered sources. "
              "After each sentence that uses a source, cite its number in square brackets, like [1]. "
              "If the sources do not answer the question, reply with exactly NOT_FOUND.")
REFUSAL = ("I couldn't find that in the IT knowledge base you have access to. "
           "Ask me to open a ticket and someone from IT will help.")
CITE = re.compile(r"\[(\d+(?:\s*,\s*\d+)*)\]")


def build_messages(question: str, hits: list[dict], system: str | None = None) -> list[dict]:
    """system: a dataset's own prompt (settings.system_prompt); empty or None means SYSTEM_ASK."""
    blocks = ["[%d] %s - %s\n%s" % (i, h["title"], h["section"], h["text"]) for i, h in enumerate(hits, 1)]
    return [{"role": "system", "content": system or SYSTEM_ASK},
            {"role": "user", "content": "Sources:\n\n" + "\n\n".join(blocks) + "\n\nQuestion: " + question}]


def parse_citations(text: str) -> list[int]:
    """Return every source number cited as [n] or [n, m] in text, with no repeats, smallest first.

    Examples:
      "Use US-East [1]. Restart first [2][1]."  ->  [1, 2]
      "see [1, 3]"                              ->  [1, 3]
      "no cites"                                ->  []
    """
    # TODO(week3): find [n] and [n, m] markers; return the numbers in order, no repeats.
    raise NotImplementedError("TODO(week3): parse_citations")


def ask(question: str, user, retriever, adapter, budget, settings) -> dict:
    """Return {"answer", "grounded", "stop_reason", "citations", "cost_usd"}.

    The "refusal" below means settings.refusal, or REFUSAL if that is empty.

    1. Search: hits = retriever.search(question, user.groups, k=settings.top_k)
    2. If there are no hits, return the refusal with stop_reason "no_sources".
       Do not call the model.
    3. Call budget.authorize(settings.max_tokens_per_call). Then make one model call:
       adapter.complete({"model": settings.model,
                         "messages": build_messages(question, hits, settings.system_prompt),
                         "tools": [],
                         "max_tokens": settings.max_tokens_per_call})
       Then call budget.record() with the cost (see cost_usd and the prices in settings).
    4. Grounding check. Return the refusal with stop_reason "ungrounded" if the text:
         - contains NOT_FOUND, or
         - cites nothing, or
         - cites a number outside 1..len(hits).
       Never show that text to the user.
    5. Otherwise return the text with stop_reason "answered" and grounded True.
       Add one citation per cited number n: {"n", "id", "title", "section", "url"} from hits[n - 1].
    """
    # TODO(week3): retrieve, refuse without sources, one model call, check every citation.
    raise NotImplementedError("TODO(week3): ask")
