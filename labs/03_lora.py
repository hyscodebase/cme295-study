"""3강 | LoRA의 두 계산 순서를 비교한다. 예제의 배율은 1이다."""


def matmul(a, b):
    if not a or not b or any(len(row) != len(b) for row in a):
        raise ValueError("왼쪽 열 수와 오른쪽 행 수를 맞추세요.")
    if not b[0] or any(len(row) != len(b[0]) for row in b):
        raise ValueError("오른쪽 행렬의 열 수를 확인하세요.")
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def add(a, b):
    if len(a) != len(b) or any(len(r) != len(s) for r, s in zip(a, b)):
        raise ValueError("덧셈을 하려면 모양이 같아야 합니다.")
    return [[x + y for x, y in zip(r, s)] for r, s in zip(a, b)]


if __name__ == "__main__":
    # 손계산용 2×3 가중치와 랭크 1 업데이트
    w = [[1, 2, 0], [2, 0, 1]]
    a, b = [[1, -1, 2]], [[1], [-2]]
    x = [[2], [1], [1]]
    separate = add(matmul(w, x), matmul(b, matmul(a, x)))
    merged = matmul(add(w, matmul(b, a)), x)
    print("두 경로 합", separate, "병합 후", merged)
    assert separate == merged
    # 강의 노트의 큰 예제는 실제 행렬을 만들지 않고 크기만 계산한다.
    rank = 8
    trainable = rank * (512 + 768)
    print(f"학습할 수 {trainable:,}개, 기존 층의 {trainable / (512 * 768):.2%}")
