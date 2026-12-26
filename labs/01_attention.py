"""1강 | 한 쿼리의 점수를 정규화한 후 값의 가중평균을 계산한다."""
from math import exp, fsum, isclose


def attend(scores, values, visible):
    """scores에는 루트 d_k로 나눈 점수를 넣는다. 앞 visible개만 읽는다."""
    if len(scores) != len(values) or not 1 <= visible <= len(scores):
        raise ValueError("길이를 맞추고 읽을 위치를 하나 이상 지정하세요.")
    peak = max(scores[:visible])
    weights = [exp(x - peak) if i < visible else 0.0
               for i, x in enumerate(scores)]
    total = fsum(weights)
    weights = [w / total for w in weights]
    return weights, fsum(w * v for w, v in zip(weights, values))


if __name__ == "__main__":
    scores = [0, 1, 2]
    values = [1, 4, 8]
    for n in (3, 2, 1):
        w, y = attend(scores, values, n)
        print(f"앞 {n}개 허용 → 가중치 {[round(x, 4) for x in w]}, 출력 {y:.4f}")
        assert isclose(sum(w), 1.0) and not any(w[n:])
        assert isclose(y, attend([x + 100 for x in scores], values, n)[1])
