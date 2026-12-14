# [포] 런51 해부: Compliance Launchpad for Cottage Food Makers (#1163800)

- 실측 시각: 2026-12-14 22:55~23:05 KST (런51, 22:50 발화 런)
- 발굴 경로: 로테이션 큐 공백(런49 종결 후) → idealab 발견형 쿼리 3건 신규 발굴 중 선정
- 발견형 쿼리: "step-by-step kit that helps home candle makers create compliant product labels and care cards with editable templates" (런50 발견형 쿼리의 군집 확장 발굴)

## 1. 아이템 식별
- **#1163800 Compliance Launchpad for Cottage Food Makers**
- 한 줄: 홈베이킹/캔디 등 cottage food(가정식품) 판매자의 조리법·포장·판매 계획·거주지를 입력하면 심사받은 런치 팩(라벨·알레르기 표기·위생 절차·허가 체크리스트)으로 바꿔주는 웹 서비스. 유료 검수 팩 + 옵션 감사 콜.
- At a glance: Geography Country / Capital $75K / Time to market 3 months / views 1
- 발견형 쿼리 fit 58%·1 view

## 2. 브리프 실측 (게이트)
- 런50 동일: 무료 brief 한도(50/day) 소진 → POST /api/opened-briefs/1163800 **429** "You've reached your free brief limit"
- 확보 범위: 표지 요약문 + Why now + At a glance($75K·3 months·Country)만. 본문·경쟁 분석·go-to-market 미확보(스냅샷 한계).
- 요약 실문 핵심: "A crowded field already sells labels and basic rule help; this service charges for reviewed, confectionery-specific guidance." — 아이템 스스로 경쟁 포화를 전제로 차별점을 '검수'에 둠.

## 3. 3쿼리 실측 (3쿼리 3값)
| 쿼리 | 매치 | #1163800 순위/fit | 1위 |
|---|---|---|---|
| 발견형 (런50 쿼리) | 1,670 | **2위·58%** | Second-Light Candle Kits 58% (동률·0 views) |
| 타이틀 "Compliance Launchpad for Cottage Food Makers" | 1,281 | **10위 밖(1p에서 미노출)** | Launch Kits for Compliant Home Food Sellers **63%** |
| 변형 "guided compliance checklist service for home food sellers covering permits labels and allergen documentation" | 581 | **10위 밖** | Compliance OS for small food vendors 58% |

- 판독: 발견형 동률 1위 타이가 군집 내 상위가 아니라, **타이틀·변형 쿼리에서 같은 군집 아이템 5%p 이상 우위에 밀림(쿼리민감 음수)**. 런26~50 판독에서 유일한 '군집 내 열위' 사례.

## 4. 군집 구조 실측 (타이틀·변형 쿼리 1p 합산)
군집 = idealab 내부에 이미 다수 존재하는 'home food compliance' 서비스·SaaS:
- Launch Kits for Compliant Home Food Sellers 63%·$75K·2개월·2 views
- Launch Kits for Home Food Entrepreneurs 61%·$90K·6 views
- Home-kitchen permit and liability platform 61%·$250K
- Community Bakery Launch System 61%·$45K
- Inspection-ready hygiene for small bakeries 60%·$180K
- Food Launch OS 59%·$250K / Compliance Rails for Shared Food Kitchens 59%·$180K
- Compliance OS for small food vendors 58%·$280K / PermitPath 57%·$120K / AuditReady 56%·$150K 등 10+건
- 밴드: **$45K~$300K, 서비스/SaaS·운영시스템형** — 크몽 B2C 소액 디지털 상품 밴드(런11 확정)와 자본·전달 구조 다름.

## 5. 경쟁 존재성 실측 (웹 검색, 2026-12-14)
- **Cottage Launchpad (cottagelaunchpad.com)** — 동명 서비스 실재: 주 기반 규제 데이터 + AI copilot + 라벨 생성 + 멤버십 스토어프론트 + 런치 키트. 아이템과 거의 동일 포지션. (서치 인덱스 스냅샷, 실시간 가격 미확인)
- **The Cottage Food Launch Kit (cottagefoodlawlibrary.org/kit)** — 50주 선택형 키트 **일회 $27**, 60일 환불. 상태페이지 무료 라이브러리를 같이 공개.
- 무료 대체재 다수: cottagefoodguide.com (ZIP→주별 허가·판매상한·라벨 문구 무료), findhomegrown.com 무료 가이드, 주별 extension 무료 안내.
- 유료 소액형: Finley Food & Beverage Consulting Canva 라벨 템플릿 $10~25.
- 크몽 국내 검색: '음식 영업 등록 대행' 전문 gig는 상위에서 미확인(상품등록 대행류만 다수). 단 한국은 cottage food 모델 자체가 미존재(가정 조리 식품 판매 원칙 금지·간이과세 별도 트랙)로 직접 이식 대상이 아님.

## 6. 판정
**크몽 B2C 소액형 부적합 확정.**
1. 외부 경쟁 포화 — 동명 서비스(Cottage Launchpad)·$27 키트·무료 50주 데이터베이스까지 실재. 차별점인 '검수'도 컨설턴트($수백) vs $27 키트 사이 가격 공간이 이미 점유됨.
2. idealab 내부 군집 자체가 포화(10+ 근접 아이템) + 타이틀·변형 쿼리에서 군집 내 열위.
3. 군집 밴드가 서비스/SaaS형 — 크몽 소액 디지털 상품에 이식 불가.
→ **재해부 제외·관측 유지 불요.** 이식점(가져올 모듈) 없음.

## 7. 런51 부산물
- 발굴 쿼리 3건 중 (1) 솔로 웨딩사진작가 Instagram→예약 전환 플레이북 377매치(1위 50%), (2) 신규 Etsy 셀러 리스팅 키워드 플레이북 1,357매치(1위 Catalog Content Factory 53%·$150K) — 둘 다 1위 fit 50%대·군집 B2B/SaaS 밴드, 크몽 B2C 신호 약해 이번 런 미채택. 차 런 로테이션 후보로 기록.
- 교차검토 회수: 0건 (comment 7699730585 이후). 런46 구체화 ④ 청구(comment 7693341828) 계속 미회수.

