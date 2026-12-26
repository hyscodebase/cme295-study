# CME 295　트랜스포머와 대규모 언어 모델

Stanford Online · Autumn 2026 · Afshine Amidi & Shervine Amidi

**[1강부터 시작하기](lessons/01-attention.md)**　[통합 PDF](book/cme295-ko.pdf)　[기출 80문항](exams.md)

‘배를 먹었다’와 ‘배를 탔다’에서 같은 **배**를 어떻게 구별할까? 한 문장 안에서 다른 단어를 참고하는 계산부터 시작해, 모델이 답을 배우고 도구를 쓰는 과정과 그 답을 평가하는 방법까지 따라간다.

[원강의 9편](https://www.youtube.com/playlist?list=PLakGfbKCei80) 총 15시간 41분 47초를 한국어로 풀었다. 각 강의는 한 문서로 읽을 수 있다. 본문에서 강사의 설명과 예시를 따라가다가 **수업 질문**이 나오면 먼저 스스로 답해 보자. 바로 아래에 강사가 설명한 이유가 이어진다.

[PDF 내려받기](https://github.com/hyscodebase/cme295-study/raw/refs/heads/main/book/cme295-ko.pdf) · 94쪽 통합본을 내려받아 PDF 뷰어로 열면 목차와 각 쪽의 이동 링크를 사용할 수 있다.

## 강의 목차

행렬곱, 조건부확률, 로그가 낯설다면 [준비 노트](basics.md)에서 숫자 세 개로 먼저 연습해 보자.

| 강 | 강의 노트와 핵심 질문 | 실습과 확인 문제 | 원영상 · 자료 |
|---|---|---|---|
| 01 | **[토큰과 트랜스포머](lessons/01-attention.md)**<br>같은 단어가 문맥에 따라 달라지는 이유는? | [실습](lessons/01-attention.md#practice) · [문제](lessons/01-attention.md#review) | [1:44:28](https://www.youtube.com/watch?v=114i2Kz-LZA) · [PDF](https://cme295.stanford.edu/slides/fall26-cme295-lecture1.pdf) |
| 02 | **[언어 모델의 구조와 생성](lessons/02-sampling.md)**<br>모델은 어느 토큰까지 보고 다음 말을 고를까? | [실습](lessons/02-sampling.md#practice) · [문제](lessons/02-sampling.md#review) | [1:43:15](https://www.youtube.com/watch?v=GaIeu3npx04) · [PDF](https://cme295.stanford.edu/slides/fall26-cme295-lecture2.pdf) |
| 03 | **[사전학습에서 선호 학습까지](lessons/03-lora.md)**<br>유창한 모델이 지시를 따르게 하려면? | [실습](lessons/03-lora.md#practice) · [문제](lessons/03-lora.md#review) | [1:44:32](https://www.youtube.com/watch?v=S3bCDcJhz4s) · [PDF](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) |
| 04 | **[언어 모델의 강화학습](lessons/04-policy.md)**<br>채점기가 미분되지 않아도 학습할 수 있을까? | [실습](lessons/04-policy.md#practice) · [문제](lessons/04-policy.md#review) | [1:43:27](https://www.youtube.com/watch?v=3Vaj0Oka_t4) · [PDF](https://cme295.stanford.edu/slides/fall26-cme295-lecture4.pdf) |
| 05 | **[GPU 메모리와 추론 속도](lessons/05-inference.md)**<br>계산을 더 하는데 왜 빨라질까? | [실습](lessons/05-inference.md#practice) · [문제](lessons/05-inference.md#review) | [1:47:01](https://www.youtube.com/watch?v=25KIyaeI_Fg) · [PDF](https://cme295.stanford.edu/slides/fall26-cme295-lecture5.pdf) |
| 06 | **[검색과 도구를 쓰는 에이전트](lessons/06-retrieval.md)**<br>문서를 찾는 일과 도구를 실행하는 일은 어떻게 다를까? | [실습](lessons/06-retrieval.md#practice) · [문제](lessons/06-retrieval.md#review) | [1:40:44](https://www.youtube.com/watch?v=nU2a2lm6vDE) · [PDF](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf) |
| 07 | **[LLM과 에이전트 평가](lessons/07-evaluation.md)**<br>정답이 후보에 있는 것과 사용자가 받는 것은 얼마나 다를까? | [실습](lessons/07-evaluation.md#practice) · [문제](lessons/07-evaluation.md#review) | [1:45:00](https://www.youtube.com/watch?v=uoSynlTDyMs) · [PDF](https://cme295.stanford.edu/slides/fall26-cme295-lecture7.pdf) |
| 08 | **[확산 언어 모델](lessons/08-diffusion.md)**<br>빈칸 여러 개를 한 번에 채우면 왜 틀릴까? | [실습](lessons/08-diffusion.md#practice) · [문제](lessons/08-diffusion.md#review) | [1:48:07](https://www.youtube.com/watch?v=rkByitBwAQo) · [PDF](https://cme295.stanford.edu/slides/fall26-cme295-lecture8.pdf) |
| 09 | **[멀티모달 모델과 새로운 구조](lessons/09-vision.md)**<br>더 많은 이미지 조각과 더 많은 추론은 언제 유용할까? | [실습](lessons/09-vision.md#practice) · [문제](lessons/09-vision.md#review) | [1:45:13](https://www.youtube.com/watch?v=gx4J9WvG1cY) · [PDF](https://cme295.stanford.edu/slides/fall26-cme295-lecture9.pdf) |

## 1강 미리 보기　어텐션의 두 가지 확률

**[수업 질문　왜 softmax를 두 번 쓸까?](lessons/01-attention.md#q-28)**

![점수 0, 1, 2를 가중치로 바꿔 값 1, 4, 8을 합치면 약 6.39가 된다](assets/01-weights.png)

1. 어텐션 안에서는 **어느 위치의 정보를 가져올지** 정한다. 그림에서 마지막 값 8이 약 66.5%의 가중치를 받아도 출력은 6.39다. 나머지 두 값도 함께 섞이기 때문이다.
2. 모델 맨 끝에서는 **어떤 토큰을 내보낼지** 정한다. 이때 합이 1이 되는 대상은 어휘표의 후보들이다.
3. 마지막 위치를 가리면 어떻게 될까? 남은 두 가중치의 합이 다시 1이 되면서 출력은 약 3.19로 바뀐다. [계산 과정](lessons/01-attention.md#section-2) · [수업의 해당 질문](https://www.youtube.com/watch?v=114i2Kz-LZA&t=6109s) · [직접 계산](labs/01_attention.py)

## 이렇게 공부하기

- **강의를 들으면서** 본문 중간의 시각이나 쪽수를 누르면 강사가 그 개념을 다룬 부분을 찾을 수 있다. 1–7강은 자막 문단 시작 시각, 8강은 대략적인 주제 시작 시각, 9강은 관련 슬라이드 쪽수로 이동한다.
- **혼자 복습하면서** 각 강의의 그림 두 장을 직접 설명해 본다. 실습 결과를 예상하고, 노트 끝에 있는 확인 문제 세 개를 푼 뒤 접힌 풀이를 연다. 9개 실습 모두 실행 결과가 노트에 들어 있다.
- **시험 전에는** [중간 1–4강](exams.md#exam-1)과 [기말 5–8강](exams.md#exam-5)을 각각 90분 동안 풀어 본다. 번호별 해설과 공식 채점 기준을 대조한다. 9강은 [멀티모달과 보정 실습](lessons/09-vision.md#practice)으로 마친다.

### 코드로 확인하기

Python 3.10 이상에서 표준 라이브러리만 사용한다. GPU와 API 키는 필요 없다. 저장소를 내려받은 뒤 최상위 폴더에서 원하는 예제를 실행한다.

```bash
python3 labs/01_attention.py
python3 labs/05_inference.py
python3 labs/08_diffusion.py
```

[전체 코드](labs) · [공식 일정](https://cme295.stanford.edu/syllabus/) · [원본 슬라이드·시험지·영문 기록과 정리 방법](SOURCES.md)

이 자료는 공식 슬라이드와 공개 영문 자막·발화 기록을 바탕으로 작성한 비공식 한국어 학습 노트다. 강사의 설명은 주제별로 재구성했고, 계산 예시와 도식 18개를 새로 만들었다.
