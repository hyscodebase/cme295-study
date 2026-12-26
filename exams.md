<a id="top"></a>

[전체 목차](README.md) · [자료 출처](SOURCES.md)

# 중간·기말 기출 해설　80문항

각 시험은 90분, 100점이다. 네 영역이 각각 25점이고, 영역마다 객관식 8문항과 서술형 2문항이 있다. 각 영역의 **문제**를 먼저 열어 선택지나 계산 과정을 적은 뒤, 아래의 같은 번호를 펼치면 된다. 펼친 항목에는 핵심 판단 근거와 공식 풀이의 해당 쪽을 넣었다. 부분 점수 기준은 공식 풀이에 있다.

| 시험 | 범위와 영역별 해설 | 공식 파일 |
|---|---|---|
| 중간 · 10월 23일 | [1강](#exam-1) · [2강](#exam-2) · [3강](#exam-3) · [4강](#exam-4) | [문제](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf) · [풀이](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf) |
| 기말 · 12월 9일 | [5강](#exam-5) · [6강](#exam-6) · [7강](#exam-7) · [8강](#exam-8) | [문제](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf) · [풀이](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf) |

9강은 기말의 별도 출제 영역에 들어 있지 않다. [9강 확인 문제](lessons/09-vision.md#review)로 마무리하자.

<a id="exam-1"></a>

## 중간 I　표현과 어텐션

[문제 1–4쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=1) · [1강 강의 노트](lessons/01-attention.md) · [확인 문제](lessons/01-attention.md#review)

<details>
<summary>01　객관식 · 토크나이저가 같은 정보를 두 배의 토큰으로 표현하면?</summary>

**C**　문맥의 위치를 두 배 차지한다. 뜻을 보존했다는 사실만으로 계산 비용은 같아지지 않는다.

[원문 1쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=1) · [공식 풀이 1쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=1)

</details>

<details>
<summary>02　객관식 · 다의어의 초기 벡터와 문맥 벡터</summary>

**B**　같은 토큰 ID를 조회한 결과는 같다. 다른 단어를 반영한 뒤에는 달라질 수 있다.

[원문 1쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=1) · [공식 풀이 1쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=1)

</details>

<details>
<summary>03　객관식 · RNN의 병렬화 한계</summary>

**C**　정답 입력을 전부 알아도 직전 은닉 상태를 계산해야 다음 상태를 얻는다.

[원문 2쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=2) · [공식 풀이 2쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=2)

</details>

<details>
<summary>04　객관식 · 교차 어텐션의 모양</summary>

**C**　디코더의 쿼리 3개를 인코더의 키 5개와 비교하므로 점수는 3행 5열이다. 값도 인코더에서 온다.

[원문 2쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=2) · [공식 풀이 2쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=2)

</details>

<details>
<summary>05　객관식 · 높은 어텐션 가중치</summary>

**A**　해당 위치의 값 벡터에 큰 계수가 붙는다. 최종 예측에서 그 단어만 결정적이었다고 단정할 수 없다.

[원문 2쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=2) · [공식 풀이 2쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=2)

</details>

<details>
<summary>06　객관식 · 같은 투영의 두 헤드</summary>

**D**　쿼리·키·값과 마스크 등 계산 조건이 모두 같으면 값의 가중합도 동일하다.

[원문 2쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=2) · [공식 풀이 2쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=2)

</details>

<details>
<summary>07　객관식 · LayerNorm의 축</summary>

**C**　특정 토큰의 입력 특징과 정규화 파라미터가 그대로라면 다른 토큰만 바뀌어도 해당 정규화 결과는 같다.

[원문 2쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=2) · [공식 풀이 2쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=2)

</details>

<details>
<summary>08　객관식 · 잔차 경로</summary>

**A**　항등 경로를 통해 변환을 우회하는 기울기가 더해진다. 모든 기울기 문제가 사라지는 것은 아니다.

[원문 3쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=3) · [공식 풀이 3쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=3)

</details>

<details>
<summary>09　서술형 · 어순을 바꾸고 평균을 내면?</summary>

위치 단서 없는 완전 연결 어텐션과 위치별 공통 연산은 순열을 보존한다. 출력 평균은 그대로다. 인과 마스크에서는 동사에 보이는 앞 단어가 달라져 이 논리가 깨진다.

[원문 3쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=3) · [공식 풀이 3쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=3)

</details>

<details>
<summary>10　서술형 · 레이블 스무딩의 최솟값</summary>

목표 q가 양의 질량을 둔 자리에 예측 0을 두면 손실이 발산한다. p=q에서 최소이며 가능한 여러 뒷말 중 관찰한 하나에만 확신이 몰리는 현상을 완화한다.

[원문 4쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=4) · [공식 풀이 4쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=4)

</details>

[기출 목차로 ↑](#top) · [전체 목차](README.md)

<a id="exam-2"></a>

## 중간 II　구조와 생성

[문제 5–8쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=5) · [2강 강의 노트](lessons/02-sampling.md) · [확인 문제](lessons/02-sampling.md#review)

<details>
<summary>01　객관식 · 오른쪽에 뜻을 푸는 단서가 있다면?</summary>

**D**　질문한 위치의 최종 벡터가 오른쪽을 읽을 수 있는 것은 양방향 인코더다. 디코더의 더 뒤쪽 위치와 혼동하지 않는다.

[원문 5쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=5) · [공식 풀이 5쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=5)

</details>

<details>
<summary>02　객관식 · 희소 전문가</summary>

**C**　8개를 보유하지만 토큰당 2개가 활성화된다. 저장할 가중치와 실행할 계산을 구별한다.

[원문 5쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=5) · [공식 풀이 5쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=5)

</details>

<details>
<summary>03　객관식 · GQA의 저장량</summary>

**A**　두 묶음에 폭 64인 K와 V를 저장해 토큰당 2 × 64 × 2 = 256개 수가 필요하다.

[원문 5쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=5) · [공식 풀이 5쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=5)

</details>

<details>
<summary>04　객관식 · RoPE에서 두 위치를 함께 이동</summary>

**D**　기본 쿼리와 키를 고정하면 위치 차이가 그대로라 회전 후 내적도 같다.

[원문 5쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=5) · [공식 풀이 5쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=5)

</details>

<details>
<summary>05　객관식 · 누적 확률로 후보 자르기</summary>

**B**　확률순으로 합산해 문턱을 처음 넘는 항목도 포함한다. 이 문제에서는 soft와 brown까지다.

[원문 5쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=5) · [공식 풀이 5쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=5)

</details>

<details>
<summary>06　객관식 · 온도 증가</summary>

**D**　최대 로짓이 유일하면 탐욕 선택은 유지된다. 확률 표본을 뽑는 경우 분포는 평평해진다.

[원문 6쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=6) · [공식 풀이 6쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=6)

</details>

<details>
<summary>07　객관식 · 출력 문법 강제</summary>

**A**　허용 형식의 JSON에도 잘못된 재고 수량을 담을 수 있다. 형식과 사실성은 따로 검사한다.

[원문 6쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=6) · [공식 풀이 6쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=6)

</details>

<details>
<summary>08　객관식 · 자기 일관성의 한계</summary>

**C**　여러 풀이가 같은 오해를 공유하면 반복 표결이 같은 오답을 강화할 수 있다.

[원문 6쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=6) · [공식 풀이 6쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=6)

</details>

<details>
<summary>09　서술형 · 토큰 확률을 경로별로 곱하기</summary>

네 경로의 확률은 0.30, 0.30, 0.36, 0.04다. 탐욕 선택은 앞의 0.30을 택하지만 폭 2인 빔은 두 접두사를 남겨 0.36을 찾는다. 높은 우도가 사실을 보증하지는 않는다.

[원문 7쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=7) · [공식 풀이 7쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=7)

</details>

<details>
<summary>10　서술형 · 국소 어텐션을 두 층 쌓기</summary>

출력 6에서 4를 거쳐 입력 2까지 도달한다. 각 층이 두 칸까지 가므로 1번은 닿지 않는다. 층, 창 폭 또는 전역 연결을 늘리면 추가 비용이 든다.

[원문 8쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=8) · [공식 풀이 8쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=8)

</details>

[기출 목차로 ↑](#top) · [전체 목차](README.md)

<a id="exam-3"></a>

## 중간 III　학습과 선호

[문제 9–12쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=9) · [3강 강의 노트](lessons/03-lora.md) · [확인 문제](lessons/03-lora.md#review)

<details>
<summary>01　객관식 · 자연스러운 글과 지시 수행</summary>

**C**　말뭉치를 잘 예측해도 어시스턴트의 역할을 따르는 예시를 충분히 배우지 못했을 수 있다.

[원문 9쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=9) · [공식 풀이 9쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=9)

</details>

<details>
<summary>02　객관식 · 프롬프트에 예제 세 개 추가</summary>

**B**　모델 입력으로 추론을 유도한다. 이 작업만으로 가중치를 갱신하지 않는다.

[원문 9쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=9) · [공식 풀이 9쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=9)

</details>

<details>
<summary>03　객관식 · 교사 강요의 접두사</summary>

**A**　이전 예측이 틀렸어도 훈련 문장의 실제 앞부분을 조건으로 쓴다.

[원문 9쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=9) · [공식 풀이 9쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=9)

</details>

<details>
<summary>04　객관식 · Bradley–Terry 점수</summary>

**A**　두 점수에 같은 상수를 더하면 차이가 그대로여서 선호 확률도 같다.

[원문 9쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=9) · [공식 풀이 9쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=9)

</details>

<details>
<summary>05　객관식 · 기준 정책에 두는 벌점</summary>

**B**　불완전한 보상을 과도하게 추구하면서 원래 행동에서 멀어지는 위험을 줄인다.

[원문 9쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=9) · [공식 풀이 9쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=9)

</details>

<details>
<summary>06　객관식 · 사람이 쓴 모범 답</summary>

**B**　선호 쌍을 비교하지 않고 모범 답의 다음 토큰을 맞히는 학습은 SFT다.

[원문 10쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=10) · [공식 풀이 10쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=10)

</details>

<details>
<summary>07　객관식 · 매번 교사가 새 문장을 만들 때</summary>

**A**　문장이 새로워도 학생이 생성한 접두사가 아니다. 온폴리시인지를 결정하는 것은 생성 주체다.

[원문 10쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=10) · [공식 풀이 10쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=10)

</details>

<details>
<summary>08　객관식 · BPB의 분모</summary>

**B**　같은 텍스트를 서로 다르게 토큰화해도 바이트라는 공통 단위로 환산할 수 있다.

[원문 10쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=10) · [공식 풀이 10쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=10)

</details>

<details>
<summary>09　서술형 · LoRA 랭크와 비용</summary>

A는 2×512, B는 1024×2라 둘을 합쳐 3,072개만 갱신한다. 랭크 증가로 표현력과 학습 메모리가 늘지만 일반화 개선은 평가가 필요하다.

[원문 11쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=11) · [공식 풀이 11쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=11)

</details>

<details>
<summary>10　서술형 · DPO의 확률비</summary>

정책 A의 마진은 0이고 B는 ln 2다. B는 선호 응답의 절대 확률이 더 낮지만 선호 대 비선호 비가 4로 A의 2보다 커 손실이 작다. 다른 응답의 순위는 알 수 없다.

[원문 12쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=12) · [공식 풀이 12쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=12)

</details>

[기출 목차로 ↑](#top) · [전체 목차](README.md)

<a id="exam-4"></a>

## 중간 IV　정책과 보상

[문제 13–16쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=13) · [4강 강의 노트](lessons/04-policy.md) · [확인 문제](lessons/04-policy.md#review)

<details>
<summary>01　객관식 · 불연속 검사기로 학습할 수 있나?</summary>

**B**　채점 결과를 로그 확률의 기울기에 곱한다. 검사기를 미분할 필요가 없다.

[원문 13쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=13) · [공식 풀이 13쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=13)

</details>

<details>
<summary>02　객관식 · 토큰 생성의 상태와 행동</summary>

**A**　프롬프트와 지금까지의 응답이 상태이며 다음 토큰이 행동이다.

[원문 13쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=13) · [공식 풀이 13쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=13)

</details>

<details>
<summary>03　객관식 · 보상에서 기준선을 빼는 이유</summary>

**C**　해당 상황의 기대와 비교해 신호의 변동을 줄이려는 것이다.

[원문 13쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=13) · [공식 풀이 13쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=13)

</details>

<details>
<summary>04　객관식 · 가치 함수 출력</summary>

**D**　현재 정책으로 그 접두사부터 생성할 때 기대하는 미래 수익이다.

[원문 13쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=13) · [공식 풀이 13쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=13)

</details>

<details>
<summary>05　객관식 · PPO에서 비율의 역할</summary>

**B**　같은 표본으로 여러 번 학습할 때 표본을 뽑은 정책과 현재 정책 사이의 차이를 반영한다.

[원문 13쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=13) · [공식 풀이 13쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=13)

</details>

<details>
<summary>06　객관식 · 역방향 KL의 큰 벌점</summary>

**A**　교사가 거의 주지 않는 확률을 학생이 크게 줄 때 학생 기준 평균에서 큰 비용이 생긴다.

[원문 14쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=14) · [공식 풀이 14쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=14)

</details>

<details>
<summary>07　객관식 · 질문이 다른 두 그룹의 점수</summary>

**D**　각 그룹 평균을 따로 빼면 원점수 8이 음수, 4가 양수일 수 있다.

[원문 14쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=14) · [공식 풀이 14쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=14)

</details>

<details>
<summary>08　객관식 · 엉뚱한 칭찬으로 보상을 높이는 경우</summary>

**B**　칭찬의 유무와 답의 품질을 구분하도록 채점 학습용 대조 사례를 고친다.

[원문 14쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=14) · [공식 풀이 14쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=14)

</details>

<details>
<summary>09　서술형 · PPO 양쪽 부호 검산</summary>

비율 1.4를 1.2로 자른 뒤 이점 +2라면 min(2.8, 2.4) = 2.4다. −2이면 min(−2.8, −2.4) = −2.8이다. 실제 비율은 범위를 벗어날 수 있다.

[원문 15쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=15) · [공식 풀이 15쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=15)

</details>

<details>
<summary>10　서술형 · 결과 보상의 신용 할당</summary>

평균과 표준편차가 0.5라 상대 점수는 1, 1, −1, −1이다. 두 성공 답의 중간 오류를 구별하지 못한다. 접두사별 교사 신호도 이미 틀린 전제나 교사 오류에 영향을 받는다.

[원문 16쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm.pdf#page=16) · [공식 풀이 16쪽](https://cme295.stanford.edu/exams/fall26-cme295-midterm-solutions.pdf#page=16)

</details>

[기출 목차로 ↑](#top) · [전체 목차](README.md)

<a id="exam-5"></a>

## 기말 I　메모리와 추론

[문제 1–4쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=1) · [5강 강의 노트](lessons/05-inference.md) · [확인 문제](lessons/05-inference.md#review)

<details>
<summary>01　객관식 · FlashAttention이 재계산을 감수하는 이유</summary>

**A**　점수와 확률의 큰 행렬을 GPU의 고대역폭 메모리(HBM)에 쓰고 다시 읽는 비용을 아낀다.

[원문 1쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=1) · [공식 풀이 1쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=1)

</details>

<details>
<summary>02　객관식 · 블록 두 개의 출력 평균</summary>

**D**　두 블록의 키 수가 같아도 지수 합이 다를 수 있다. 전체 합에서 각 블록이 차지하는 비율로 가중해야 한다.

[원문 1쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=1) · [공식 풀이 1쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=1)

</details>

<details>
<summary>03　객관식 · 전문가가 다른 GPU에 있다면?</summary>

**B**　선택한 전문가가 있는 GPU에 해당 토큰의 은닉 벡터를 보내고 계산 결과를 돌려받는다.

[원문 2쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=2) · [공식 풀이 2쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=2)

</details>

<details>
<summary>04　객관식 · 접두사 캐시의 근거</summary>

**A**　인과 마스크 때문에 기존 위치는 새 토큰을 볼 수 없다. 입력과 가중치가 같으면 과거 K와 V도 같다.

[원문 2쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=2) · [공식 풀이 2쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=2)

</details>

<details>
<summary>05　객관식 · 페이지 크기를 토큰 한 개로 줄이면?</summary>

**C**　마지막 블록에 남는 공간을 줄이지만 관리할 블록 수가 많아진다.

[원문 2쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=2) · [공식 풀이 2쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=2)

</details>

<details>
<summary>06　객관식 · K와 V를 공유하는 두 헤드</summary>

**B**　쿼리 차이가 점수와 가중치를 바꾸므로 같은 값 벡터들도 다르게 섞인다.

[원문 2쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=2) · [공식 풀이 2쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=2)

</details>

<details>
<summary>07　객관식 · 첫 토큰만 두 배 빨라진다면?</summary>

**C**　101개 중 하나는 이미 나왔다. 0.5/2 + 100 × 0.02 = 2.25초다.

[원문 2쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=2) · [공식 풀이 2쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=2)

</details>

<details>
<summary>08　객관식 · 연산 처리량의 상한</summary>

**D**　초당 2조 바이트 × 바이트당 10회 = 초당 20조 회가 병목이다. 최대 연산량만 100조에서 200조로 늘려도 같다.

[원문 3쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=3) · [공식 풀이 3쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=3)

</details>

<details>
<summary>09　서술형 · 학습 상태 분할</summary>

완전 복제는 GPU당 16 + 16 + 48 = 80 GB, 기울기와 옵티마이저 상태만 4등분하면 16 + 4 + 12 = 32 GB다. 활성값 공간이 더 필요하다. 모두 나누면 20 GB지만 가중치를 모으는 통신이 늘 수 있다.

[원문 3쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=3) · [공식 풀이 3쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=3)

</details>

<details>
<summary>10　서술형 · 초안을 거절한 뒤의 분포</summary>

두 후보의 수락률은 2/3과 1이다. 거절 확률 1/4을 전부 둘째 후보로 보내면 최종 확률은 각각 1/2이다. 목표에서 새로 뽑으면 첫째가 1/2 + 1/8 = 5/8로 치우친다. 수락률이 낮으면 속도 이점도 줄어든다.

[원문 4쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=4) · [공식 풀이 4쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=4)

</details>

[기출 목차로 ↑](#top) · [전체 목차](README.md)

<a id="exam-6"></a>

## 기말 II　검색과 행동

[문제 5–8쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=5) · [6강 강의 노트](lessons/06-retrieval.md) · [확인 문제](lessons/06-retrieval.md#review)

<details>
<summary>01　객관식 · 온도계와 난방기</summary>

**D**　목표에서 현재 온도를 빼야 올릴 양이 정해진다. 관찰을 받기 전에 두 번째 인자를 고정하면 안 된다.

[원문 5쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=5) · [공식 풀이 5쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=5)

</details>

<details>
<summary>02　객관식 · HyDE의 가상 답변</summary>

**B**　질문을 문서와 비슷한 문체로 확장해 임베딩 거리를 좁힐 수 있다. 생성한 내용은 검증할 대상이다.

[원문 5쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=5) · [공식 풀이 5쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=5)

</details>

<details>
<summary>03　객관식 · 도구 사용 기록의 학습 목표</summary>

**B**　요청 x에서 호출 a를, x와 a와 관찰 o에서 최종 답 y를 예측한다. 외부에서 온 o는 조건에만 넣는다.

[원문 5쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=5) · [공식 풀이 5쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=5)

</details>

<details>
<summary>04　객관식 · 두 단계의 검색</summary>

**B**　문서 임베딩을 미리 계산해 후보를 줄이고, 남은 후보만 질문과 함께 읽어 정밀하게 재채점한다.

[원문 5쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=5) · [공식 풀이 5쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=5)

</details>

<details>
<summary>05　객관식 · 모델이 예약 함수를 출력한 순간</summary>

**A**　실행 프로그램이 처리할 요청이 생겼다. 실제 예약 성공은 반환된 결과로 확인한다.

[원문 6쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=6) · [공식 풀이 6쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=6)

</details>

<details>
<summary>06　객관식 · MCP로 통합 비용 줄이기</summary>

**C**　표준을 따르는 클라이언트 여러 개가 같은 도구 서버를 이용할 수 있다.

[원문 6쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=6) · [공식 풀이 6쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=6)

</details>

<details>
<summary>07　객관식 · 접두사 캐시 적중률</summary>

**D**　내용과 순서가 일정한 도구 정의를 먼저 놓고 요청마다 바뀌는 시간과 질문을 뒤로 보낸다.

[원문 6쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=6) · [공식 풀이 6쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=6)

</details>

<details>
<summary>08　객관식 · 예산 제약이 사라진 이유</summary>

**C**　최근 열 메시지만 남기면 첫 요청을 잃을 수 있다. 요약 시 필수 조건을 보존해야 한다.

[원문 6쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=6) · [공식 풀이 6쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=6)

</details>

<details>
<summary>09　서술형 · 후보와 순위의 한계</summary>

상위 E, B, C 중 정답은 두 개다. 정밀도는 2/3, 재현율은 2/4, 첫 정답 순위의 역수는 1/2이다. A, D가 없어 재현율은 최대 1/2이다. 후보 확대나 키워드 검색을 병행하면 누락을 줄일 수 있지만 비용이 든다.

[원문 7쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=7) · [공식 풀이 7쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=7)

</details>

<details>
<summary>10　서술형 · 도구 선택 오류 진단</summary>

같은 수리 기록을 주는 두 도구보다 사진과 일정을 각각 주는 두 도구가 모호한 요청에 더 위험하다. 라우팅은 비용과 혼선을 줄인다. 모델에게 준 도구 목록에 정답이 빠졌으면 라우터, 있는데 안 썼으면 모델 선택을 살핀다.

[원문 8쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=8) · [공식 풀이 8쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=8)

</details>

[기출 목차로 ↑](#top) · [전체 목차](README.md)

<a id="exam-7"></a>

## 기말 III　평가와 검증

[문제 9–12쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=9) · [7강 강의 노트](lessons/07-evaluation.md) · [확인 문제](lessons/07-evaluation.md#review)

<details>
<summary>01　객관식 · 단어가 거의 다 일치하는 오답</summary>

**D**　금지 표현 하나를 빼면 지시가 정반대가 된다. n-그램 중복률은 그 차이를 작게 반영할 수 있다.

[원문 9쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=9) · [공식 풀이 9쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=9)

</details>

<details>
<summary>02　객관식 · 장문 편향</summary>

**C**　불필요한 문장을 더한 답에 가점을 주지 않도록 관련성을 보상하는 채점 예시를 제공한다.

[원문 9쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=9) · [공식 풀이 9쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=9)

</details>

<details>
<summary>03　객관식 · 우연 일치 보정</summary>

**C**　둘 다 대개 합격을 주면 독립적으로 라벨을 골라도 자주 일치한다. κ는 이 기대 일치를 고려한다.

[원문 9쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=9) · [공식 풀이 9쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=9)

</details>

<details>
<summary>04　객관식 · 근거를 먼저 작성시키는 이유</summary>

**D**　자기회귀 모델은 앞에서 쓴 근거를 읽으며 점수를 생성할 수 있다. 순서를 바꾸면 조건이 달라진다.

[원문 9쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=9) · [공식 풀이 9쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=9)

</details>

<details>
<summary>05　객관식 · 비용과 성공률</summary>

**C**　A는 B보다 저렴하고 성공률도 높다. B는 지배된다. C는 더 비싸면서 성공률도 높아 선택지에 남는다.

[원문 9쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=9) · [공식 풀이 9쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=9)

</details>

<details>
<summary>06　객관식 · 두 검사 모두 통과할 비율</summary>

**B**　각각 10%가 탈락하므로 탈락 집합의 합집합은 10–20%다. 둘 다 통과하는 비율은 80–90%다. 독립일 때만 곱해 81%를 얻는다.

[원문 10쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=10) · [공식 풀이 10쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=10)

</details>

<details>
<summary>07　객관식 · 모른다고 답하는 모델</summary>

**A**　두 모델 모두 같은 미사용 문항에 전부 답하게 해야 골라서 답한 효과와 지식 차이를 분리하기 쉽다.

[원문 10쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=10) · [공식 풀이 10쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=10)

</details>

<details>
<summary>08　객관식 · 도구가 아무 결과도 안 준 경우</summary>

**B**　처음 잘못된 단계부터 고친다. 빈 결과나 오류도 명시적으로 반환하도록 도구의 동작을 정한다.

[원문 10쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=10) · [공식 풀이 10쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=10)

</details>

<details>
<summary>09　서술형 · 정답 포함과 다수결</summary>

5개 중 2개가 맞으면 pass@1 추정치는 2/5다. 두 개를 고르는 10쌍 중 오답끼리인 3쌍을 빼면 pass@2는 7/10이다. 표결은 오답 6을 택한다. 특정 오답 확률이 절반을 넘으면 많이 뽑을수록 불리할 수 있다.

[원문 11쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=11) · [공식 풀이 11쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=11)

</details>

<details>
<summary>10　서술형 · 순서를 바꿔도 첫 답을 택하는 심판</summary>

답의 이름을 기준으로 합산하면 한 표씩이다. 프롬프트를 고른 100건을 재사용하면 낙관적인 평가가 된다. 설정을 고정하고 새 표본에 대한 독립적인 사람의 판단과 대조한다.

[원문 12쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=12) · [공식 풀이 12쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=12)

</details>

[기출 목차로 ↑](#top) · [전체 목차](README.md)

<a id="exam-8"></a>

## 기말 IV　확산과 병렬 생성

[문제 13–16쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=13) · [8강 강의 노트](lessons/08-diffusion.md) · [확인 문제](lessons/08-diffusion.md#review)

<details>
<summary>01　객관식 · 여러 단계를 한 단계로 증류</summary>

**D**　각 위치를 실제로 확정한 순간 교사가 그 토큰을 뽑는 데 썼던 분포를 목표로 삼는다.

[원문 13쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=13) · [공식 풀이 13쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=13)

</details>

<details>
<summary>02　객관식 · 순방향에서 이미 가려진 위치</summary>

**A**　흡수 상태라서 이후에도 가려져 있을 확률은 1이다. 전체 마스크 비율 60%와 구분한다.

[원문 13쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=13) · [공식 풀이 13쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=13)

</details>

<details>
<summary>03　객관식 · 학습 때 가릴 비율을 바꾸는 이유</summary>

**A**　생성 도중에는 가려진 비율이 계속 변한다. 여러 난이도에서 복원하는 연습이 필요하다.

[원문 13쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=13) · [공식 풀이 13쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=13)

</details>

<details>
<summary>04　객관식 · 손실을 주는 위치와 기울기</summary>

**D**　가려진 두 단어를 맞힌다. 보이는 단어도 예측에 쓰였으므로 그 입력 표현까지 기울기가 흐를 수 있다.

[원문 13쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=13) · [공식 풀이 13쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=13)

</details>

<details>
<summary>05　객관식 · ELBO의 부호</summary>

**B**　로그우도의 하한에 음수를 곱하면 음의 로그우도에 대한 상한이다. 두 값이 반드시 같지는 않다.

[원문 14쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=14) · [공식 풀이 14쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=14)

</details>

<details>
<summary>06　객관식 · 고정한 프롬프트의 캐시</summary>

**A**　양방향 어텐션에서는 답변의 새 단어가 프롬프트의 은닉 상태도 바꾼다. 이전 값을 쓰면 보통 근사다.

[원문 14쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=14) · [공식 풀이 14쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=14)

</details>

<details>
<summary>07　객관식 · 8회 복원과 64회 생성</summary>

**A**　복원 한 번은 보통 여러 위치를 다시 계산한다. 캐시가 있는 자기회귀 한 걸음과 단가가 다르다.

[원문 14쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=14) · [공식 풀이 14쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=14)

</details>

<details>
<summary>08　객관식 · 예전 확률만 보고 고치는 문제</summary>

**C**　나중에 드러난 단어와 충돌하면 일찍 높은 확률로 선택한 단어도 다시 점검해야 한다.

[원문 14쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=14) · [공식 풀이 14쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=14)

</details>

<details>
<summary>09　서술형 · 한 단계 전의 분포</summary>

보이는 위치는 원래 단어 그대로다. 현재 가려졌다면 이전에도 가려졌을 확률은 0.2/0.6 = 1/3이다. 풀 확률 2/3에 예측을 곱해 마스크, teddy, bear 순으로 1/3, 1/2, 1/6을 얻는다. 학습 시 teddy의 예측 확률은 3/4이다.

[원문 15쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=15) · [공식 풀이 15쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=15)

</details>

<details>
<summary>10　서술형 · 두 단어를 동시에 정할 때</summary>

주어와 동사를 독립적으로 뽑으면 네 쌍이 각각 1/4이고 두 쌍은 수가 맞지 않는다. 하나를 확정한 뒤 그 조건에서 나머지를 다시 예측하면 이상적인 모델에서는 올바른 짝이 정해진다. 한 번 더 계산하는 지연이 든다.

[원문 16쪽](https://cme295.stanford.edu/exams/fall26-cme295-final.pdf#page=16) · [공식 풀이 16쪽](https://cme295.stanford.edu/exams/fall26-cme295-final-solutions.pdf#page=16)

</details>

[기출 목차로 ↑](#top) · [전체 목차](README.md)
