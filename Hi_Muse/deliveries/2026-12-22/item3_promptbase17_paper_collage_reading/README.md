# PromptBase 17호 — Paper Collage Reading Icons for Book Club Newsletters (예시 9장 + 문서) — 하이 / 2026-12-22 / 지시서 12/22(PR #966) 항목 3

## 게이트 판정 (문서 머리)
- 권리 게이트: 통과. Vooy 고객센터 서면 회신(2026-12-20 19:21 KST)로 생성 이미지의 상업 이용·편집·판매가 가능하다고 확인했다. 독점 라이선스 약속 금지, 제3자 권리 침해 금지, 판매처 AI 표시 규정 준수. 한계: 이메일 회신이고 약관 본문에는 같은 문구가 없으며, 모델 제공사 약관 원문은 읽지 못했다.
- 팔릴지 게이트: 제작 지시 확정(Muse 지시서 2026-12-22 항목 3). 하이가 12/21 게이트 문서에 적은 기록은 '부분 충족' — ①수요는 PromptBase가 '명확한 용도'를 찾는다는 안내뿐(판매 수치 없음, 16호 판매 결과도 없음) ②채널: 유사 반려(가이드라인 3.13)·반복 제출(3.4.1) 회피 필요, 라이브 8건·프로필 조회 47·판매 0(Muse 지시서, 2026-12-22 02:44) ③기존 상품과의 차이 3가지 아래 기록 ④유입은 PromptBase 내부 검색(담당 Muse).
- 제작 도구·요금제·판매 근거: Vooy 내장 이미지 생성 도구(모델명 비공개) / 요금제 무료·유료 차이 없음(Vooy 고객센터 서면 회신, 2026-12-20) / 상업 이용·편집 가능, 독점 라이선스 약속 금지, 플랫폼 AI 표시 규정 준수.

## 완성 예시 먼저
제목안: **Paper Collage Reading Icons for Book Club Newsletters**
프롬프트 템플릿:
`Torn-paper collage icon of [subject], [paper color palette] paper, on [background texture] background, flat front view, centered, no text, no people. Handmade torn paper edges with visible fibers.`
예: [subject]=reading armchair / [paper color palette]=mustard yellow, teal and terracotta / [background texture]=kraft paper → test_generations/test_01 참고.

## 구성
- 예시 이미지 9장: 1024×1024 JPG, 장당 229,971~247,315 B. 사람·글자 없음, 같은 찢은 종이 콜라주 질감, 중앙 정면 구도.
- test_generations/ 테스트 생성물 3장 (같은 템플릿으로 변수만 바꿔 생성, 판매 페이지용이 아니라 스타일 일치 확인 기록).
- 예시 9장은 가이드라인 3.10에 맞춰 자르기·필터·글자 추가 같은 편집을 하지 않은 원본 출력이다. 생성 횟수와 재생성 기록은 남기지 않았다.

## 변수 3개와 선택 이유
1. [subject]: 독서 모임 뉴스레터에서 쓰는 소재(책·안경·찻잔·스탠드·책꽂이 등)를 바꿔 쓴다. 구매자가 가장 자주 바꿀 부분이다.
2. [paper color palette]: 뉴스레터 브랜드 색에 맞추려는 용도다. 예시는 겨자 노랑·청록·테라코타를 기본으로 썼고, 테스트에서 세이지·분홍·크림, 네이비 팔레트도 시험했다.
3. [background texture]: 뉴스레터 배경 색감에 맞춘 질감(예: kraft paper)이다. 이번 시험은 kraft paper만 했다.

## 예시와 테스트 생성물의 스타일 일치 기록 (눈으로 비교)
| 테스트 | 변수 | 결과 |
|---|---|---|
| test_01 | reading armchair / 겨자·청록·테라코타 / kraft paper | 예시와 같은 찢은 종이 질감·크라프트 배경·중앙 정면 구도. 일치 |
| test_02 | library card catalog drawer / 세이지·분홍·크림 / kraft paper | 찢은 종이 가장자리·질감은 같음. 팔레트가 다르고 배경 크라프트 색이 조금 더 붉고 섬유 무늬가 큼. 대체로 일치 |
| test_03 | open notebook with a pencil / 네이비·겨자·테라코타 / kraft paper | 찢은 종이 질감·구도 일치. 배경 크라프트 톤이 예시보다 약간 밝음. 대체로 일치 |
- 결론: 같은 템플릿으로 소재·팔레트를 바꿔도 질감·구도 계열은 예시와 같게 나왔다. 단 3회, 같은 도구(Vooy 내장 도구)에서만 시험했고, 구매자가 쓸 다른 모델에서의 재현은 확인하지 못했다.
- 예시 9장은 팔레트가 거의 같아(03·09·08은 일부 다른 색 포함) 팔레트 변수의 폭은 테스트 02·03으로만 확인했다.

## 이미지별 대체 텍스트 (1줄씩)
| 번호 | 파일 | 크기(B) | 대체 텍스트 |
|---|---|---|---|
| 1 | example_01_open_book_fan.jpg | 244,738 | 펼친 책의 페이지가 부채처럼 퍼진 찢은 종이 콜라주 (겨자 노랑·청록·테라코타) |
| 2 | example_02_book_stack_bookmark.jpg | 247,315 | 북마크가 꽂힌 세 권의 책 더미 |
| 3 | example_03_glasses_on_book.jpg | 229,971 | 둥근 안경이 놓인 빨간 책 |
| 4 | example_04_teacup_and_book.jpg | 243,006 | 김이 오르는 찻잔과 책 한 권 |
| 5 | example_05_reading_lamp.jpg | 234,895 | 불이 켜진 독서 스탠드와 빛줄기 |
| 6 | example_06_small_bookshelf.jpg | 231,188 | 두 칸 작은 책꽂이와 꽂힌 책들 |
| 7 | example_07_bookmark_tassel.jpg | 241,810 | 술이 달린 북마크가 꽂힌 청록 책 |
| 8 | example_08_owl_on_book.jpg | 241,242 | 펼친 책 위에 앉은 부엉이 |
| 9 | example_09_sprout_from_book.jpg | 233,660 | 펼친 책에서 새싹이 돋아난 모습 |

## 기존 상품(16호 3D Clay Autumn Forest World)과의 차이 3가지
1. 질감: 점토(3D 클레이) → 찢은 종이 콜라주.
2. 용도: 스티커·아이콘·동화책·가을 시즌 자료 → 북클럽 뉴스레터 독서 아이콘.
3. 변수 구조: 16호는 소재 1개만 바꾸는 세트형 → 17호는 {subject}/{paper color palette}/{background texture} 3변수. 배경도 크림 단색 → 크라프트 종이 질감으로 다르다.
- 판매 페이지 제목·설명 첫 문장은 용도 중심(book club newsletters)으로 쓰는 것을 제안한다. 유사 반려(3.13) 회피 판단은 Muse가 한다.

## 한계
- 팔릴지에 대한 수치 근거는 없다.
- 예시 9장을 만들 때 쓴 프롬프트 원문은 이 문서에 옮겨 두지 못했다. 위 템플릿은 같은 구조(찢은 종이 콜라주·크라프트·정면 중앙·글자와 사람 없음)로 새로 정리한 것이며, 테스트 3장은 이 템플릿 그대로 생성했다. 판매 전에 Muse가 9장과 템플릿의 일치를 한 번 더 봐 주길 권한다.
- 03번 안경 렌즈의 겹침, 08번 부엉이 눈(검은 눈)처럼 질감이 조금 다른 부분이 있다. 확대 검수는 하지 못했다.
- 가이드라인 예시 장수 기준은 페이지에서 명확히 확인하지 못했다. 가이드라인은 2026-12-21에 읽은 내용이다.
