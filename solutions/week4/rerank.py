"""Rerank: a second, closer look at the candidates retrieval found (Unit 4).

Week 3 hybrid search joins two ranked lists with **RRF** (Reciprocal Rank Fusion).
RRF is good at finding candidates. But it ranks by position in the two lists,
not by how well a chunk answers the question.

A **reranker** reads each candidate next to the question and puts them in a new order.
Retrieval fetches a bigger pool of candidates (ATLAS_RERANK_POOL, default 20).
The reranker keeps the best top_k.

Modes:
  off            No reranking. Keep the fused order from week 3.
  overlap        Deterministic and offline. It scores three things:
                   - how many question words the chunk covers,
                   - whether its heading matches,
                   - how close together the matching words sit.
                 Then it blends that with the fused score.
  cross-encoder  A small cross-encoder model that reads question and chunk together.
                 Optional: pip install sentence-transformers. It downloads the model on first use.
                 It is better when the chunk uses different words for the same idea.
                 It costs CPU or GPU time.

Measure before you keep it.
tools/eval_gate.py --compare runs the golden set with and without reranking.
"""
from . import telemetry
from .retrieval import terms

DEFAULT = "overlap"   # used when ATLAS_RERANK is not set
MODES = ("off", "overlap", "cross-encoder")


def stem(word: str) -> str:
    """A very small stemmer, so "drops" and "dropping" both match "drop"."""
    for suffix in ("ing", "ed", "es", "s"):
        if len(word) > len(suffix) + 3 and word.endswith(suffix):
            word = word[:-len(suffix)]
            if suffix in ("ing", "ed") and len(word) > 3 and word[-1] == word[-2] and word[-1] not in "aeiouls":
                word = word[:-1]   # dropping -> dropp -> drop
            return word
    return word


def overlap_score(query: str, chunk: dict) -> float:
    """How well chunk matches query, from 0.0 (nothing in common) to 1.0.

    q    = the distinct stemmed query terms: {stem(t) for t in terms(query)}. If empty, return 0.0.
    head = stemmed terms of chunk["title"] + " " + chunk["section"]
    body = stemmed terms of chunk["text"], as a list (positions matter)

    coverage  = share of q found in head or body
    heading   = share of q found in head
    proximity = how close together the query terms sit in body.
                Find the smallest window of body positions that holds two different query terms.
                proximity = 1 / window_length.
                Example: terms at positions 4 and 5 (next to each other) -> window 2 -> 0.5.
                Example: terms at positions 0 and 2 -> window 3 -> 1/3.
                It is 0.0 if fewer than two different query terms occur in body.

    return 0.6 * coverage + 0.25 * heading + 0.15 * proximity
    """
    q = {stem(t) for t in terms(query)}
    if not q:
        return 0.0
    head = {stem(t) for t in terms(chunk["title"] + " " + chunk["section"])}
    body = [stem(t) for t in terms(chunk["text"])]
    coverage = len(q & (head | set(body))) / len(q)
    heading = len(q & head) / len(q)
    hits = [(i, t) for i, t in enumerate(body) if t in q]
    window = None
    for a in range(len(hits)):
        for b in range(a + 1, len(hits)):
            if hits[b][1] != hits[a][1]:
                size = hits[b][0] - hits[a][0] + 1
                window = size if window is None else min(window, size)
                break
    proximity = 1.0 / window if window else 0.0
    return 0.6 * coverage + 0.25 * heading + 0.15 * proximity


class OverlapReranker:
    name = "overlap"

    def __init__(self, weight: float = 0.7):
        self.weight = weight   # how much the overlap score counts against the fused score

    def rerank(self, query: str, hits: list[dict]) -> list[dict]:
        """Return new dicts, best first, each with "rerank_score" added ("score" stays the fused score).

        rerank_score = weight * overlap_score(query, hit)
                       + (1 - weight) * hit["score"] / best fused score
        Round rerank_score to 6 decimals.
        Sort by rerank_score, highest first. If two scores are equal, sort by id A-Z.
        An empty list in gives an empty list out.
        """
        if not hits:
            return []
        top = max(h["score"] for h in hits) or 1.0
        out = [{**h, "rerank_score": round(self.weight * overlap_score(query, h) + (1 - self.weight) * h["score"] / top, 6)}
               for h in hits]
        return sorted(out, key=lambda h: (-h["rerank_score"], h["id"]))


class CrossEncoderReranker:
    """Optional. A cross-encoder reads (question, chunk) together and scores relevance.
    Never required: Atlas runs and tests without it."""
    name = "cross-encoder"

    def __init__(self, model: str = "cross-encoder/ms-marco-MiniLM-L-6-v2"):
        try:
            from sentence_transformers import CrossEncoder
        except ImportError as e:
            raise RuntimeError("ATLAS_RERANK=cross-encoder needs: pip install sentence-transformers") from e
        self.model = CrossEncoder(model)

    def rerank(self, query: str, hits: list[dict]) -> list[dict]:
        if not hits:
            return []
        scores = self.model.predict([(query, h["title"] + ". " + h["section"] + ". " + h["text"]) for h in hits])
        out = [{**h, "rerank_score": round(float(s), 6)} for h, s in zip(hits, scores)]
        return sorted(out, key=lambda h: (-h["rerank_score"], h["id"]))


def from_settings(s):
    mode = s.rerank or DEFAULT
    if mode == "off":
        return None
    if mode == "overlap":
        return OverlapReranker()
    if mode == "cross-encoder":
        return CrossEncoderReranker(s.rerank_model)
    raise ValueError("ATLAS_RERANK must be one of %s, got %r" % (", ".join(MODES), mode))


class RerankingRetriever:
    """Retrieval with an optional rerank stage, and the retrieval and rerank spans.
    Same search() interface as retrieval.Retriever, so ask() doesn't change."""

    def __init__(self, retriever, reranker=None, pool: int = 20):
        self.retriever, self.reranker, self.pool = retriever, reranker, pool

    @property
    def store(self):
        return self.retriever.store

    @property
    def embed(self):
        return self.retriever.embed

    def search(self, query: str, groups, k: int = 4) -> list[dict]:
        want = max(k, self.pool) if self.reranker else k
        with telemetry.span("retrieval", {"atlas.retrieval.k": k, "atlas.retrieval.pool": want,
                                          "atlas.retrieval.store": type(self.store).__name__}) as sp:
            hits = self.retriever.search(query, groups, k=want)
            sp.update({"atlas.retrieval.hits": len(hits)})
        if self.reranker is None or not hits:
            return hits[:k]
        with telemetry.span("rerank", {"atlas.rerank.name": self.reranker.name, "atlas.rerank.candidates": len(hits)}) as sp:
            out = self.reranker.rerank(query, hits)[:k]
            sp.update({"atlas.rerank.kept": len(out), "atlas.rerank.doc_ids": ",".join(dict.fromkeys(h["doc_id"] for h in out))})
        return out


def wrap(retriever, settings):
    return RerankingRetriever(retriever, from_settings(settings), settings.rerank_pool)
