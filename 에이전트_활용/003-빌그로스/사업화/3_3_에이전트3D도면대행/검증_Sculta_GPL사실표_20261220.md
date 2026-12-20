# Sculta GPL-3.0 사실표 (1220_PO_03)

만복 1220_PO_03 납품 (2026-12-20, 기한 12/20 15:00). **법률 판정 아님** — GPL-3.0 원문 조항과 FSF 공식 FAQ를 근거로 '가능 / 불가 / 미확인'을 정리한 사실표입니다. 법률 자문이 아니며, 최종 판단은 만복 법률·마스킹 판정 몫입니다. #916(크몽 상품 등록 초안, 등록 금지 유지)의 보류 사유 해소용입니다.

## 0. 대상·확인 실물 (2026-12-20 09:1x KST 확인)

- 업스트림: github.com/wrong-nebula/sculta (에이전트용 순수 Rust 3D 모델링 엔진, B-rep·CLI·MCP 서버). README License 섹션 원문: "GNU General Public License v3.0 or later (`GPL-3.0-or-later`) — see LICENSE." GitHub API 라이선스 필드 "GNU General Public License v3.0"과 일치. 별 33,167, 최신 푸시 2026-12-14.
- 조항 인용 전부는 위 저장소 LICENSE 파일(GPL-3.0 본문 전문)에서 그대로 옮긴 것이고, 오늘 본문을 직접 읽어 확인했습니다.
- 런100 기록(12/18) 기준 로컬 설치물 /workspace/sculta 바이너리 0.4.7·sculta-mcp. 12/20 재확인 결과 해당 경로에 설치물 없음(삭제됨 — 재설치 시 재실측 필요).
- 서드파티 문구(런100, opensourcealternatives.to 12/15 페이지): "사용·셀프호스팅은 상업 포함 자유. Sculta를 포함해 배포하는 소프트웨어는 GPL-3.0 이상으로 소스 공개 필요." 서드파티 페이지이므로 공식 문서로 간주하지 않습니다.

## 1. 사실표

| # | 판단 항목 | 판정 | GPL-3.0 원문 근거 (LICENSE 그대로 인용) | 비고·조건 |
|---|-----------|------|----------------------------------------|-----------|
| 1 | 툴 자체 실행·운영 (서버에서 상업 서비스 백엔드로 사용) | 가능 | §2 "This License explicitly affirms your unlimited permission to run the unmodified Program." §2 "You may make, run and propagate covered works that you do not convey, without conditions so long as your license otherwise remains in force." §0 propagate 예외: "except executing it on a computer or modifying a private copy" | 배포·전달(convey)이 없는 한 무조건. §9 "You are not required to accept this License in order to receive or run a copy of the Program." 무보증 고지는 별도 필요(8행) |
| 2 | Sculta 산출물(생성 STL/STEP/SVG/PNG 도면) 상품 판매 | 가능 (조건부) | §2 "The output from running a covered work is covered by this License only if the output, given its content, constitutes a covered work." FSF FAQ #GPLOutput: "copyright law does not give you any say in the use of the output people make from their data using your program... the copyright status of the output inherits that of the input it was generated from" | 산출물에 프로그램 내 텍스트·아트가 그대로 복사되는 경우(Bison형)만 출력도 라이선스 적용 — FAQ #GPLOutput의 예외 조항. CAD 기하 출력은 해당 사례가 아니라는 해석이 관행이나 전수 확인 아님(유보 2). 산출물 입력(고객 자료·내 스크립트)의 저작권 상태는 별도 관리 |
| 3 | Sculta-Pipe 스크립트(원작, Sculta 소스 미복사) 상품 첨부 | 가능 | §0 "A 'covered work' means either the unmodified Program or a work based on the Program." (원작 스크립트는 이에 해당하지 않음) §5 aggregate: "A compilation of a covered work with other separate and independent works... Inclusion of a covered work in an aggregate does not cause this License to apply to the other parts of the aggregate." FSF FAQ #CanIUseGPLToolsForNF: "Yes, because the copyright on the editors and tools does not cover the code you write." | CLI·파이프로 Sculta를 호출하는 것만으로 파생물 아님(§5, FAQ). 스크립트의 저작권·라이선스는 우리가 자유로이 정함 |
| 4 | Sculta 소스를 임포트·수정해 만든 파생 스크립트 상품 첨부 | 불가는 아니나 GPL 의무 발생 | §0 modify 정의: "To 'modify' a work means to copy from or adapt all or part of the work in a fashion requiring copyright permission... The resulting work is called a 'modified version'... or a work 'based on' the earlier work." 파생물은 covered work → 전달 시 GPL 조건 적용(§4~§6) | GPL-3.0 유지 + 소스 공개 의무. 실무 회피책은 3행(원작 스크립트로 제한) |
| 5 | sculta 바이너리를 상품에 포함 배포 | 가능하되 GPL 의무 동반 | §6 "You may convey a covered work in object code form under the terms of sections 4 and 5, provided that you also convey the machine-readable Corresponding Source under the terms of this License, in one of these ways: (a)~(e)" | 유료 포함 배포도 금지가 아니고 Corresponding Source 제공 조건(§6d 네트워크 서버 방식 등)이 붙음. 실무상 미채택 권고 |
| 6 | 바이너리 미포함 (툴은 서버 내 실행, 상품엔 산출물·스크립트만) | 가능 (의무 없음) | §0 convey 정의: "any kind of propagation that enables other parties to make or receive copies" — 상품에 covered work가 없으면 전달 의무 자체가 없음. §2와 결합 | 런100 계획("툴 자체 비재배포·서버 실행")과 일치. #916 FAQ에 이 운영 방식 명시 권장 |
| 7 | 상표·이름 사용 ("Sculta 기반" 마케팅 표기) | 미확인 | 라이선스는 저작권만 다룸(§0 "Copyright" 정의). README·LICENSE에 상표 조항 없음 | 상품 문구는 "Sculta" 직접 표기 대신 기술 기반 표기 검토 권장. 필요 시 권리자 확인 |
| 8 | 무보증·책임 한계 (상품 설명 반영) | 불가 없음 — 고지 필요 | §15 "THERE IS NO WARRANTY FOR THE PROGRAM, TO THE EXTENT PERMITTED BY APPLICABLE LAW... THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE PROGRAM IS WITH YOU." §16 "IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER... BE LIABLE..." | 상품 설명·FAQ에 무보증 고지 반영 권고 |

FSF FAQ 두 항목(#GPLOutput, #CanIUseGPLToolsForNF)의 전문은 gnu.org/licenses/gpl-faq.en.html 기준이며, 아래 유보 1처럼 오늘 직접 열람이 막혀 2021-12-23 아카이브 스냅샷과 검색 발췌로 확인했습니다.

## 2. 유보·미확인 항목

1. gnu.org GPL FAQ 라이브 열람 실패 (12/20 09시경 연결 초기화 2회) — FAQ 인용(#GPLOutput 질문·답변 전문, #CanIUseGPLToolsForNF 질문·답변 전문)은 2021-12-23 아카이브 스냅샷에서 원문 직접 확인. 라이브 재확인 권장.
2. Sculta 출력물에 프로그램 내 텍스트가 자동 삽입되는지(Bison형 예외 해당 여부) — README·docs에서 이런 사항 확인 못함, 전수 확인 아님.
3. Sculta 공식 문서에 산출물·상업 이용에 대한 명시적 조항 부재 — README(23,445바이트) 전문 검색 기준 output/commercial/sell/generated 관련 안내 없음. docs 전수는 아님.
4. 상표권 안내 부재 — 저작권 라이선스와 상표권은 별개.
5. "or later" 감시 — §14로 v3 고정 사용 가능("you have the option of following the terms and conditions either of that numbered version or of any later version"). 업스트림 라이선스 파일 변경 이력 감시 필요.
6. 로컬 설치물 /workspace/sculta 현재 부재 — 런100 기록(12/18) 기준. 재설치 후 라이선스 파일 동봉 여부 재확인 권장.

## 3. 출처

- LICENSE 원문: github.com/wrong-nebula/sculta/blob/main/LICENSE (GPL-3.0 본문 전문)
- README: github.com/wrong-nebula/sculta/blob/main/README.md (License 섹션)
- FSF GPL FAQ #GPLOutput·#CanIUseGPLToolsForNF: gnu.org/licenses/gpl-faq.en.html (2021-12-23 아카이브 스냅샷 경유, web.archive.org/web/20211223113712/http://www.gnu.org/licenses/gpl-faq.en.html)
- 기존 기록: 검증_런100_스컬타라이선스조사_20261218.md (PR #916 브랜치 fo/po04-kmong-listing 트리)
- 서드파티: opensourcealternatives.to/item/sculta (12/15 페이지, 런100 인용)
