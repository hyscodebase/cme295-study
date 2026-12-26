"""7강 | 여섯 개의 시도에서 k개를 비복원 추출한다. 열거는 소규모 예시 전용."""
from collections import Counter
from itertools import combinations
from math import comb, isclose


def pass_at_k(n, successes, k):
    if not 0 <= successes <= n or not 1 <= k <= n:
        raise ValueError("0 ≤ 성공 수 ≤ n, 1 ≤ k ≤ n을 확인하세요.")
    return 1 - comb(n - successes, k) / comb(n, k)


if __name__ == "__main__":
    answers = [6, 8, 6, 6, 8, 6]
    correct = 8
    n, c = len(answers), answers.count(correct)
    for k in range(1, n + 1):
        # 값이 같은 오답도 서로 다른 시도로 센다.
        wins = sum(correct in group for group in combinations(answers, k))
        exact = pass_at_k(n, c, k)
        print(f"k={k} | 성공 조합 {wins}/{comb(n, k)} | pass@k {exact:.1%}"
              f" | 독립식에 표본 비율을 넣은 값 {1-(1-c/n)**k:.1%}")
        assert isclose(wins / comb(n, k), exact)
    counts = Counter(answers)
    winners = [a for a in counts if counts[a] == max(counts.values())]
    print("최빈값", winners, "정답", correct, "동률" if len(winners) > 1 else "단독")
