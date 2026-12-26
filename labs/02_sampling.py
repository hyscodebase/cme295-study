"""2강 | 양의 온도를 적용하고 누적 확률 기준으로 후보를 자른다."""
from math import exp, fsum, isclose


def nucleus(logits, temperature, threshold):
    if not logits or temperature <= 0 or not 0 < threshold <= 1:
        raise ValueError("빈 입력, 0 이하 온도, (0, 1] 밖 임계값은 지원하지 않습니다.")
    peak = max(logits)
    weights = [exp((v - peak) / temperature) for v in logits]
    total = fsum(weights)
    probs = [v / total for v in weights]
    keep = {}
    for idx in sorted(range(len(probs)), key=probs.__getitem__, reverse=True):
        keep[idx] = probs[idx]
        if fsum(keep.values()) >= threshold:
            break
    mass = fsum(keep.values())
    return probs, {k: v / mass for k, v in keep.items()}


if __name__ == "__main__":
    threshold = 0.9
    for temp in (0.5, 1, 2):
        p, after = nucleus([2, 1, 0], temp, threshold)
        print(f"T={temp} | 원래 확률", [round(v, 4) for v in p])
        print("남은 후보", {"ABC"[i]: round(v, 4) for i, v in after.items()})
        assert isclose(fsum(after.values()), 1)
