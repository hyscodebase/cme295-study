"""4강 | 정책 확률비를 바꿔 PPO 목적값과 묶음 안의 상대 이점을 구한다."""
from statistics import fmean, pstdev


def clipped(ratio, advantage, epsilon=0.2):
    if ratio < 0 or not 0 <= epsilon < 1:
        raise ValueError("확률비는 음수가 될 수 없고, 0 ≤ ε < 1이어야 합니다.")
    limited = min(1 + epsilon, max(1 - epsilon, ratio))
    return min(ratio * advantage, limited * advantage)


def relative(rewards):
    mu, sd = fmean(rewards), pstdev(rewards)
    # 차이가 없는 묶음은 비교 신호를 주지 않는 관례를 택한다.
    return [(r - mu) / sd if sd else 0.0 for r in rewards]


if __name__ == "__main__":
    for a in (1, -1):
        print(f"A={a}, 확률비 0.5, 1, 1.5 →", [clipped(r, a) for r in (0.5, 1, 1.5)])
    rewards = [1, 0, 0, 0]
    print("그룹 상대 점수", [round(v, 4) for v in relative(rewards)])
    assert abs(sum(relative(rewards))) < 1e-9
    assert relative([1, 1]) == [0, 0]
