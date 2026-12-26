# CME 295　트랜스포머와 대규모 언어 모델

Stanford Online · Autumn 2026 · Afshine Amidi & Shervine Amidi

**[1강부터 시작하기](lessons/01-attention.md)**　[강사의 설명과 질문 따라가기](talks/01.md)　[통합 PDF](book/cme295-ko.pdf)　[기출 80문항](exams.md)

‘배를 먹었다’와 ‘배를 탔다’에서 같은 **배**를 어떻게 구별할까? 한 문장 안에서 다른 단어를 참고하는 계산부터 시작해, 모델이 답을 배우고 도구를 쓰는 과정과 그 답을 평가하는 방법까지 따라간다.

[원강의 9편](https://www.youtube.com/playlist?list=PLakGfbKCei80) 총 15시간 41분 47초를 한국어로 풀었다. **개념 노트**는 계산과 그림으로 원리를 익히는 글이고, **강의 해설**은 수업 순서대로 강사의 비유와 질의응답을 따라가는 글이다. 강의별로 두 글을 서로 연결했다.

[PDF 내려받기](https://github.com/hyscodebase/cme295-study/raw/refs/heads/main/book/cme295-ko.pdf) · 94쪽 통합본을 내려받아 PDF 뷰어로 열면 목차와 각 쪽의 이동 링크를 사용할 수 있다.

## 강의 목차

행렬곱, 조건부확률, 로그가 낯설다면 [준비 노트](basics.md)에서 숫자 세 개로 먼저 연습해 보자.

| 강 | 개념 노트와 핵심 질문 | 강의 흐름 | Python | 원영상 · 자료 |
|---|---|---|---|---|
| 01 | **[토큰과 트랜스포머](lessons/01-attention.md)**<br>같은 단어가 문맥에 따라 달라지는 이유는? | [해설 28개](talks/01.md) | [실습](labs/01_attention.py) | [1:44:28](https://www.youtube.com/watch?v=114i2Kz-LZA) · [PDF](https://cme295.stanford.edu/slides/fall26-cme295-lecture1.pdf) |
| 02 | **[언어 모델의 구조와 생성](lessons/02-sampling.md)**<br>모델은 어느 토큰까지 보고 다음 말을 고를까? | [해설 28개](talks/02.md) | [실습](labs/02_sampling.py) | [1:43:15](https://www.youtube.com/watch?v=GaIeu3npx04) · [PDF](https://cme295.stanford.edu/slides/fall26-cme295-lecture2.pdf) |
| 03 | **[사전학습에서 선호 학습까지](lessons/03-lora.md)**<br>유창한 모델이 지시를 따르게 하려면? | [해설 28개](talks/03.md) | [실습](labs/03_lora.py) | [1:44:32](https://www.youtube.com/watch?v=S3bCDcJhz4s) · [PDF](https://cme295.stanford.edu/slides/fall26-cme295-lecture3.pdf) |
| 04 | **[언어 모델의 강화학습](lessons/04-policy.md)**<br>채점기가 미분되지 않아도 학습할 수 있을까? | [해설 28개](talks/04.md) | [실습](labs/04_policy.py) | [1:43:27](https://www.youtube.com/watch?v=3Vaj0Oka_t4) · [PDF](https://cme295.stanford.edu/slides/fall26-cme295-lecture4.pdf) |
| 05 | **[GPU 메모리와 추론 속도](lessons/05-inference.md)**<br>계산을 더 하는데 왜 빨라질까? | [해설 28개](talks/05.md) | [실습](labs/05_inference.py) | [1:47:01](https://www.youtube.com/watch?v=25KIyaeI_Fg) · [PDF](https://cme295.stanford.edu/slides/fall26-cme295-lecture5.pdf) |
| 06 | **[검색과 도구를 쓰는 에이전트](lessons/06-retrieval.md)**<br>문서를 찾는 일과 도구를 실행하는 일은 어떻게 다를까? | [해설 28개](talks/06.md) | [실습](labs/06_retrieval.py) | [1:40:44](https://www.youtube.com/watch?v=nU2a2lm6vDE) · [PDF](https://cme295.stanford.edu/slides/fall26-cme295-lecture6.pdf) |
| 07 | **[LLM과 에이전트 평가](lessons/07-evaluation.md)**<br>정답이 후보에 있는 것과 사용자가 받는 것은 얼마나 다를까? | [해설 28개](talks/07.md) | [실습](labs/07_evaluation.py) | [1:45:00](https://www.youtube.com/watch?v=uoSynlTDyMs) · [PDF](https://cme295.stanford.edu/slides/fall26-cme295-lecture7.pdf) |
| 08 | **[확산 언어 모델](lessons/08-diffusion.md)**<br>빈칸 여러 개를 한 번에 채우면 왜 틀릴까? | [해설 28개](talks/08.md) | [실습](labs/08_diffusion.py) | [1:48:07](https://www.youtube.com/watch?v=rkByitBwAQo) · [PDF](https://cme295.stanford.edu/slides/fall26-cme295-lecture8.pdf) |
| 09 | **[멀티모달 모델과 새로운 구조](lessons/09-vision.md)**<br>더 많은 이미지 조각과 더 많은 추론은 언제 유용할까? | [해설 28개](talks/09.md) | [실습](labs/09_vision.py) | [1:45:13](https://www.youtube.com/watch?v=gx4J9WvG1cY) · [PDF](https://cme295.stanford.edu/slides/fall26-cme295-lecture9.pdf) |

## 1강 미리 보기　어텐션의 두 가지 확률

강의 마지막에 나오는 질문 하나가 모델 전체를 이해하는 데 도움이 된다. **왜 softmax를 두 번 쓸까?**

![점수 0, 1, 2를 가중치로 바꿔 값 1, 4, 8을 합치면 약 6.39가 된다](assets/01-weights.png)

1. 어텐션 안에서는 **어느 위치의 정보를 가져올지** 정한다. 그림에서 마지막 값 8이 약 66.5%의 가중치를 받아도 출력은 6.39다. 나머지 두 값도 함께 섞이기 때문이다.
2. 모델 맨 끝에서는 **어떤 토큰을 내보낼지** 정한다. 이때 합이 1이 되는 대상은 어휘표의 후보들이다.
3. 마지막 위치를 가리면 어떻게 될까? 남은 두 가중치의 합이 다시 1이 되면서 출력은 약 3.19로 바뀐다. [계산 과정](lessons/01-attention.md) · [수업의 해당 질문](https://www.youtube.com/watch?v=114i2Kz-LZA&t=6109s) · [직접 계산](labs/01_attention.py)

## 이렇게 공부하기

- **강의를 들으면서** 해설 252개 중 궁금한 소제목을 찾는다. 1–7강은 자막 문단 시작 시각, 8강은 대략적인 주제 시작 시각, 9강은 관련 슬라이드 쪽수로 이동한다.
- **혼자 복습하면서** 각 강의의 그림 두 장을 직접 설명해 본다. 실습 결과를 예상하고, 노트 끝에 있는 확인 문제 세 개를 푼 뒤 접힌 풀이를 연다. 9개 실습 모두 실행 결과가 노트에 들어 있다.
- **시험 전에는** [중간 1–4강](exams.md#exam-1)과 [기말 5–8강](exams.md#exam-5)을 각각 90분 동안 풀어 본다. 번호별 해설과 공식 채점 기준을 대조한다. 9강은 [멀티모달과 보정 실습](lessons/09-vision.md)으로 마친다.

### 코드로 확인하기

Python 3.10 이상에서 표준 라이브러리만 사용한다. GPU와 API 키는 필요 없다. 저장소를 내려받은 뒤 최상위 폴더에서 원하는 예제를 실행한다.

```bash
python3 labs/01_attention.py
python3 labs/05_inference.py
python3 labs/08_diffusion.py
```

[전체 코드](labs) · [공식 일정](https://cme295.stanford.edu/syllabus/) · [원본 슬라이드·시험지·영문 기록과 정리 방법](SOURCES.md)

이 자료는 공식 슬라이드와 공개 영문 자막·발화 기록을 바탕으로 작성한 비공식 한국어 학습 노트다. 강사의 설명은 주제별로 재구성했고, 계산 예시와 도식 18개를 새로 만들었다.
