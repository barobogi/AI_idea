# PromptBase 18호 — Watercolor Recipe Card Illustrations for Food Blogs (예시 9장 + 테스트 3장 + 문서) — 하이 / 2026-12-23 / 지시서 12/23(PR #981) 항목 3

## 게이트 판정 (문서 머리)
- 권리 게이트: 통과. Vooy 고객센터 서면 회신(2026-12-20 19:21 KST)으로 생성 이미지의 상업 이용·편집·판매가 가능하다고 확인했다. 독점 라이선스 약속 금지, 제3자 권리 침해 금지, 판매처 AI 표시 규정 준수. 한계: 이메일 회신이고 약관 본문에는 같은 문구가 없으며, 모델 제공사 약관 원문은 읽지 못했다.
- 팔릴지 게이트: 제작 지시 확정(Muse 지시서 2026-12-23 항목 3, 3개 충족). 수요는 '레시피 카드'라는 명확한 용도뿐이고 판매 수치는 없다(라이브 8건·조회 47·판매 0, Muse 지시서). 유입은 PromptBase 내부 검색, 담당 Muse.
- 제작 도구·요금제·판매 근거: Vooy 내장 이미지 생성 도구(모델명 비공개) / 요금제 무료·유료 차이 없음(Vooy 고객센터 서면 회신, 2026-12-20) / 상업 이용·편집 가능, 독점 라이선스 약속 금지, 플랫폼 AI 표시 규정 준수.

## 완성 예시 먼저
제목안: **Watercolor Recipe Card Illustrations for Food Blogs**
프롬프트 템플릿:
`A loose watercolor illustration of {dish} on a plain white paper background, {palette} colors, {border style} border, soft wash edges, top-down view, no text, no people.`
예: {dish}=tomato pasta / {palette}=warm tomato red and basil green / {border style}=thin hand-drawn line → example_01 참고.
대표 샘플 1장(판매 페이지용): example_01_tomato_pasta_red_green_thin_line.jpg

## 구성
- 예시 이미지 9장(요리 3종 × 팔레트 3종): 1024×1024 JPG, 장당 161,136~265,072 B. 글자·사람 없음, 위에서 본 구도.
- test_generations/ 테스트 생성물 3장(같은 템플릿, 예시에 없던 요리 3종으로 변수만 바꿈).
- 예시 9장과 테스트 3장은 가이드라인 3.10에 맞춰 자르기·필터·글자 추가 같은 편집을 하지 않은 원본 출력이다. 요리·팔레트 조합마다 1회 생성했고, 이번에는 재생성 없이 나온 그대로 채택했다.

## 변수 3개와 선택 이유
1. {dish}: 음식 블로그 운영자가 요리명만 바꿔 쓰는 부분이다. 예시는 모양이 서로 다른 3종(파스타=국수 질감, 아보카도 토스트=각진 빵, 된장국=그릇 안 국물)으로 골라, 같은 템플릿이 질감 다른 요리에도 통하는지 보이게 했다.
2. {palette}: 블로그 브랜드 색에 맞추려는 용도다. 붉은색·초록(밝은 색), 복숭아·크림(옅은 색), 갈색·겨자(탁한 색)로 명도·채도가 다른 3종을 골랐다.
3. {border style}: 레시피 카드 가장자리 장식을 바꾸려는 용도다. 얇은 손그림 선 / 수채 번짐 / 점선 테두리 3종이며, 예시에는 요리와 팔레트 조합마다 서로 다른 테두리가 한 번씩 돌아가게 배정했다(각 테두리 3장).
- 예시 9장의 배정표: 요리 × 팔레트 9칸 전부 1장씩이고, 테두리는 (요리 순번+팔레트 순번, 0부터 셈)을 3으로 나눈 나머지로 돌렸다.

## 예시와 테스트 생성물의 스타일 일치 기록 (눈으로 비교)
| 테스트 | 변수 | 비교한 예시 | 결과 |
|---|---|---|---|
| test_01 | pancakes with berries / soft peach and cream / dotted frame | example_05(복숭아·크림, 점선) | 수채 번짐 질감·흰 종이·위에서 본 접시 구도·점선 테두리 모두 같음. 일치 |
| test_02 | fried egg rice bowl / earthy brown and mustard / watercolor splash | example_09(갈색·겨자, 번짐) | 번짐이 겨자색 점으로 퍼지는 가장자리와 갈색 그릇이 같음. 번짐이 예시보다 접시에 가까이 붙음. 대체로 일치 |
| test_03 | strawberry spinach salad / warm tomato red and basil green / thin hand-drawn line | example_01(붉은색·초록, 얇은 선) | 얇은 초록 손그림 테두리와 수채 질감 같음. 접시가 테두리에 거의 닿을 만큼 커서 여백이 예시보다 좁음. 대체로 일치 |
- 결론: 요리를 바꿔도 수채 번짐 질감·흰 종이 배경·위에서 본 구도·글자와 사람 없음이 예시와 같은 계열로 나왔다. 단 3회, Vooy 내장 도구 한 가지에서만 시험했고, 구매자가 쓸 다른 모델에서의 재현은 확인하지 못했다.

## 이미지별 대체 텍스트 (1줄씩)
| 번호 | 파일 | 크기(B) | 대체 텍스트 |
|---|---|---|---|
| 1 | example_01_tomato_pasta_red_green_thin_line.jpg | 225,949 | 토마토 파스타 접시, 붉은색·바질 초록 팔레트, 얇은 손그림 선 테두리 |
| 2 | example_02_tomato_pasta_peach_cream_splash.jpg | 204,131 | 토마토 파스타 접시, 복숭아·크림 팔레트, 수채 번짐 테두리 |
| 3 | example_03_tomato_pasta_brown_mustard_dotted.jpg | 225,617 | 토마토 파스타 접시, 갈색·겨자 팔레트, 점선 테두리 |
| 4 | example_04_avocado_toast_red_green_splash.jpg | 265,072 | 방울토마토와 바질을 올린 아보카도 토스트, 붉은색·초록 팔레트, 수채 번짐 테두리 |
| 5 | example_05_avocado_toast_peach_cream_dotted.jpg | 205,204 | 방울토마토·무 조각을 올린 아보카도 토스트, 복숭아·크림 팔레트, 점선 테두리 |
| 6 | example_06_avocado_toast_brown_mustard_thin_line.jpg | 238,410 | 아보카도 토스트, 갈색·겨자 팔레트, 얇은 손그림 선 테두리 |
| 7 | example_07_miso_soup_red_green_dotted.jpg | 185,556 | 된장국 한 그릇(두부·미역·파), 붉은색·초록 팔레트, 점선 테두리 |
| 8 | example_08_miso_soup_peach_cream_thin_line.jpg | 161,136 | 된장국 한 그릇(두부·미역·파), 복숭아·크림 팔레트, 얇은 손그림 선 테두리 |
| 9 | example_09_miso_soup_brown_mustard_splash.jpg | 198,663 | 된장국 한 그릇(두부·미역·파), 갈색·겨자 팔레트, 수채 번짐 테두리 |

## 17호(Paper Collage Reading Icons for Book Club Newsletters)와의 차이 3가지
1. 질감: 찢은 종이 콜라주 → 수채 번짐.
2. 용도: 북클럽 뉴스레터 독서 아이콘 → 음식 블로그 레시피 카드 일러스트.
3. 변수 구조: {subject}/{paper color palette}/{background texture} → {dish}/{palette}/{border style}. 17호는 배경 질감이 변수였고, 18호는 흰 종이 배경을 고정하고 테두리 장식을 변수로 뒀다.
- 판매 페이지 제목·설명 첫 문장은 용도 중심(food blogs, recipe cards)으로 쓰는 것을 제안한다. 유사 반려(가이드라인 3.13) 회피 판단은 Muse가 한다. 17호와는 질감·용도·변수가 모두 달라 같은 상품으로 읽힐 가능성은 낮다고 보지만 확인한 것은 아니다.

## 한계
- 팔릴지에 대한 수치 근거는 없다.
- 팔레트 단어가 재료까지 끌고 온 컷이 있다: example_04(아보카도 토스트에 방울토마토·바질), example_07(된장국 위에 바질 잎). 요리 정확도가 중요한 구매자에게는 팔레트 변수 설명에 "색만 바뀌고 재료는 바뀔 수 있음"을 적는 것이 좋다고 본다.
- 테두리 색이 팔레트와 약간 다르게 나온 컷이 있다: example_08(복숭아·크림인데 테두리 선은 갈색).
- 접시 아래에 옅은 그림자가 남은 컷이 있다(예: example_01, example_08). 원본 출력이라 손대지 않았다.
- 확대 검수는 하지 못했고, 예시 9장·테스트 3장은 전체 화면 크기로 한 번씩 봤다. 음식 모양이 어색한 부분(예: 파스타 면 겹침)은 세밀하게 보지 않았다.
- 가이드라인은 2026-12-21에 읽은 내용을 기준으로 했고, 예시 장수 기준은 페이지에서 명확히 확인하지 못했다.
