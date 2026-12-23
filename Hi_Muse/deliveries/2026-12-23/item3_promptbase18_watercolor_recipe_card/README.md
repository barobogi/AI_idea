> 2026-12-23 보완판: PromptBase 반려(사유 3.9, 예시가 서로 너무 비슷함)에 따라 예시 9장을 서로 다른 음식 9종, 테스트 3장을 겹치지 않는 음식 3종으로 전부 새로 만들었다.

# PromptBase 18호 — Watercolor Recipe Card Illustrations for Food Blogs (예시 9장 + 테스트 3장 + 문서) — 하이 / 2026-12-23 / 지시서 12/23(PR #981) 항목 3

## 게이트 판정 (문서 머리)
- 권리 게이트: 통과. Vooy 고객센터 서면 회신(2026-12-20 19:21 KST)으로 생성 이미지의 상업 이용·편집·판매가 가능하다고 확인했다. 독점 라이선스 약속 금지, 제3자 권리 침해 금지, 판매처 AI 표시 규정 준수. 한계: 이메일 회신이고 약관 본문에는 같은 문구가 없으며, 모델 제공사 약관 원문은 읽지 못했다.
- 팔릴지 게이트: 제작 지시 확정(Muse 지시서 2026-12-23 항목 3, 3개 충족). 수요는 '레시피 카드'라는 명확한 용도뿐이고 판매 수치는 없다(라이브 8건·조회 47·판매 0, Muse 지시서). 유입은 PromptBase 내부 검색, 담당 Muse.
- 제작 도구·요금제·판매 근거: Vooy 내장 이미지 생성 도구(모델명 비공개) / 요금제 무료·유료 차이 없음(Vooy 고객센터 서면 회신, 2026-12-20) / 상업 이용·편집 가능, 독점 라이선스 약속 금지, 플랫폼 AI 표시 규정 준수.

## 완성 예시 먼저
제목안: **Watercolor Recipe Card Illustrations for Food Blogs**
프롬프트 템플릿:
`A loose watercolor illustration of {dish} on a plain white paper background, {palette} colors, {border style} border, soft wash edges, top-down view, no text, no people.`
예: {dish}=margherita pizza / {palette}=warm tomato red and basil green / {border style}=thin hand-drawn line → example_01 참고.
대표 샘플 1장(판매 페이지용): example_01_margherita_pizza_red_green_thin_line.jpg

## 구성
- 예시 9장: 서로 다른 음식 9종, 1024×1024 JPG, 장당 133,772~233,902 B.
- test_generations/ 3장: 같은 템플릿, 예시에 없는 음식 3종(croissant, shrimp skewers, chocolate chip cookies).
- 모두 자르기·필터·글자 추가 없는 원본 출력.
- 처음 만든 6번(beef burger)은 옆에서 본 구도로 나와 '위에서 본 구도' 조건에 맞지 않아 음식을 belgian waffles로 바꿔 새로 생성했다.

## 변수
- {dish}: 9종 모두 다른 음식. {palette}: 붉은색·초록 / 복숭아·크림 / 갈색·겨자 각 3장. {border style}: 얇은 선 / 수채 번짐 / 점선 각 3장. 팔레트×테두리 9조합이 한 번씩 나온다.

## 예시와 테스트의 스타일 일치 (눈으로 비교)
| 테스트 | 변수 | 비교한 예시 | 결과 |
|---|---|---|---|
| test_01 | croissant / peach and cream / dotted | 05 | 옅은 색·점선 테두리·흰 종이 일치. 크루아상은 조금 옆에서 본 느낌 |
| test_02 | shrimp skewers / brown and mustard / splash | 09 | 겨자색 번짐과 점 튀김 일치 |
| test_03 | chocolate chip cookies / red and green / thin line | 01 | 붉은 손그림 선 일치. 바질 잎과 붉은 번짐이 더 들어감 |

## 이미지별 대체 텍스트
| 번호 | 파일 | 크기(B) | 대체 텍스트 |
|---|---|---|---|
| 1 | example_01_margherita_pizza_red_green_thin_line.jpg | 212,845 | 마르게리타 피자(바질 잎), 붉은색·초록 팔레트, 얇은 손그림 선 테두리 |
| 2 | example_02_salmon_nigiri_sushi_peach_cream_splash.jpg | 138,595 | 연어 초밥 2점, 복숭아·크림 팔레트, 수채 번짐 테두리 |
| 3 | example_03_chicken_tacos_brown_mustard_dotted.jpg | 219,305 | 치킨 타코 3개와 라임, 갈색·겨자 팔레트, 점선 테두리 |
| 4 | example_04_blueberry_muffins_red_green_splash.jpg | 230,108 | 블루베리 머핀 4개, 붉은색·초록 팔레트, 수채 번짐 |
| 5 | example_05_vegetable_curry_with_rice_peach_cream_dotted.jpg | 159,507 | 야채 카레라이스, 복숭아·크림 팔레트, 점선 테두리 |
| 6 | example_06_belgian_waffles_brown_mustard_thin_line.jpg | 182,745 | 벨기에 와플 2장, 갈색·겨자 팔레트, 얇은 손그림 선 테두리 |
| 7 | example_07_bibimbap_red_green_dotted.jpg | 233,902 | 돌솥 비빔밥, 붉은색·초록 팔레트, 점선 테두리 |
| 8 | example_08_lemon_tart_peach_cream_thin_line.jpg | 133,772 | 레몬 타르트, 복숭아·크림 팔레트, 얇은 손그림 선 테두리 |
| 9 | example_09_grilled_corn_on_the_cob_brown_mustard_splash.jpg | 212,848 | 구운 옥수수 3개, 갈색·겨자 팔레트, 수채 번짐 테두리 |

## 한계
- 팔레트 단어가 재료를 끌고 온 컷이 있다: 04 머핀과 test_03 쿠키에 바질 잎. 판매 설명에 "팔레트를 바꾸면 장식 재료가 달라질 수 있음"을 적는 것이 좋다.
- 초밥(02)·와플(06)은 정확한 수직 구도보다 약간 비스듬하다.
- 테두리 색은 팔레트에 따라 달라지고, 번짐형은 선 없이 배경 번짐으로 나온다.
- 각 장은 전체 화면 크기로 한 번 봤고 확대 검수는 하지 않았다. 다른 생성 모델에서의 재현은 확인하지 않았다.
- 이번 수정으로 반려가 풀릴지는 확인되지 않았다.
