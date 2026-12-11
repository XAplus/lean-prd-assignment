# 08. 기술 스택

| 제품 | 버전 | 최종 수정 | 관련 가설 |
|---|---|---|---|
| 짐틈 | 0.1 | 2026-12-11 | 전체 |

## 1. 아키텍처 개요

```mermaid
flowchart LR
    A["여행객"] --> B["로컬 조건 카드"]
    C["운영자"] --> B
    C --> D["익명 CSV"]
    D --> E["Python 집계"]
    E --> F["BML 로그"]
```

### ADR-1 — MS0는 정적 브라우저 카드와 수동 기록

가상 요청 확정과 중단 이유만 관찰하면 되므로 HTML/CSS/JS와 로컬 CSV로 시작한다. 이미 경험한 Spring Boot·Thymeleaf·MySQL 조합은 서버에 동시 운영자와 재고가 생길 때 전환 후보로 남긴다. 고정 카드 프로토타입은 예약이나 결제 요청을 외부로 보내지 않는다.

## 2. 계층별 스택

| 계층 | 선택 | 선택 근거 (MVP 관점) | 검토한 대안 | 월 비용(예상) | 리스크 / 전환 조건 |
|---|---|---|---|---|---|
| 프론트엔드 | HTML5/CSS/바닐라 JS | 단일 카드와 버튼 상태를 한 파일에서 수정 | Thymeleaf + Spring MVC | 0원, 기존 기기 | 화면이 3개를 넘고 상태 공유가 반복되면 템플릿 검토 |
| 백엔드/API | 운영자 워크시트와 JS 상태 | 실예약·수령 API 호출 없이 E1 수행 | Spring Boot REST API | 0원, 로컬 | 두 운영자가 동시에 예약을 수정하게 되면 서버 API 도입 검토 |
| 데이터 | UTF-8 CSV + Python csv | 한 행을 검토하고 코드 중복을 집계하기 쉬움 | SQLite | 0원, 로컬 | 일 30회 초과 또는 다중 입력 시 SQLite/서버 DB 검토 |
| 인증 | 운영자 관리 하의 익명 코드 | 가상 시나리오에 이름·연락처가 불필요 | Spring Security 세션 | 0원, 로컬 | 예약 상태를 참가자가 개별 조회할 때 실제 인증 검토 |
| 호스팅/배포 | 운영자 기기에서 로컬 HTML 열기 | 자체 호스팅 없이 감독 진행 | 승인된 HTTPS 정적 배포 | 0원, 기기·인터넷 기존 사용 | 원격 참가자가 다수를 차지하면 HTTPS 정적 미리보기 검토 |
| 분석·실험 | Python csv 집계, URL의 `variant` Feature Flag | 가격·시간 유지, 장소 유형만 바꿔 재현 가능 | PostHog 또는 운영자 스프레드시트 | 0원, 로컬 | 동시에 여러 테스트를 하면 안정적 배정과 이벤트 관리 도구 도입 검토 |
| CI/CD | GitHub Actions에서 PRD 검증·가상 데이터 집계 | 원본 CSV와 결과 불일치 및 파일 규격 누락 감지 | 로컬 사전 검증 | 포함량 안에서 추가 0원으로 예산 가정 | 비공개 저장소의 계정별 포함량을 점검하고 초과 위험 시 로컬 실행 |

## 3. 분석 · 실험 · Feature Flag

E1 플래그는 `variant=home`이다. 장소를 비교할 후속 실험에서만 `variant=partner`를 연다. 참가자에게 고정 링크를 전달하여 조건 오염을 줄인다. 가상 결과는 `source=synthetic`로 분리하며 Actions에는 실제 참가자 원자료를 올리지 않는다. Actions는 PRD 검증과 가상 CSV 집계 규칙을 실행한다. 상용 도구를 도입하면 가격은 그 시점에 재검토한다.

공식 문서 확인일 2026-12-11. URL 쿼리 읽기, Python CSV 행 파싱, 비공개 저장소의 계정별 Actions 사용량을 각각 확인했다. 월 0원은 기존 장비와 포함량을 쓰는 이 실험의 비용 가정이다. [MDN URLSearchParams](https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams) · [Python csv](https://docs.python.org/3.12/library/csv.html) · [GitHub Actions 과금](https://docs.github.com/en/actions/concepts/billing-and-usage)

## 4. 지금 하지 않을 것

| 항목 | 다시 검토할 조건 |
|---|---|
| Kakao 지도와 실제 주소 | 검색 반경이 두 지역 이상으로 넓어지고 정보 공개 절차가 마련될 때 |
| 실결제 | 실물 보관 운영 책임과 취소·환불 절차가 승인될 때 |
| 자체 실명 인증 | 독립 계정과 주문 상태 조회를 운영할 때 |
| 네이티브 앱 | 모바일 웹 반복 사용과 설치 수요가 실측될 때 |
