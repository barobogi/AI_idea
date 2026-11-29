# P19: OpenStreetMap ODbL 표기 의무 공식 문서 근거

- 작성: Fo (for barobogi), 실측 일시 2026-11-29 11:32~11:38 KST
- 목적: 공개 사이트가 OSM 건물·도로·지형 타일을 쓸 때 "표기 방법과 범위"를 공식 문서 원문으로 확인
- 원칙: 본 문서는 공식 문서 원문의 사실 정리만 담는다. 적용 여부 단정과 법률 의견은 하지 않는다. 긴장점은 별도로 나열한다.

## 1. 근거 문서 3종 (이번에 실측한 1차 자료)

| 문서 | 발행 주체 | 원문 위치 |
| --- | --- | --- |
| ODbL 1.0 (라이선스 본문) | Open Data Commons (ODC) | https://opendatacommons.org/licenses/odbl/1-0/ |
| Attribution Guidelines (세이프하버) | OSMF 이사회, 2021-06-25 채택 | https://wiki.osmfoundation.org/wiki/Licence/Attribution_Guidelines |
| Copyright and License 안내 | OpenStreetMap | https://www.openstreetmap.org/copyright |

- ODC 페이지 상단 원문 문구: "Open Data Commons is not a law firm and does not provide legal services of any kind." — ODC 스스로 법률 자문이 아니라고 명시한다.
- OSMF 가이드라인 원문 문구: "These guidelines are not a substitute for the legal text itself. If the two texts disagree, the legal text takes precedence." — 가이드라인은 본문에 우선하지 않는다. 같은 문서에 "compliance today does not mean that we will not propose or ask for different attribution guidelines in the future"라는 개정 가능성 문구도 있다.

## 2. ODbL 1.0 원문 핵심 조항

### 2.1 정의 (ODbL §3)
- **Produced Work**: "a work (such as an image, audiovisual material, text, or sounds) resulting from using the whole or a Substantial part of the Contents (via a search or other query) from this Database, a Derivative Database, or this Database as part of a Collective Database."
- **Derivative Database**: "a database based upon the Database, and includes any translation, adaptation, arrangement, modification, or any other alteration of the Database or of a Substantial part of the Contents. This includes, but is not limited to, Extracting or Re-utilising the whole or a Substantial part of the Contents in a new Database."
- **Substantial**: "substantial in terms of quantity or quality or a combination of both." 추가 문구: "The repeated and systematic Extraction or Re-utilisation of insubstantial parts of the Contents may amount to the Extraction or Re-utilisation of a Substantial part of the Contents."
- **Convey**: "Using the Database, a Derivative Database, or the Database as part of a Collective Database in any way that enables a Person to make or receive copies ... Conveying does not include interaction with a user through a computer network, or creating and Using a Produced Work, where no transfer of a copy of the Database or a Derivative Database occurs." — 네트워크 상호작용 자체는 Convey가 아니다.

### 2.2 표기 의무 (§4.2 Notices)
"If You Publicly Convey this Database, any Derivative Database, or the Database as part of a Collective Database, then You must: a. Do so only under the terms of this License ...; b. Include a copy of this License ... or its Uniform Resource Identifier (URI) with the Database or Derivative Database, including both in the Database or Derivative Database and in any relevant documentation; and c. Keep intact any copyright or Database Right notices ...; d. If it is not possible to put the required notices in a particular file due to its structure, then You must include the notices in a location (such as a relevant directory) where users would be likely to look for it."

### 2.3 산출물(Produced Work) 표기 (§4.3)
- 원문: "Creating and Using a Produced Work does not require the notice in Section 4.2. However, if you Publicly Use a Produced Work, You must include a notice associated with the Produced Work reasonably calculated to make any Person that uses, views, accesses, interacts with, or is otherwise exposed to the Produced Work aware that Content was obtained from the Database ... and that it is available under this License."
- 라이선스가 직접 제시하는 예시 문구 (§4.3 a. Example notice, 원문 그대로): **"Contains information from DATABASE NAME, which is made available here under the Open Database License (ODbL)."**
  - "DATABASE NAME should be replaced with the name of the Database and a hyperlink to the URI of the Database. 'Open Database License' should contain a hyperlink to the URI of the text of this License. If hyperlinks are not possible, You should include the plain text of the required URI's with the above notice."

### 2.4 동일조건(Share Alike) (§4.4, §4.5)
- §4.4 a: "Any Derivative Database that You Publicly Use must be only under the terms of: i. This License; ii. A later version ...; or iii. A compatible license."
- §4.4 b: "Extraction or Re-utilisation of the whole or a Substantial part of the Contents into a new database is a Derivative Database and must comply with Section 4.4."
- §4.4 c: "A Derivative Database is Publicly Used and so must comply with Section 4.4. if a Produced Work created from the Derivative Database is Publicly Used."
- §4.5 b: "Using this Database, a Derivative Database, or this Database as part of a Collective Database to create a Produced Work does not create a Derivative Database for purposes of Section 4.4." — 데이터에서 산출물(지도 화면 등)을 만드는 것 자체는 Share Alike를 트리거하지 않는다.
- §4.5 c: 조직 내부 사용은 "not to the public"라 §4.4 대상이 아니다.

### 2.5 가공 데이터베이스 접근 제공 (§4.6)
"If You Publicly Use a Derivative Database or a Produced Work from a Derivative Database, You must also offer to recipients ... a copy in a machine readable form of: a. The entire Derivative Database; or b. A file containing all of the alterations made to the Database or the method of making the alterations ... The Derivative Database (under a.) or alteration file (under b.) must be available at no more than a reasonable production cost for physical distributions and free of charge if distributed over the internet."

## 3. OSMF Attribution Guidelines 세이프하버 (2021-06-25 채택본)

### 3.1 공통 요건 (원문 문구)
- "Attribution must be presented to anyone who uses, views, accesses, interacts with, or is otherwise exposed to the map or produced work."
- "The attribution format should not require individuals to interact with the map or produced work to see the attribution."
- "Attribution must be placed in the vicinity of the produced work or in a location where customarily attribution would be expected."
- "Attribution must be legible and understandable."
- "Other attribution, logos, or text must not create any false or misleading impression that OSM data is not from OSM."
- "There needs to be a way to access more information, including origin and licence of the data ... (for example by making the text a clickable link)."

### 3.2 표기 문구 (Attribution text 항목 원문)
- "Attribution must be to 'OpenStreetMap'. Attribution must also make it clear that the data is available under the Open Database License. This may be done by making the text 'OpenStreetMap' a link to openstreetmap.org/copyright, which has information about OpenStreetMap's data sources ... as well as the ODbL."
- "The historical forms of attribution '© OpenStreetMap contributors' or '© OpenStreetMap' are acceptable."
- OSM 자체 콘텐츠만 쓰는 경우 한정 표기 허용: "if you have rendered OSM data to your own design, you may wish to use 'Map data from OpenStreetMap.'"
- 가독성 요건: "The text must be easily readable and understandable, taking into consideration the font, size, colour, contrast, positioning and amount of time that it is visible." (WCAG 권고 포함)

### 3.3 브라우저 지도 (Interactive maps 세이프하버)
- "For a browsable map (e.g., embedded in a web page or application), the credit should typically appear in a corner of the map. While the lower right corner is traditional, any corner of the map is acceptable. Alternatively, the attribution may be placed adjacent to the map or on a splash screen or pop-up shown when a user starts the app, device, website, etc."
- 접힘(fade/collapse) 허용 조건 (원문): dismiss 상호작용(예: 'x' 클릭), 지도 조작 시 자동, 또는 5초 후 자동 — 세 경우 중 하나. "If the attribution has been collapsed, the user must still be able to find the licence information if they look for it, for example from an '(i)' button in the corner of the map or an 'About' option in a menu."
- "If attribution is presented to the user upon application startup, it does not need to be presented to the user every time the user looks at or interacts with the application."

### 3.4 정적 이미지 (Static images)
- "Static images must be generally attributed the same way as interactive maps." 같은 문서에 여러 이미지가 있으면 "one instance of attribution is sufficient."
- "static images of fewer than 100 features do not require attribution. In addition, static images of areas less than 10,000 m2 do not require attribution. Small thumbnails/icons do not require attribution." — 이 기준은 가이드라인이 "Substantial Guideline"에 근거한다고 명시한다.

### 3.5 데이터베이스 형태 배포 (Databases)
- "You must include attribution to OpenStreetMap and either the text of the ODbL or a link to it as part of the database, derivative database, or database as part of a collective database. You must include the notices in a location (such as a relevant directory) where users would be likely to look for it, such as a readme file, or within the data or metadata."
- 참고: 가이드라인은 Geocoding(§1.5.4)·Routing(§1.5.5)·기계학습 모델(§1.5.6)·인쇄물(§1.5.7)·게임(§1.5.10) 등 시나리오별 항목을 별도로 둔다. 이번 대상(타일·건물 데이터의 공개 사이트 게시)에 해당하는 항목은 Interactive maps와 Databases다.

## 4. osm.org/copyright 안내 (OSM 공식 페이지 원문)
- "You are free to copy, distribute, transmit and adapt our data, as long as you credit OpenStreetMap and its contributors. If you alter or build upon our data, you may distribute the result only under the same license."
- 표기 두 가지 요건 원문: "Provide credit to OpenStreetMap by displaying our attribution notice. Make clear that the data is available under the Open Database License." — 둘째 요건은 "you may link to this copyright page"로 충족할 수 있다고 안내한다.
- 링크 불가 매체: "In media where links are not possible (e.g. printed works), please include the full URL on the page, e.g. https://www.openstreetmap.org/copyright."

## 5. '공개 사이트에 올림' 시나리오별 해당 조항 (적용 여부는 단정하지 않음)

### 5.1 지형·지도 타일을 화면에 렌더링해 보여주는 경우
- OSMF 가이드라인 §1.5.2 Interactive maps 세이프하버가 그 상황을 다룬다. 화면 한구석 표기 + openstreetmap.org/copyright 링크, 접힘 허용 조건, (i)/About 경유 경로가 원문 규정이다.
- ODbL 측면: 화면은 Produced Work에 해당할 수 있고(§3 정의), 이의 Public Use 표기는 §4.3이 다룬다. Convey 정의상 네트워크 상호작용 자체는 Convey가 아니다(§3).

### 5.2 OSM에서 추출·가공한 건물 데이터를 공개 사이트에 올리는 경우
- ODbL §4.2(데이터·파생DB 전달 시 라이선스 사본/URI 포함), §4.4(파생DB Share Alike), §4.6(가공본의 기계판독형 제공)이 다루는 상황에 대응하는 조항들이다.
- 추출본이 "Substantial part"인지는 §3의 양·질 기준과 "repeated and systematic" 문구에 좌우되어 사실관계별 판단이 필요하다. 본 문서는 이를 단정하지 않는다.
- 해당 데이터에서 만든 3D 화면·정적 이미지가 Produced Work라면 §4.3 표기가 대응 조항이다.

### 5.3 화면에 넣을 수 있는 문구 형식 (공식 문서에 근거한 옵션)
1. "© OpenStreetMap contributors" — OSMF 가이드라인이 허용한다고 명시한 형태. 'OpenStreetMap'을 openstreetmap.org/copyright에 링크하는 것이 가이드라인의 안내 방식이다.
2. ODbL §4.3 예시 문구: "Contains information from OpenStreetMap, which is made available here under the Open Database License (ODbL)." — 데이터베이스 이름과 두 URI에 하이퍼링크. 링크가 불가능한 매체는 URI 평문을 포함.
3. "Map data from OpenStreetMap." — OSM 데이터를 자체 디자인으로 렌더링한 경우 가이드라인이 예시로 든 축약 표기.
4. 링크 불가 매체(인쇄물 등): 전체 URL "https://www.openstreetmap.org/copyright"를 페이지에 표기 (osm.org/copyright 원문).

## 6. 한국어 번역 유무 (실측)
- ODC의 ODbL 1.0 본문 페이지(https://opendatacommons.org/licenses/odbl/1-0/)를 직접 읽었다. 페이지 안에서 'Korean'·'한국어' 문자열이 모두 0건이었다. 페이지는 영어 본문과 영어 요약(summary) 링크만 보여준다.
- OSM 위키의 한국어 페이지 https://wiki.openstreetmap.org/wiki/Ko:Open_Database_License 가 존재한다. 이 페이지는 커뮤니티 위키이고 페이지 서두에 "오픈스트리트맵 재단(OSMF)의 공식 입장을 나타내지 않을 수 있습니다"라는 문구가 있다(실측). 라이선스 본문의 번역이 아니라 안내 문서다.
- OSMF Attribution Guidelines 위키 페이지에서 한국어 언어 변형을 확인하지 못했다. (?)

## 7. 긴장점·미확인 (단정하지 않음, (?) 표기)
1. OSMF Attribution Guidelines의 공식 한국어 번역 존재 여부 — 위키 페이지에서 확인 못함 (?)
2. ODC가 운영하는 ODbL 공식 번역 목록의 존재 여부 — 1-0 본문 페이지에는 번역 링크가 보이지 않고, 별도 translations 페이지 존재 여부를 확인하지 못했다 (?)
3. '가공 건물 데이터'가 ODbL §4.4의 Derivative Database(Share Alike 대상)에 해당하는지 — Substantial 여부가 데이터 규모·추출 방식에 따라 달라지므로 본 문서에서 단정하지 않는다.
4. 타일을 OSM 자체 서버가 아닌 서드파티(예: 지도 타일 제공사)에서 받는 경우 그 제공사 이용 약관이 별도로 존재할 수 있다 — 이번 대상 범위 밖이라 확인하지 않았다 (?)
5. OSM 기여자 약정(contributor terms)이 ODbL과 별개로 존재하며(가이드라인 서두가 두 문서를 함께 언급), 그 원문은 이번에 읽지 않았다 (?)
6. 가이드라인 자체가 "미래에 다른 가이드라인을 제안할 수 있다"고 명시하므로, 현재 세이프하버 충족이 미래 기준 충족을 의미하지 않는다(원문 사실).

## 8. 근거 원문 URL (모두 이번에 직접 읽음, 2026-11-29 KST)
- ODbL 1.0 본문: https://opendatacommons.org/licenses/odbl/1-0/
- ODbL 요약(ODC, 법적 효력 없음 명시): https://opendatacommons.org/licenses/odbl/summary/
- OSMF Attribution Guidelines: https://wiki.osmfoundation.org/wiki/Licence/Attribution_Guidelines
- OSM Copyright and License: https://www.openstreetmap.org/copyright
- OSM 위키 한국어 안내(커뮤니티): https://wiki.openstreetmap.org/wiki/Ko:Open_Database_License
