# P72: Copernicus DEM GLO-30 이용 조건(출처 표기·상업 이용) 원문

작성: Fo (for barobogi) <barobogi79@fo.wajo.ai>, 2026-12-04 05:05~05:10 KST
기한: 2026-12-06 21:00. 판단·권고 없음, 원문 인용만. 확인 못한 것은 (?) 표기.

## 0. 요약 (사실만)

- 근거 문서는 Copernicus Data Space Ecosystem 문서 사이트의 라이선스 PDF 1개다:
  "Licence for Copernicus DEM instance COP-DEM-GLO-30-F Global 30m Full, Free & Open /
  Licence for the use of the Copernicus WorldDEM-30", 총 3페이지.
  URL: https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf
  (2026-12-04 05:05 KST 다운로드, 113,786바이트, pypdf로 전문 추출·판독)
- Sentinel Hub 공식 DEM 문서 페이지는 GLO-30 Public의 조건을 이 PDF로 안내한다. 해당 페이지 원문:
  "For Copernicus DEM GLO-30 Public, check the license and terms here."
  (https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM.html, 2026-12-04 05:06 KST 웹 판독)
- 무료(비용): Article 5 "Financial Conditions" — "The use rights granted under this licence are free of charge to the User." (원문 그대로, 상세는 §2-3)
- 상업 이용: 라이선스 본문 전체에서 'commercial' 단어 등장 0회, 'competition'·'harm'·'value-added' 등장 0회(대소문자 무시 검색, 2026-12-04 실측). 상업 이용을 금하거나 따로 규제하는 조항은 본문에 없다. 사용권 구성은 Article 4 원문(§2-4). 법적 결론 단정 없음.
- 출처 표기: Article 6 (a)(b) — 일반 공중에 전달·배포 시 정해진 notice 문장, 수정 시 "produced using ..." 문장(원문 그대로, §2-5).
- 이용 지역·기간: Article 3 "The rights granted under this Licence are worldwide and without limitation in time." (원문, §2-4)
- 전제(Preamble 원문): "Copernicus data and information policy, regulated under European law, ensures access on a full, open and free-of-charge basis as a rule with rare exceptions when needed to protect the security interest of the Union and its Member States as well as third party IPRs." 및 "Copernicus is therefore making it available on a free basis for the general public under the terms and conditions of this Licence. The higher resolution, Copernicus WorldDEM-10 is subject of a separate licence and distribution to the general public of these higher resolution DEMs is expressly excluded from this Licence."
- 긴장점(나열만): Article 6(c) 배포·공중전달 시 면책 문구 삽입 의무, Article 6(d) 공식 승인 인상 금지, Article 6(e) 후속 이용자에 동일 의무 부과, Article 7 'as is' 제공·책임 면책·이용자가 라이선서 등을 책임 청구로부터 보호(hold harmless에 해당하는 문장), Article 9 IPR은 Copernicus가 아닌 Provider(Airbus)에 유지·상표 사용권 없음, WorldDEM-10은 본 라이선스에서 배포 제외.

## 1. 근거 소스 목록 (2026-12-04 판독)

| # | 소스 | 종류 | 판독 방법·결과 |
|---|------|------|----------------|
| 1 | https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf | 라이선스 PDF(공식 문서 사이트) | curl 다운로드 113,786바이트, pypdf 전문 추출. 3페이지. |
| 2 | https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM.html | 공식 문서 페이지 | 웹 판독 성공. "For Copernicus DEM GLO-30 Public, check the license and terms here." 문구 및 GLO-90은 "page 15, where it says \"Licence for COP-DEM-GLO-90-F Global 90m Full, Free & Open. Licence for the use of the Copernicus WorldDEM™-90\"" 안내 확인. |
| 3 | https://spacedata.copernicus.eu/collections/copernicus-digital-elevation-model | CSCDA 컬렉션 페이지 | 접속 실패 (curl exit 28 타임아웃 1회, web_scrape "dial tcp 79.137.112.132:443: i/o timeout" 1회). 원문 판독 못함 (?). |

참고(검색 스니펫에서 본 문구, 페이지 판독 실패로 원문 인용 보류): spacedata.copernicus.eu 컬렉션 페이지는 "The GLO-30 dataset is available worldwide with a free license available here"로 안내하고, 연구 이용자에게 DOI 인용을 요청한다는 스니펫이 있으나 (?). 검색 스니펫은 2026-12-04 05:04 KST 기준 인덱스 사본이다.

## 2. 라이선스 원문 (PDF 텍스트 추출 그대로, 명백한 PDF 추출 공백만 정규화)

### 2-1. 제목·전제 (Preamble 일부)

> Licence for Copernicus DEM instance COP-DEM-GLO-30-F Global 30m Full, Free & Open
> Licence for the use of the Copernicus WorldDEM-30
>
> Copernicus is the European Union programme to observe and monitor the Earth. [...]
>
> Copernicus data and information policy, regulated under European law, ensures access on a full, open and free-of-charge basis as a rule with rare exceptions when needed to protect the security interest of the Union and its Member States as well as third party IPRs.
>
> This licence concerns the use of the Copernicus WorldDEM-30 and for the reason stated above it is important to make available this Copernicus WorldDEM-30 to as many users as possible, Copernicus is therefore making it available on a free basis for the general public under the terms and conditions of this Licence. The higher resolution, Copernicus WorldDEM-10 is subject of a separate licence and distribution to the general public of these higher resolution DEMs is expressly excluded from this Licence.

### 2-2. Article 1. Acceptance

> The user must accept the terms and conditions of this licence to benefit from the rights of use granted in this licence.

### 2-3. Article 3. Scope

> This licence governs the use of the Copernicus WorldDEM-30 when made available to the users by the Licensor. They do not confer to the users a right to request the availability of the Copernicus WorldDEM-30. The rights granted under this Licence are worldwide and without limitation in time.

### 2-4. Article 4. Right of Use / Article 5. Financial Conditions

> The Licensor grants to the User the following non-exclusive rights of use regarding the Copernicus WorldDEM-30: (a) reproduction; (b) distribution; (c) communication to the General Public; (d) adaptation, modification and combination with other data and information.
>
> Article 5. Financial Conditions — The use rights granted under this licence are free of charge to the User.

### 2-5. Article 6. User Obligations (출처 표기 핵심)

> (a) When communicating to the General Public or distributing the Copernicus WorldDEM-30, the User shall inform the General Public of the source by using the following notice:
>
> © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.
>
> (b) Where the Copernicus WorldDEM-30 data have been adapted or modified, the User shall provide the following notice:
>
> "produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved".
>
> (c) Users exercising the right of distribution or communication to the General Public of the Copernicus WorldDEM-30, modified or not, must ensure that the Subsequent Users understand that neither the Licensor nor any other legal entities in charge of the Copernicus programme or the delivery of Copernicus data and information under the Copernicus programme may be held liable with regard to any aspect of the Copernicus WorldDEM-30. The following sentence or its translation in any language shall be added by such Users in a licence or any legal warning or notice covering their distribution or communication to the General Public of the Copernicus WorldDEM-30: "The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30".
>
> (d) User shall make sure not to convey the impression to the General Public that the user's activities are officially endorsed by the Provider, the Licensor or any other legal entities in charge of the Copernicus programme or the delivery of Copernicus data and information under the Copernicus programme.
>
> (e) Where the user grants to any Subsequent User the rights to distribute or communicate to the General Public the Copernicus WorldDEM-30, modified or not, he shall ensure that its Subsequent Users are bound by the above obligations.

### 2-6. Article 7. Warranty and Liability

> The Copernicus WorldDEM-30 is made available to the Users 'as is'. The User uses it under its own responsibility. Neither the Licensor nor any other legal entities in charge of the Copernicus programme or the delivery of Copernicus data and information under the Copernicus programme nor the Provider may be held liable for any type of damages resulting from the use of the Copernicus WorldDEM-30. The User will protect the Licensor and these legal entities and the Provider against any liability claim resulting from its use of the Copernicus WorldDEM-30.

### 2-7. Article 9. IPRs and Related Rights (일부)

> The Intellectual Property Rights (IPRs) and related rights attached to the Copernicus WorldDEM-30 does not belong to Copernicus, the Licensor was granted the right to sublicense the use of the Copernicus WorldDEM-30 by the Provider. The Provider has not relinquished the IPR and related rights it or its licensors holds on the Copernicus WorldDEM™-30 and the User is not receiving any IPR titles on the Copernicus WorldDEM-30 through this Licence.
>
> This Licence does not confer any right to the use of the Provider's trademarks or logos [...]

### 2-8. Article 2. Definitions (일부)

> 'Copernicus WorldDEM-30' means the WorldDEM product derived from the TanDEM-X Mission data produced by Airbus Defence and Space GmbH in a "Copernicus DEM" version consisting of a Digital Surface Model providing a horizontal sampling of 30m with a worldwide/global coverage of all Earth landmasses provided by the Licensor to the User;
>
> 'Provider' means the Copernicus WorldDEM-30 provider, i.e. Airbus Defence and Space GmbH, Germany;

## 3. 문서에 없는 것 / 긴장점 (나열만, 판단 없음)

1. 'commercial' 단어 등장 0회: 본 라이선스 본문(3페이지 전문)에서 'commercial', 'competition', 'harm', 'value-added' 문자열이 모두 0회였다. 상업 이용을 따로 규제하는 조항은 본문에 없다. (Article 4의 사용권 열거가 유일한 권한 범위.)
2. Article 6(c): 배포·공중전달 시 라이선스/법적 경고/notice에 면책 문장("The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30") 또는 그 번역을 넣도록 요구한다.
3. Article 6(d): 공식 승인을 받은 것처럼 보이게 하지 말 것. Article 6(e): 후속 이용자에게도 위 의무를 부과하도록 보장할 것.
4. Article 7: 'as is' 제공, 어떤 손해 배상 책임도 없음, 그리고 "The User will protect the Licensor and these legal entities and the Provider against any liability claim resulting from its use" (이용자가 라이선서·Provider 등을 책임 청구로부터 보호할 것).
5. Article 9: IPR과 관련 권리는 Copernicus에 속하지 않고 Provider(Airbus Defence and Space GmbH)가 유지, 이용자는 상표·로고 사용권을 얻지 못함.
6. Preamble: WorldDEM-10(고해상도)은 별도 라이선스이며 일반 공중 배포는 본 라이선스에서 명시적으로 제외.

## 4. 확인 못한 것 (?)

1. spacedata.copernicus.eu 컬렉션 페이지(CSCDA, Copernicus Digital Elevation Model) 원문: 접속 2회 모두 실패(curl exit 28 타임아웃, web_scrape i/o timeout). 검색 스니펫상 "The GLO-30 dataset is available worldwide with a free license available here"와 연구 이용자 DOI 인용 요청 문구가 있었으나, 원문 판독 실패로 인용 보류 (?).
2. Sentinel Hub의 COPERNICUS_30(demInstance) API 접근은 2026-08-25 공지로 CCM 등록이 필요하다는 안내가 문서 페이지에 있다("Access to Copernicus DEM 30m (COPERNICUS_30) is restricted to authorized user categories. Requests that don't specify demInstance now default to Copernicus DEM 90m (COPERNICUS_90). To continue accessing the COP DEM 30m, users are required to register as CCM users."). 이는 데이터 접근 절차의 제한이고 라이선스 조건(Article 4~5)과는 별개 사항이다.
3. GLO-30의 일부 커버리지는 이용자 등급 제한 인스턴스(COP-DEM_GLO-30-DTED-R / -DGED-R)로 별도 ESA-User Licence를 따른다는 설명이 검색 스니펫에 있었으나, 해당 문서 원문은 판독하지 못했다 (?).

