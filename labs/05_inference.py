"""5강 | 온라인 softmax, KV 공간, 투기적 샘플링의 한 위치를 검산한다."""
from math import exp, fsum, isclose, isfinite


def online(scores, values):
    if not scores or len(scores) != len(values):
        raise ValueError("점수와 값은 개수가 같고, 하나 이상이어야 합니다.")
    m, den, num = -float("inf"), 0.0, 0.0
    for score, value in zip(scores, values):
        peak = max(m, score)
        old, new = exp(m - peak), exp(score - peak)
        den = den * old + new
        num = num * old + new * value
        m = peak
    return num / den


def cache_mib(heads, batch=1, layers=32, tokens=4096, width=128, item_bytes=2):
    return 2 * batch * layers * tokens * heads * width * item_bytes / 2**20


def verify(draft, target):
    if not draft or len(draft) != len(target):
        raise ValueError("같은 어휘표를 사용하세요.")
    for v in (draft, target):
        if not all(isfinite(x) and x >= 0 for x in v) or not isclose(fsum(v), 1):
            raise ValueError("정규화된 확률을 넣으세요.")
    # 제안 확률 × 수락률. 초안 확률이 0인 토큰도 나눗셈 없이 처리한다.
    accepted = [min(q, p) for q, p in zip(draft, target)]
    need = [max(0, p - q) for q, p in zip(draft, target)]
    mass = fsum(need)
    residual = [x / mass for x in need] if mass else [0.0] * len(need)
    final = [a + mass * r for a, r in zip(accepted, residual)]
    return accepted, residual, final


if __name__ == "__main__":
    for scores, values in [([1, 3], [2, 6]), ([0, 1, 2], [1, 4, 8])]:
        expected = fsum(exp(x)*v for x, v in zip(scores, values)) / fsum(map(exp, scores))
        y = online(scores, values)
        print(f"온라인 {y:.5f} / 한 번에 {expected:.5f}")
        assert isclose(y, expected)
    for h in (32, 8, 1):
        print(f"KV 헤드 {h}개 = {cache_mib(h):.0f} MiB")
    draft, target = [0.6, 0.3, 0.1], [0.3, 0.4, 0.3]
    accepted, residual, final = verify(draft, target)
    print("수락된 몫", accepted, "거절 시 분포", [round(v, 4) for v in residual])
    print("최종", final)
    assert all(isclose(x, y) for x, y in zip(final, target))
    assert verify(target, target)[-1] == target
