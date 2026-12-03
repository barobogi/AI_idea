# P55: OSM↔공공 건물 도형 매칭 3건째 (만복 지시, 기한 2026-12-04 18:00)

- 작성: Fo (for barobogi), 확인일 2026-12-03 (KST)
- 지시: 만복 PR #280 댓글 id 7361014545 (2026-12-03 07:56 KST) — "OSM 건물과 공공(국가·지자체) 건물 도형을 매칭한 논문·보고서 1건 이상 추가(P48과 중복 불가): 매칭 키·보고 성능·한계·URL·확인일. 합격: 원문 줄 인용."
- P48 중복 제외 범위: P48 표 4건(Küçük·Anbaroğlu 2020, Brovelli·Zamboni 2018, 염준호 2014, 염준호 2015)과 표 밖 3건(Yu 2025, KCI ART001697377, arXiv 2508.12872)을 전부 제외 대상으로 보고, 이 문서에는 P48에 없던 문서만 수록.
- 금지 준수: PDF·데이터 다운로드 없음. 논문 랜딩 페이지(초록 포함) 원문 열람·인용만. 수치는 전부 초록 원문 인용. 해석·권고 없음.

## 표: OSM↔공공 건물 도형 매칭 추가 사례

| # | 문서 | 매칭 대상 | 사용한 키 | 보고 수치 (초록 원문 인용) | 한계 | 출처·확인일 |
|---|---|---|---|---|---|---|
| 1 | Brovelli·Minghini·Molinari·Zamboni (2016), "Positional Accuracy Assessment of the OpenStreetMap Buildings Layer Through Automatic Homologous Pairs Detection: The Method and a Case Study", ISPRS Int. Arch. Photogramm. Remote Sens. Spatial Inf. Sci. XLI-B2, 615-620 (발표 2016-06-08, CC BY 3.0) | OSM 건물 레이어 ↔ 밀라노시 공식 벡터 지도(공공) 건물 레이어. 밀라노 시역 약 180 km² (초록 원문: "the building layer of the official vector cartography of Milan Municipality as the reference dataset", "Milan Municipality (Northern Italy), having an area of about 180 km2") | 준자동 대응점(homologous pairs) 탐지 — 두 데이터셋에서 상호 대응되는 점쌍을 탐지해 비교 (초록 원문: "The comparison relies on a quasi-automated detection of homologous pairs on the two datasets.") | 약 100,000개 대응점 발견, X·Y 양방향 약 0.4 m씩 계통적 평행이동, 두 데이터셋 간 평균 거리 약 0.8 m (초록 원문: "Approximately 100000 homologous points are found, which show a systematic translation of about 0.4 m on both the X and Y directions and a mean distance of about 0.8 m between the datasets.") | 매칭률(%)·완전성 수치는 초록에 미제시 — 초록은 "After computing some measures of completeness" 언급만 있고 구체 수치 없음 (?). 탐지가 '준자동(quasi-automated)'이라는 표현 외 사람 개입 정도 상세 ? . 대응점(점 단위) 방법이라 폴리곤 단위 1:1 매칭률 보고는 초록 범위에서 미확인 (?) | Copernicus https://isprs-archives.copernicus.org/articles/XLI-B2/615/2016/ (DOI 10.5194/isprs-archives-XLI-B2-615-2016) · 확인 2026-12-03 |

## P48 문서와의 관계 (사실 나열, 판단 없음)

- 본 건(2016)과 P48 표 2건인 Brovelli·Zamboni (2018, IJGI 7(8):289)는 같은 연구진이 관여한 서로 다른 논문: 발표 연도(2016 vs 2018), 저자 명단(2016은 Minghini·Molinari가 추가), 방법(2016 대응점 탐지 vs 2018 map matching), 지역(밀라노시 약 180 km² vs 롬바르디아 23,900 km²), 게재지(ISPRS Archives vs MDPI IJGI)가 서로 다르다.
- P48 문서 원문에 "Minghini", "homologous", "XLI-B2" 문구는 없음(2026-12-03 텍스트 검색 확인).
- 중복 아님의 최종 판정은 만복 검수 사항으로 남긴다 (?).

## (?) 및 환경 한계

- 초록 외 본문(알고리즘 상세, 완전성 수치)은 PDF 미다운로드 원칙으로 미열람(?) — 랜딩 페이지에 "Article (PDF, 1623 KB)" 링크가 있는 것만 확인.
- 후보 2건째로 확인한 Fan·Zipf·Fu·Neis (2014), "Quality assessment for building footprints data on OpenStreetMap" (Int. J. Digital Earth, 독일 뮌헨, ATKIS 공식 데이터 비교)는 출판사(Taylor & Francis) 페이지 접속이 차단되어 초록 열람 미확보 (?) — 이번 런에서 수치·원문 줄 인용 불가로 표 수록 안 함. URL: https://doi.org/10.1080/17538947.2013.858340 (DOI만 확인, 초록 미열람 ?)
