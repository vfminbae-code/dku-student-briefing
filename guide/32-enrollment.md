## 32. 재학생 수 기준값(enrollment)과 인원 비율 표시 (2026-12-21 추가 — 사용자 요청 #12266, #12455 학생팀 확인값 우선)

인원(참여·서명·참석·투표·응답)이 나오면 규모를 가늠할 수 있게 **항상 재학생 수 기준 비율을 함께** 쓴다. 기준값은 문장·코드에 직접 박지 않고 `rule_facts.json`의 `enrollment`와 공개 `data-jukjeon.js`의 `meta.enrollment`에서 불러 쓴다.

### 32-1. 기준값 구조 (`enrollment`) — ① 학생팀 확인값(staff) · ② 총학생회 공표 정회원 수(council) · ③ 홈페이지 공시값(public) · history

- 두 곳에 같은 값을 둔다 — `dku-student-briefing/rule_facts.json`의 `"enrollment"`와 `dku-student-briefing/data-jukjeon.js` 공개 `"meta.enrollment"`(정확히 같은 값이어야 한다).
  ```json
  {"staff": null,
   "public": {"undergrad": {"jukjeon": 11649, "cheonan": 10584, "total": 22233},
              "grad": {"jukjeon": 3097, "cheonan": 1002},
              "as_of": "2026-04-01",
              "source": "https://cms.dankook.ac.kr/web/kor/750",
              "checked_at": "2026-12-21"},
   "history": []}
  ```
- **① `enrollment.staff` — 학생팀 확인값**(포털 등 내부 자료, 사용자가 직접 알려준 숫자). 있으면 **항상 ①을 쓰고, ②는 참고로만 남긴다**:
  ```json
  {"undergrad": {"jukjeon": 12000, "cheonan": 11000, "total": 23000},
   "as_of": "2026-12-21", "kind": "재학", "given_at": "2026-12-21",
   "source": "학생팀 확인(포털)"}
  ```
  - `undergrad`: 죽전·천안 학부 인원과 합계(`total` = 두 캠퍼스 합).
  - `as_of`: 기준일(`YYYY-MM-DD`) 또는 학기(`YYYY-N학기`, 예 `2026-2학기`).
  - `kind`: 구분 — `재학` 또는 `재적`(휴학 포함 숫자를 주면 그대로 저장하고 `재적`으로 표시).
  - `given_at`: 학생팀이 알려준 날짜(`YYYY-MM-DD`), `source`: `학생팀 확인(포털)` 고정.
  - 아직 학생팀 확인값이 없으면 `staff`는 `null`이다(현재 `null` → ② 공시값 적용).
- **② 총학생회 공표 정회원 수(`enrollment.council`)** — 양 캠퍼스 총학생회가 공표한 정회원 수(2026.12.22 공동 학생총회 개회 당시 양캠 합계 20,334명). 캠퍼스별 정회원 수는 아직 공표 전이라 지금은 합계(`total`)만 둔다: `{"total": 20334, "as_of": "2026-12-22", "source": "…"}`. 공표 정회원 수는 ① 학생팀 확인값이 없을 때 ③ 공시 재학생 수보다 먼저 쓰는 기준값이다(우선순위 ① `staff` → ② `council` → ③ `public`). 사용자가 공표 정회원 수를 알려주면 `council`을 갱신하고 `history`에 한 줄 남긴다. [2026-12-25 추가]
- **② `enrollment.public` — 홈페이지 공시값**(대학현황 `https://cms.dankook.ac.kr/web/kor/750`, 2026.4.1 고등교육통계 기준, 휴학생 제외): 죽전 학부 11,649 · 천안 10,584 · 합계 22,233 · 대학원 죽전 3,097 · 천안 1,002, `as_of: "2026-04-01"`, `source`, `checked_at`.
- **`enrollment.history`** — 기준값이 바뀔 때마다 `{"at": "YYYY-MM-DD", "field": "staff"|"public", "prev": {…}, "new": {…}}` 한 줄씩 남긴다(날짜·이전 값·새 값).
- **인원 기준값 우선순위: ① `staff` > ② `council` > ③ `public`.** ①이 있으면 항상 ①을 쓰고, 나머지는 참고로만 남긴다. 활성 기준값은 `app.js`의 `enr()`(①→②→③)와 `work/dku/enrollment_ratio.py`의 `active()`가 읽는다.
  - 사용자가 '재학생 수'를 알려주면 다른 확인 없이 바로 ①을 갱신한다(사용자는 학생팀 담당자이며 포털에서 직접 확인한 숫자임).
  - 캠퍼스 하나만 알려주면 그 캠퍼스만 바꾸고 **나머지는 기존 값을 유지**한다(`enrollment_ratio.py --set-staff`가 기존 활성 값과 합쳐 저장하고 `total`을 다시 계산).
  - '재적'(휴학 포함) 숫자를 주면 그대로 저장하되 구분(`kind`)을 `재적`으로 표시하고, 화면·문장도 `죽전 학부 재적생`으로 바꾼다.
  - **숫자를 추정하거나 반올림해 저장하지 않는다.**
  - **사용자가 준 숫자를 홈페이지 숫자로 덮어쓰지 않는다** — 월 1회 공시 확인 때도 ①이 있으면 ①을 유지하고 ②만 갱신한다(`scheduled-actions/📋-죽전-학생자치-브리핑-업데이트/action.md` 12장).
  - 공시의 `undergrad.total`은 `jukjeon+cheonan` 합과 같아야 하고, `staff`가 있으면 `kind`·`as_of`·`given_at`·`source` 형식을 갖춘다.

### 32-2. 쓰는 규칙 (사용자 지정 1~5번)

1. **참여·서명·참석·투표·응답 인원이 나오면 소수점 첫째 자리까지 비율을 같이 쓴다.** 예: `980명(죽전 학부 재학생의 약 8.4%)`. 한 문장에 두 인원이 이어지면 첫 인원에 분모를 밝히고 다음 인원은 짧게 — `980명(죽전 학부 재학생의 약 8.4%), 참석 희망 717명(약 6.2%)`.
2. **기본 분모는 죽전 학부 재학생**(활성 기준값 `jukjeon`). 천안 사안은 천안 학부(`cheonan`), 두 캠퍼스 공동 사안은 학부 합계(`total`), 대학원 사안은 해당 캠퍼스 대학원 수(`grad.jukjeon`·`grad.cheonan`)를 쓰며 **어느 분모를 썼는지 문장에 드러나게** 쓴다(예: `천안 1,250명, 천안 학부 재학생의 약 11.8%`).
3. **정족수·성원은 학생회칙이나 공식 공고 기준을 우선한다.** 재학생 수 기준 정족수는 참고용이며, 정족수 충족 여부를 이 숫자로만 판단하지 않는다.
4. **에브리타임 글 수·댓글·공감 수는 같은 사람이 여러 번 쓸 수 있으므로 재학생 대비 비율을 계산하지 않는다.**
5. **언론이 다른 숫자를 쓰면 원문 숫자는 그대로 두고, 비율은 우리 기준값으로만 계산한다.**

### 32-3. 자동으로 다시 계산하는 대상 (기준값이 바뀌면 함께 갱신)

- **특별 보고·카카오톡 보고의 모든 비율** — 개요·판단(`verdict.judgment`)·상황·앞으로·gist·brief·변동 문구·`stage_reason`·통합 경과·`meta.source_status`의 비율. 화면은 `app.js`의 `enrEnsure`가 비율이 없으면 붙이고, 이미 적힌 비율(전체형 `죽전 학부 재학생의 약 8.4%`·짧은형 `약 6.2%`)은 활성 기준값으로 다시 계산한다. 저장 문장은 `python3 work/dku/enrollment_ratio.py --refresh --write`가 다시 계산한다.
- **규정 실제 수치** — 활성 기준값(죽전 학부)으로 환산한 정족수: 회원 1/10(소집 요구, 11,649명 기준 약 1,165명) · 회원 1/8(개회, 약 1,457명) · 33.3%(선거, 약 3,880명) · 출석 2/3 예시(1,000명 출석 시 667명, 개회 정족수 1,457명 출석 시 972명). `enrollment_ratio.py --rules`와 `app.js`의 `enrQuorum()`이 계산하고, 화면은 `enrRuleNote()`가 규정 조문 요지에 실제 인원을 덧붙이고 `enrRuleRef()`가 규정 쟁점 표 아래 기준 줄로 보여 준다.
- **공지 기준과의 비교** — 죽전 소집 조건 1,000명(회원 1/10 약 1,165명보다 165명 적음, 죽전 학부 재학생의 약 8.6%), 천안 개회 기준 1,250명(천안 회원 1/8 약 1,323명보다 73명 적음, 천안 학부 재학생의 약 11.8%) 등 차이 문구까지 활성 기준값으로 다시 계산한다.
- **PC 3단 요약 칸 아래 기준 줄(`enrBaseLine()`)** — `enrRefHtml()`이 특별 보고·언론 보도·업무 참고 요약 칸 맨 아래에 표시한다.
- **이용 안내 한 줄(`enrAboutLine()`)** — 공개 `이용 안내`의 `#ab-enr`에 활성 출처 문구를 넣는다.
- 계산 도구: `python3 work/dku/enrollment_ratio.py --all`(기준 줄·이용 안내·규정 실제 수치·공지 비교), `--show <인원> [basis]`, `--rules`, `--refresh [--write]`, `--set-staff … [--write]`, `--set-public … [--write]`.

### 32-4. 화면에 쓰는 출처 표기

- **① `staff`가 있을 때**: `죽전 학부 재학생 N명 · 학생팀 확인(YYYY.MM.DD 기준)` (구분이 `재적`이면 `죽전 학부 재적생 N명 · 학생팀 확인(YYYY.MM.DD 기준)`). 기준일이 학기면 `(2026-2학기 기준)`.
- **①이 없을 때만**: `죽전 학부 재학생 11,649명 · 2026.4.1 공시 기준` (현재 ①이 없으므로 화면에는 이 문구가 표시된다).
- 이용 안내 한 줄: ①이 있으면 `인원 비율은 학생팀 확인(포털)의 학부 재학생 수(YYYY.MM.DD 기준)로 계산합니다.`, ①이 없으면 `인원 비율은 단국대 홈페이지 대학현황의 학부 재학생 수(고등교육통계 기준)로 계산합니다.`(이 문구의 `고등교육통계`는 방문 통계가 아니므로 GoatCounter 문구 금지 검사에서 이 낱말만 예외).
- **비율을 생략하는 곳**: 경우별 대응 조건(`report.detail.branches[].cond`)은 30자 압축 문구라 비율을 생략하고, 규정 조문 인용(`rule_detail[].articles`)은 조문 원문이므로 저장 문장을 고치지 않는다(화면이 실제 인원만 덧붙임).
- **금지 사항**: 숫자를 `app.js`·`index.html`·문장에 직접 박지 않는다(계산된 정족수 인원 포함). ①이 있는데 ② 공시값·공시 출처로 표기하지 않는다. ② 공시값으로 ①을 덮어쓰지 않는다. 기준값 숫자를 추정·반올림하지 않는다. 이미 적힌 비율을 기준값과 다르게 두지 않는다.
- **상한**: 인원 비율이 문장에 들어가는 만큼 `report.conclusion`(앞으로+학교는) 130자, 핵심 3줄 85자, 상단 요약 340자, 카카오톡 보고 본문 1,500자·한 줄 190자.

### 32-5. 갱신 절차

- **사용자가 재학생 수를 알려주면**(① staff): `python3 work/dku/enrollment_ratio.py --set-staff --jukjeon <죽전> [--cheonan <천안>] --as-of <YYYY-MM-DD|YYYY-N학기> [--kind 재학|재적] --write` → 이어서 `python3 work/dku/enrollment_ratio.py --refresh --write`(저장 문장 비율 다시 계산) → `python3 work/dku/encrypt_et.py --staff work/dku/staff_current.json` → `check_writing.py` → 배포. `history`에 날짜·이전 값·새 값이 자동으로 남는다.
- **월 1회 공시 확인**(② public): `--set-public --jukjeon … --cheonan … --as-of YYYY-04-01 --write`(또는 두 파일을 같은 값으로 직접 수정). ①이 있으면 ①은 그대로 두고 ②만 갱신한다.
- `scheduled-actions/📋-죽전-학생자치-브리핑-업데이트/action.md` 12장 — 매월 첫 정기 갱신 때 대학현황 페이지를 확인한다. 페이지가 열리지 않거나 숫자를 확인할 수 없으면 기존 값과 기존 `checked_at`을 유지한다(추정값 금지).

### 32-6. 자동 검사 (`check_writing.py` → `check_enrollment_ratio`)

- **오류(exit 1)**: `meta.enrollment`가 `staff`/`public`/`history` 구조가 아니거나(옛 평면 구조 포함) 형식·합계·날짜·`kind`·`source`가 틀리면 실패. `rule_facts.json`의 `enrollment`와 `data-jukjeon.js` `meta.enrollment`가 다르면 실패. `app.js`에 `enr`·`enrLabel`·`enrCap`·`enrEnsure`·`enrBaseLine`·`enrAboutLine`·`enrAboutApply`·`enrQuorum`·`enrRuleNote`·`enrRuleRef`·`enrRefHtml` 연동이나 출처 표기(`학생팀 확인(YYYY.MM.DD 기준)`/`YYYY.M.D 공시 기준`), `#ab-enr`, 이용 안내 기준 한 줄이 없거나 `app.js`·`index.html`에 재학생 수(계산된 정족수 인원 포함)를 직접 박았으면 실패. 이 문서의 규칙 문장이 없어도 실패.
- **경고(`WARNING`, exit 0 유지)**: 활성 기준값(① 있으면 ①, 없으면 ②) 기준으로 특별 보고·카카오톡 보고의 참여·서명·참석·투표·응답 맥락 `N명`에 비율 표기(`%`)가 없거나, 비율 값이 계산(소수점 첫째 자리)과 다르거나, 적힌 정족수 실제 인원(`회원 1/10`·`1/8`·`33.3%`·출석 `2/3` 예시)이 계산과 다르면 경고.
- **검증 시험**: `python3 work/dku/test_check_writing_enrollment.py` — ① 없을 때(공시 적용)와 ① 있을 때(학생팀 확인값 적용·재적 포함) 모두 긍정(exit 0)과 비율 누락·비율 불일치(경고)·구조 오류·불일치·하드코딩·안내/기준 줄/지침 누락(각 exit 1)을 확인한다.
