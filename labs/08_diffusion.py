"""8강 | 마스크를 풀 시점과, 풀 때 고를 단어의 확률을 분리한다."""
from math import isclose


def reverse_step(previous, current, word_prob):
    if not 0 <= current <= previous <= 1 or current == 1:
        raise ValueError("누적 생존율이 증가하거나 현재 가린 위치가 없어요.")
    if not 0 <= word_prob <= 1:
        raise ValueError("단어 확률은 0과 1 사이여야 합니다.")
    reveal = (previous - current) / (1 - current)
    return (1 - reveal, reveal * word_prob, reveal * (1 - word_prob))


def mismatch(p):
    # 문법에 맞는 두 문장에 각각 p, 1-p의 확률이 있다.
    if not 0 <= p <= 1:
        raise ValueError("두 경우 중 하나의 확률을 넣으세요.")
    return p * (1 - p) + (1 - p) * p


if __name__ == "__main__":
    for old, new in [(0.7, 0.4), (0.9, 0.6), (1, 0)]:
        p = reverse_step(old, new, 0.8)
        print(f"{old} → {new} | 마스크, 곰, 책", [round(v, 4) for v in p])
        assert isclose(sum(p), 1.0)
    for p in (0.5, 0.8, 1.0):
        print(f"문장 1의 확률 {p:.0%} | 독립 추출 시 문법 불일치 {mismatch(p):.1%}")
    assert isclose(mismatch(0.8), 0.32)
