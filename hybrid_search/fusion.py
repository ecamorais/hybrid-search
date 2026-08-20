from collections import defaultdict


def reciprocal_rank_fusion(
    rankings: list[list[str]],
    k: int = 60,
    weights: list[float] | None = None,
) -> list[tuple[str, float]]:
    """Fuse several ranked lists of doc ids into one ranking via RRF.

    Each ranking is a list of doc ids ordered best-first (1-based rank is
    its position + 1). score(d) = sum_i weight_i / (k + rank_i(d)); a doc
    missing from a given ranking contributes nothing for it. k dampens the
    influence of very high ranks so one retriever can't dominate the fusion.
    """
    if weights is None:
        weights = [1.0] * len(rankings)
    if len(weights) != len(rankings):
        raise ValueError("weights must have the same length as rankings")

    scores: dict[str, float] = defaultdict(float)
    for ranking, weight in zip(rankings, weights):
        for rank, doc_id in enumerate(ranking, start=1):
            scores[doc_id] += weight / (k + rank)

    return sorted(scores.items(), key=lambda item: item[1], reverse=True)
