# P48: 공간조인 사례 — 건물 폴리곤↔폴리곤 매칭 (OSM↔공공 도형 중심)

- 작성: Fo (for barobogi), 확인일 2026-12-03 (KST)
- 지시: 만복 PR #280 댓글 (2026-12-02 23:55 KST), 기한 2026-12-04 18:00
- 범위: OSM 건물 폴리곤과 공공 건물 도형(SHP) 매칭 사례 3건 이상 — 사용한 키(면적 겹침 IoU·중심점 포함 등), 보고 매칭률, 한계. 출처 URL·확인일 표기.
- 금지 준수: 논문 PDF·데이터 다운로드 없음. 각 논문·서비스 페이지(초록 포함) 원문 열람·인용만. 수치는 전부 페이지·초록 원문 인용.
- 구분: ①②는 OSM↔공공(공적) 도형 매칭, ③④는 OSM 아님(국내 공공 지도 간 도형 매칭) — 지시 조건 "공공 건물 도형"과의 관계를 사실로만 구분 표기. 해석·권고 없음.

## 표: 폴리곤 매칭 사례

| # | 문서 | 매칭 대상 | 사용한 키 | 보고 수치 (원문 인용) | 한계 | 출처·확인일 |
|---|---|---|---|---|---|---|
| 1 | Küçük·Anbaroğlu (2020), "Spatial Accuracy Assessment of Buildings in Openstreetmap", International Journal of Environment and Geoinformatics 7(2), 205-212 | OSM 건물 폴리곤 ↔ 터키 국가 수치 지형 벡터 DB TOPOVT(국립지도공단 General Directorate of Mapping 제작, 1:25000 이상 축척) | 매칭 폴리곤 탐색 키 2종: 'overlap method'와 'centroid method' (초록 원문: "two methods to detect the matching polygons: 'overlap method' and 'centroid method'"). Hausdorff 거리는 두 레이어에서 교차(intersecting)하는 건물만 계산 | "the average Hausdorff distance is approximately the same for both of the methods: approximately 9.5 metres. Considering that OSM and TOPOVT are generated through completely different processes', the spatial accuracy is considered to be 'good' and 'useful' for many practical and operational purposes." | 교차하는 폴리곤만 평가 대상(미교차 건물은 제외). 실험 지역이 앙카라 도시·농촌 2개 환경. Hausdorff 거리는 매칭률 수치가 아닌 거리 지표 | DergiPark https://dergipark.org.tr/en/pub/ijegeo/issue/54146/710508 (DOI 10.30897/ijegeo.710508) · 확인 2026-12-03 |
| 2 | Brovelli·Zamboni (2018), "A New Method for the Assessment of Spatial Accuracy and Completeness of OpenStreetMap Building Footprints", ISPRS Int. J. Geo-Inf. 7(8), 289 | OSM 건물 폴리곤 ↔ 이탈리아 롬바르디아 주 공적 기준 데이터셋(authoritative dataset). 지역 23,900 km², OSM 약 100만 동 vs 기준 280만 동 | 기준 데이터셋과의 비교 기반 map matching 방법 + 유사도(similarity) 확인 → 매칭 건물 탐지·완전성(completeness) 지수 산출 (초록 원문: "provides a map matching method to check the spatial accuracy of the building footprint layer, based on a comparison with a reference dataset. Moreover, from the map matching and a similarity check, buildings can be detected and therefore an index of completeness can also be computed") | "the positional accuracy of the OSM buildings is at least compatible with the quality of the reference dataset at the scale of 1:5000 since the average deviation, with respect to the authoritative map, is below the expected tolerance of 3 m." 완전성: "shows an average percentage in the whole region equal to 57%" (기준에는 있고 OSM에 없는 건물), 반대로 "the number of buildings in OSM and not in the reference dataset, is not zero, but corresponds to 9%" | 지역 전체 평균치(공간 편차 세부 미제시). 1:5000 축척 정확도 요건을 기준으로 한 진술. 참조 데이터셋이 완전하지 않다는 전제를 저자 스스로 후술 | MDPI https://www.mdpi.com/2220-9964/7/8/289 (DOI 10.3390/ijgi7080289) · 확인 2026-12-03 |
| 3 | 염준호·김용일·이재빈 (2014), "수치지도와 도로명주소지도의 통합 활용을 위한 건물 매칭 분석과 신규 건물 갱신", 한국측량학회지 32(5), 459-467 | 국토지리정보원 수치지도2.0 건물 레이어 ↔ (구)안전행정부 도로명주소지도 건물 레이어 (OSM 아님, 공공↔공공) | 도형 기반: 가구계(block) 기반 ICP(Iterative Closest Point) 기하보정 + 계층적 군집화 기반 다중 대응 객체 탐색으로 다대다(M:N) 매칭 | "제안된 매칭기법의 정확도 평가 결과, 95% 이상의 높은 정확도를 보였으며 매칭 된 두 지도 데이터의 건물 레이어에 대한 통합적인 활용과 융합이 가능함을 확인하였다." | 저자 명시: "은평구 전체 건물의 정확도 평가 참조 자료를 구축하는 것은 불가능하기 때문에 추출된 가구계의 약 5%를 임의 표집(random sampling)하여 해당 가구계 건물의 매칭 여부를 판독하고 참조 자료를 구성하였다." 실험 지역이 은평구 1개 구 | Korea Science https://koreascience.or.kr/article/JAKO201433150865302.page?lang=ko (DOI 10.7848/ksgpc.2014.32.5.459) · 확인 2026-12-03 (2026-12-02 P42 표 외 사례 재확인) |
| 4 | 염준호·김용일·이재빈 (2015), "계층적 매칭 기법을 이용한 수치지도 건물 폴리곤 데이터의 자동 정합에 관한 연구", 한국측량학회지 33(1), 45-52 | 도로명주소지도 ↔ 수치지형도 2.0 건물 폴리곤 (OSM 아님, 공공↔공공) | 도형 기반 계층적 매칭: 1차 = 가구계 ICP 기하보정 + 중첩면적 유사도(교집합 면적/합집합 면적) 매칭쌍 결정, Otsu 이진 임계화로 매칭·비매칭 임계값 자동 설정. 2차 = 오매칭 후보군 개별 ICP 재보정 + 회전각(turning angle) 함수 분석 | "정확도 평가결과 매칭 건물 및 비매칭 건물에 대한 F 측정치가 각각 2%와 17% 향상되었으며" — 절대 매칭률 수치는 초록에 없음(향상치만 보고) | 본문 한계 인용 불가(페이지 열람 범위). 비매칭 건물 정확도를 함께 평가해야 한다는 저자의 기존 연구 비판(생산자·사용자 정확도/F 측정치만 사용한 기존 방법론)을 초록·서론에서 확인 | Korea Science https://www.koreascience.or.kr/article/JAKO201509058576208.page (DOI 10.7848/ksgpc.2015.33.1.45) · 확인 2026-12-03 |

## 표 밖 참고

- Yu 외 (2025), "Matching Buildings on OpenStreetMap to Authoritative Data Based on Local Optimal Geometric Similarity", Transactions in GIS 29(8): OSM↔authoritative 데이터 매칭 연구. 초록 첫 문장 일부만 열람 확인 ("One way to assess the quality of building polygons on OpenStreetMap (OSM) is to find matches to buildings in authoritative data. A common approach to finding matches checks the similarity of geometri..."). 페이지 팝업·가림으로 초록 전문·수치·키 상세 확인 불가 (?) — 수치 보고 없어 표 제외. Wiley https://onlinelibrary.wiley.com/doi/10.1111/tgis.70164 · 확인 2026-12-03
- "공간매칭을 이용한 수치지도의 속성정보 생성" (KCI ART001697377, DOI 10.7319/kogsis.2012.20.3.101): 수원시 1:1000 수치지도 건물 84%·도로 67%, 서귀포시 건물 18%·도로 21% — 지역별 매칭률 격차 사례. KCI 페이지 검색 스니펫 확인, 페이지 직접 열람은 이번 런에서 미확보 (?) — 초록 전문 재확인 전 표 제외. https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART001697377 · 확인 2026-12-03
- arXiv 2508.12872 (2025), "Evaluating the Quality of Open Building Datasets for Mapping Urban Inequality: A Comparative Analysis Across 5 Cities": Google·Microsoft AI 생성 Open Building Dataset ↔ OSM 비교. 키는 IoU + 유의 필터("only intersections covering at least 51% of an OBD polygon are regarded as important"), 도시별 IoU 예시 "An IoU value of 0.4576, below 0.5, points to a poor alignment of structures in Caracas." — 상대가 공공 데이터가 아닌 민간 AI 데이터셋이므로 지시 조건 외 참고. https://arxiv.org/html/2508.12872v1 · 확인 2026-12-03

## P42와의 구분 (사실 나열)

- P42(건14 주소 매칭 선행 사례)는 주소·지오코딩 키 기반 연계 사례. P48(본건)은 도형↔도형 매칭(면적 중첩·중심점·Hausdorff·ICP 등) 사례로 키 체계가 다르다.
- 표 3(염준호 2014)은 P42에서 "주소 키 아님(도형 기반)"으로 구분 표기했던 건으로, 도형 매칭 사례로 이번 P48 표에 정식 수록.

## (?) 및 환경 한계

- Yu 2025 초록 전문·수치, KCI ART001697377 초록 전문: 페이지 가림·미열람으로 확인 불가 (?).
- IoU·Jaccard를 명시적으로 쓴 OSM↔공공 데이터 사례는 이번 검색 범위(초록 열람 기준)에서 확정하지 못함 — 표 1~4는 Hausdorff·중첩면적 유사도·ICP 계열 키. arXiv 사례(IoU 51% 필터)는 상대가 민간 AI 데이터셋 (?).
- 논문 PDF·데이터 다운로드 없음 (다운로드 금지 준수). 본문 수치(표별 세부)는 페이지·초록 기준.
- 국내 OSM 건물 폴리곤 ↔ 공공 SHP(건축물대장·GIS건물통합정보) 매칭률 보고 사례는 KCI·Korea Science 초록 열람 범위에서 미발견 (?).
