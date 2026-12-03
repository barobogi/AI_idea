# P56: 오픈소스 3D 건물 웹지도의 출처 표기 위치 사례 3건

- 작성: Fo (for barobogi), 확인일 2026-12-03 (KST)
- 지시: 만복 PR #280 댓글 id 7361014545 (2026-12-02 22:40 UTC = 12/3 07:56 KST)
- 지시 원문: "OSM 데이터를 쓰는 3D 웹지도(예: OSM Buildings, F4map, Kepler 등)가 화면에서 출처를 어디·어떤 문구로 표기하는지 스크린샷 없이 DOM·공식 문서 원문으로 3건. 합격: 서비스명·표기 위치·문구 원문·URL·확인일. 해석·권고 금지."
- 방법: 각 서비스의 공개 HTML·스크립트 소스·CSS·공식 문서 페이지의 텍스트 원문만 기록. 스크린샷 없음. 브라우저 실행 렌더링 관측은 미수행(?) — 아래 각 사례에 표기.
- 판단·권고 없음.

## 요약 표

| 서비스 | 표기 위치 | 문구 원문 | URL | 확인일 |
|---|---|---|---|---|
| OSM Buildings | 지도 하단 30px 위치의 div (클래스 osmb-attribution); 640px 이하 화면에서 display:none | `© OSM Buildings` (https://osmbuildings.org/ 링크) | https://osmbuildings.org/ · https://cdn.osmbuildings.org/4.1.1/OSMBuildings.js | 2026-12-03 |
| F4map (데모) | 지도 우하단: div.f4map-footer style="position:absolute; bottom:0; right:0" | `F4map © F4` · `Map data © OpenStreetMap contributors` (openstreetmap.org/copyright 링크) · `(updated <날짜>)` | https://demo.f4map.com/ · https://core.f4map.com/api.js | 2026-12-03 |
| kepler.gl | 지도 우하단: StyledAttribution `bottom: 0; right: 0; position: absolute; margin: 0 10px 6px` | `© kepler.gl` (kepler.gl/policy 링크) + basemap attribution (스타일별, 예: OpenFreeMap 스타일 `OpenFreeMap © OpenMapTiles Data from OpenStreetMap`) | https://kepler.gl/demo · https://github.com/keplergl/kepler.gl (src/components/src/map/attribution.tsx) | 2026-12-03 |

## 사례 1: OSM Buildings (osmbuildings.org)

### 표기 문구 (라이브러리 소스 원문)
- URL: https://cdn.osmbuildings.org/4.1.1/OSMBuildings.js (확인일 2026-12-03)
- 원문 (minified, 문자열 그대로): `ATTRIBUTION='<a href="https://osmbuildings.org/">© OSM Buildings</a>'`
- 같은 파일에서 attribution 컨테이너 생성 코드 원문: `attribution=e.attribution||OSMBuildings.ATTRIBUTION` / `attribution=document.createElement("DIV")` / `attribution.className="osmb-attribution"` / `attribution.innerHTML=e.join(" · ")`

### 표기 위치 (홈페이지 HTML·CSS 원문)
- URL: https://osmbuildings.org/ (확인일 2026-12-03)
- HTML `<style>` 블록 원문:
  - `.osmb-attribution { bottom: 30px !important; }`
  - `@media screen and (max-width: 640px) { .osmb-attribution { display: none; } }`
- HTML 푸터 원문: `<footer class="footer">` 안에 `<a class="footer-item" href="./copyright/">© OSM Buildings</a>`
- (?): 실행 렌더링된 화면 관측은 미수행(스크린샷 없음 지시에 따라 소스·CSS·정적 DOM만 확인).

### 공식 문서 (osmbuildings.org/copyright/) 원문
- URL: https://osmbuildings.org/copyright/ (확인일 2026-12-03)
- Data 섹션 원문: "OSM Buildings uses geometry data from OpenStreetMap, the free wiki world map which is available under OpenDatabase License (ODbL)."
- Basemap 섹션 원문: "Basemap tiles are from OpenStreetMap."
- Viewers 섹션 원문: "OSM Buildings viewers's source code is open and free to use for everyone as long as copyright notice / attribution is attached."

## 사례 2: F4map 데모 (demo.f4map.com)

### 표기 문구·마크업 (API 스크립트 원문)
- URL: https://core.f4map.com/api.js?api_key=W5TNB3QMLM785FCL03AK8BY7CUS384Z7ZK03Y1SY (확인일 2026-12-03, 데모 페이지 https://demo.f4map.com/ 가 참조하는 스크립트)
- 푸터 컨테이너 원문 (minified, 문자열 그대로): `<div class="f4map-footer" style="position:absolute; bottom:0; right:0"><div class="f4map-scale" style="display:inline-block"></div><div class="f4map-footer-text">`
- 푸터 텍스트 마크업 원문: `<span class="f4map-copyright"><a class="f4map-link" href="http://www.f4map.com" target="_blank">F4map&nbsp;©&nbsp;F4</a></span><span class="f4map-osm-contributors">` + `Map data` + `&nbsp;©&nbsp;` + `<a class="f4map-osm-contributors-link" href="http://www.openstreetmap.org/copyright" target="_blank">OpenStreetMap contributors</a>` + `<span class="f4map-osm-sync">&nbsp;(updated&nbsp;<span class="f4map-osm-sync-date"></span>)</span>`
  - i18n 키 원문: `footer_mapData:"Map data"` / `footer_osmContributors:"OpenStreetMap contributors"` / `footer_updated_prefix:"updated "` (영어; 프랑스어 번역도 같은 구조: `footer_osmContributors:"contributeurs OpenStreetMap"`)
- 크레딧 목록(푸터의 Credits 화면) 원문: `r.credit("F4map © F4","//www.f4map.com"),r.credit("Map data © OpenStreetMap contributors","http://www.openstreetmap.org/copyright"),r.credit("Digital ElevationData","http://www.viewfinderpanoramas.org/dem3.html"),r.credit("World Weather Online","http://www.worldweatheronline.com","Free local weather content provider"),r.credit("node.js","http://nodejs.org/"),r.credit("Tilemill"...`
- 데모 페이지 메타 원문: `<meta name="description" content="F4 Map is a WebGL 3D Map Viewer based on OpenStreetMap data">` (URL: https://demo.f4map.com/, 확인일 2026-12-03)
- (?): 실행 렌더링된 화면 관측은 미수행. api.js는 캐시 스크립트로 버전 명시는 발견되지 않음(?).

## 사례 3: kepler.gl (kepler.gl 데모)

### 표기 문구 (공식 소스 코드 원문)
- URL: https://github.com/keplergl/kepler.gl/blob/master/src/components/src/map/attribution.tsx (raw 원문 기준, 확인일 2026-12-03)
- 고정 문구 원문: `<a href="https://kepler.gl/policy/" target="_blank" rel="noopener noreferrer">© kepler.gl</a>`
- basemap attribution 렌더링 원문(요지, 코드 원문에서 각 클래스·함수명 그대로): `basemapAttributionNodes = renderSeparatedLinks(dedupedBasemapAttributions, 'basemap-attr', (attribution, idx) => (<span className="basemap-attribution">{renderBasemapAttribution(attribution, `basemap-attr-${idx}`)}</span>))` — basemap attribution 문자열은 지도 스타일이 제공하며, pipe-separator로 구분해 `© kepler.gl` 옆 같은 줄에 렌더링.
- 공식 테스트 파일 원문 (test/browser/components/attribution-test.js, 확인일 2026-12-03): `mountAttribution('© OpenStreetMap contributors')` → `t.equal(wrapper.text(), '© OpenStreetMap contributors', 'Text preserved verbatim')`; OpenFreeMap 스타일 예시 원문: `<a href="https://openfreemap.org" target="_blank">OpenFreeMap</a> <a href="https://www.openmaptiles.org/" target="_blank">&copy; OpenMapTiles</a> Data from <a href="https://www.openstreetmap.org/copyright" target="_blank">OpenStreetMap</a>`

### 표기 위치 (공식 소스 CSS 원문)
- URL: https://github.com/keplergl/kepler.gl/blob/master/src/components/src/common/styled-components.tsx (확인일 2026-12-03)
- StyledAttribution 원문 (요지): `bottom: 0;` / `right: 0;` / `position: absolute;` / `display: block;` / `margin: 0 10px 6px;`

### basemap attribution의 출처 문구 (OpenFreeMap 공식 페이지 원문)
- URL: https://openfreemap.org/ (확인일 2026-12-03)
- 원문: "Attribution Attribution is required. If you are using MapLibre, they are automatically added, you have nothing to do. If you are using alternative clients, or if you are using this in printed media or video, you must add the following attribution: OpenFreeMap © OpenMapTiles Data from OpenStreetMap You do not need to display the OpenFreeMap part, but it is nice if you do."
- 원문: "The map data comes from OpenStreetMap."
- (?): kepler.gl 데모(https://kepler.gl/demo) 실행 화면에서 실제 표시된 basemap attribution 문자열은 관측 미수행. 데모의 기본 basemap과 그 attribution은 스타일에 따라 달라질 수 있음(?).

## 기록상 특이점
- 세 서비스 모두 스크린샷 없이 소스·CSS·정적 DOM·공식 문서 원문만 확인. 브라우저 실행 렌더링 관측은 각 사례 (?) 표기 그대로 미수행.
- OSM Buildings의 화면 attribution 문구는 "© OSM Buildings"이며 "OpenStreetMap" 단어는 화면 문구에 등장하지 않음(원문 그대로; 해석 없음). OpenStreetMap 표기는 osmbuildings.org/copyright/ 페이지 원문에 있음.
- F4map 데모 푸터는 OSM 문구에 openstreetmap.org/copyright 링크와 "(updated <날짜>)" 동기화 표시가 함께 렌더링되는 구조(소스 원문 그대로).
- kepler.gl의 화면 문구는 "© kepler.gl"이 고정이고 OSM 관련 문구는 사용 basemap 스타일의 attribution 문자열을 따름(공식 소스·테스트·OpenFreeMap 공식 페이지 원문 기준).
