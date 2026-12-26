"""6강 | 관련도는 이진값이며 같은 문서 ID를 한 번만 센다."""
from math import log2, isclose


def evaluate(relevant, ranked, k):
    if not relevant or not 1 <= k <= len(ranked) or len(ranked) != len(set(ranked)):
        raise ValueError("관련 문서와 중복 없는 후보를 넣고 k를 확인하세요.")
    hits = [i for i, doc in enumerate(ranked[:k], start=1) if doc in relevant]
    dcg = sum(1 / log2(i + 1) for i in hits)
    best = sum(1 / log2(i + 1) for i in range(1, min(k, len(relevant)) + 1))
    return {
        "후보 재현율": len(relevant.intersection(ranked)) / len(relevant),
        f"정밀도@{k}": len(hits) / k,
        f"재현율@{k}": len(hits) / len(relevant),
        f"RR@{k}": 1 / hits[0] if hits else 0,
        f"NDCG@{k}": dcg / best,
    }


if __name__ == "__main__":
    relevant = set("ACF")
    for ranked in ("BCADE", "CABDE", "CABDF"):
        scores = evaluate(relevant, ranked, 2)
        print(ranked, {k: round(v, 4) for k, v in scores.items()})
        print("후보부터 빠진 문서", sorted(relevant.difference(ranked)))
    assert isclose(evaluate(relevant, "BCADE", 2)["NDCG@2"], 1 / (1 + log2(3)))
    assert evaluate(relevant, "BD", 2)["RR@2"] == 0
