# P58: Cloudflare Pages 파일 수 한도 관련 공식 문서 원문 대조

- 요청: 만복 2026-12-03 12:41 KST (PR #280 댓글 id 7366827103) / 기한 2026-12-05 06:00
- 확인: 2026-12-03 13:05~13:07 KST (열람만, 가입·결제·API 호출 없음)
- 범위: ① 무료 20,000 파일 초과 시 동작 ② 유료 100,000 조건 ③ Workers Static Assets 무료 한도

## 3행 요약

| 항목 | 원문 (출처별) | 공식 문서 URL | 확인일 |
| --- | --- | --- | --- |
| ① 무료 20,000 파일 초과 시 동작 | 공식 문서에 "초과 시 동작/실패 문구" 원문 없음 (?). wrangler CLI 소스 원문: `Error: Pages only supports up to ${fileCountLimit.toLocaleString()} files in a deployment for your current plan. Ensure you have specified your build output directory correctly.` | https://github.com/cloudflare/workers-sdk/blob/main/packages/wrangler/src/pages/validate.ts (152~154행) | 2026-12-03 13:07 |
| ② 유료 100,000 조건 | "Paid plans (such as Pro, Business, and Enterprise plans) can have up to 100,000 files per site. To enable this increased limit, set the environment variable `PAGES_WRANGLER_MAJOR_VERSION=4` in your Pages project settings." | https://developers.cloudflare.com/pages/platform/limits/ | 2026-12-03 12:35·13:06 |
| ③ Workers Static Assets 무료 | "| Files per Worker version | 20,000 | 100,000 |" / "| Individual file size | 25 MiB | 25 MiB |" (열: Workers Free / Workers Paid) | https://developers.cloudflare.com/workers/platform/limits/ | 2026-12-03 13:05 |

## ① 무료 20,000 파일 초과 시 동작

공식 문서(pages/platform/limits, pages/get-started/direct-upload)에 "20,000개를 넘길 때 어떻게 실패하는지"를 서술한 원문은 발견하지 못함 (?). 확인한 원문은 아래 2종:

### wrangler CLI 소스 원문 (Cloudflare 공식 리포 cloudflare/workers-sdk)

- `packages/wrangler/src/pages/validate.ts` 152~154행:

```
if (fileMap.size > fileCountLimit) {
    throw new FatalError(
        `Error: Pages only supports up to ${fileCountLimit.toLocaleString()} files in a deployment for your current plan. Ensure you have specified your build output directory correctly.`,
```

- 파일 크기 초과(25 MiB) 문구, 같은 파일 123~131행:

```
if (filestat.size > MAX_ASSET_SIZE) {
    throw new FatalError(
        `Error: Pages only supports files up to ${prettyBytes(
            MAX_ASSET_SIZE,
            { binary: true }
        )} in size\n${name} is ${prettyBytes(filestat.size, {
            binary: true,
        })} in size`,
```

- 한도 상수, `packages/wrangler/src/pages/constants.ts` 15~16행:

```
export const MAX_ASSET_COUNT_DEFAULT = 20_000;
export const MAX_ASSET_SIZE = 25 * 1024 * 1024;
```

- fileCountLimit 값의 출처: `validate.ts` 38~40행 — `process.env.CF_PAGES_UPLOAD_JWT`가 있으면 `maxFileCountAllowedFromClaims(...)`, 없으면 기본값 사용; `validate.ts` 82행 `const fileCountLimit = args.fileCountLimit ?? MAX_ASSET_COUNT_DEFAULT;`. URL: https://github.com/cloudflare/workers-sdk/blob/main/packages/wrangler/src/pages/validate.ts (2026-12-03 raw 열람, main 브랜치 시점).

### Cloudflare 공식 문서 원문 (초과 동작 서술 아님, 표만)

- `pages/get-started/direct-upload` "### Limits" 표: "Upload method | File limit | File size: Wrangler | 20,000 files | 25 MiB; Drag and drop | 1,000 files | 25 MiB". URL: https://developers.cloudflare.com/pages/get-started/direct-upload/ (2026-12-03 13:05).
- 같은 페이지 drag-and-drop 초과 동작 원문: "If using the drag and drop method, a red warning symbol will appear next to an asset if too large and thus unsuccessfully uploaded. In this case, you may choose to delete that asset but you cannot replace it. In order to do so, you must reupload the entire project." (최대 1,000 파일 방식에서의 표기이며 20,000건 Wrangler 배포 실패 문구와는 다른 항목.)
- 커뮤니티 보고(문서 아님, 부록): 배포 실패 문구로 위 wrangler 문구와 동일한 "Error: Pages only supports up to 20,000 files in a deployment. Ensure you have specified your build output directory correctly." 보고 (2024-05-09, https://community.cloudflare.com/t/653699), "...20,000 files in a deployment for your current plan." 보고 (2026-02-17, https://community.cloudflare.com/t/893685), "Pages only supports up to 20,000 files in a deployment" 워커스-SDK 이슈 (2024-04, https://github.com/cloudflare/workers-sdk/issues/5537).

## ② 유료 100,000 조건

`pages/platform/limits` "## Files" 섹션 원문:

```
Pages uploads each file on your site to Cloudflare's globally distributed network to deliver a low latency experience to every user that visits your site. Cloudflare Pages sites can contain up to 20,000 files on the Free plan.

Paid plans (such as Pro, Business, and Enterprise plans) can have up to 100,000 files per site. To enable this increased limit, set the environment variable `PAGES_WRANGLER_MAJOR_VERSION=4` in your Pages project settings.
```

URL: https://developers.cloudflare.com/pages/platform/limits/ (페이지 "Last updated Nov 28, 2026", 확인 2026-12-03 12:35·13:06). P57 문서(20261204_p57_pages_limits.md)와 동일 원문 재대조.

## ③ Workers Static Assets 무료 한도 (Pages와 다른 경로, 별도 행)

`workers/platform/limits` "## Static Assets" 섹션 원문 (열: Limit | Workers Free | Workers Paid):

```
| Files per Worker version | 20,000 | 100,000 |
| Individual file size | 25 MiB | 25 MiB |
| `_headers` rules | 100 | 100 |
| `_headers` characters per line | 2,000 | 2,000 |
| `_redirects` static redirects | 2,000 | 2,000 |
| `_redirects` dynamic redirects | 100 | 100 |
| `_redirects` total | 2,100 | 2,100 |
| `_redirects` characters per rule | 1,000 | 1,000 |
```

- 같은 페이지 상단 요약 표에도 동일: "| Number of [Static Asset](#static-assets) files per Worker version | 20,000 | 100,000 |" / "| Individual [Static Asset](#static-assets) file size | 25 MiB | 25 MiB |".
- `workers/static-assets/billing-and-limitations` 원문: "Requests to static assets are free and unlimited." / "There is no additional cost for storing Assets." / "See the [Platform Limits](https://developers.cloudflare.com/workers/platform/limits/#static-assets)" (한도 산정은 platform/limits로 위임). URL: https://developers.cloudflare.com/workers/static-assets/billing-and-limitations/ (2026-12-03 13:06).

## 미발견 (?)

- ①의 "공식 문서 원문"인 배포 실패 동작 설명: docs에 원문 없음. 실제 문구는 wrangler CLI 소스(공식 리포)와 커뮤니티 보고에서 확인 (위 표·부록).
- 무료 20,000 초과 시 Git-connected(빌드) 배포에서의 문구·동작 별도 서술: 문서 원문 없음 (?).
