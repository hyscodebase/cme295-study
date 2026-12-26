"""9강 | 겹치지 않는 이미지 패치와 이진 사건의 구간별 보정 오차."""
from math import isclose


def patch_count(side, width):
    if side <= 0 or width <= 0 or side % width:
        raise ValueError("이미지 한 변을 패치 한 변으로 나누어떨어지게 하세요.")
    return (side // width) ** 2


def calibration_error(bins):
    # 각 구간에 속한 사례 수를 가중치로 쓰는 절대 보정 오차
    error = 0.0
    total = 0
    for predicted, positive, n in bins:
        if not 0 <= predicted <= 1 or n <= 0 or not 0 <= positive <= n:
            raise ValueError("구간 확률과 관측 건수를 확인하세요.")
        error += n * abs(predicted - positive / n)
        total += n
    if total == 0:
        raise ValueError("비어 있는 집단입니다.")
    return error / total


if __name__ == "__main__":
    coarse, fine = patch_count(224, 16), patch_count(224, 8)
    print("패치", coarse, "→", fine)
    for extra in (0, 1):
        ratio = ((fine + extra) / (coarse + extra)) ** 2
        print(f"추가 토큰 {extra}개 | 점수 쌍 {ratio:.4f}배")
    bins = [(0.2, 2, 10), (0.5, 4, 10), (0.8, 6, 10)]
    print(f"평균 절대 보정 오차 {100*calibration_error(bins):.2f}%p")
    assert (coarse, fine) == (196, 784)
    assert isclose(calibration_error([(0.2, 2, 10), (0.8, 6, 10)]), 0.1)
