# 죽전·천안 학생자치 브리핑 운영 런북 (매 회차 먼저 읽는 요약)

> 세부 규칙은 `WRITING-GUIDE.md` 목차에서 해당 장 `guide/XX-….md`만 펼쳐 읽는다.
> **`CHANGELOG*.md`·`check_*.py`·`checks/*.py`·`work/dku/archive/`는 열지 않는다.**

## 1. 실행 유형·시각 (KST)
- 정기: 평일 07:10·16:40·22:40, 주말·공휴일 09:10·22:40, 23:30 심야(7대 중대 사안만), 07:05 야간 알림.
  - 아침(평일 07:10·휴일 09:10): 인스타 50개+언론·유튜브+특별 보고+업무 참고 + **신설 발굴·GoatCounter 하루 1회**.
  - 오후(16:40): 위와 같되 신설 발굴·GoatCounter 생략. 저녁(22:40)·심야(23:30): 주요 13개+언론·유튜브(+업무 참고).
- 빠른 점검: 2시간 간격(01·03·07·09·11·13·15·17·19·21·23시), `주의` 이상일 때만(천안 포함). 사용량 절약(`usage_saver`)이면 정기 갱신만.
- 단계 4종(평시·관심·주의·긴급), 주기 1·2·3시간·정기. 24시간 새 동향 없으면 한 단계 하향, 72시간이면 평시(예정일 남으면 보류). `stage_reason` 한 줄(31장).

## 2. 회차 절차 (순서 고정)
1. `python3 work/dku/precheck.py`로 변동 확인. `changed:false`면 `--touch-checked-at`으로 **`status.json`의 확인 시각만** 갱신(`data-*.js`·`staff-*.enc.json`·`index.html`·`styles.css` 불변) → `python3 dku-student-briefing/check_data.py` 1회 → `status.json`만 커밋 → 끝.
2. 수집 결과는 `collect_filter.py`로 먼저 거른다. AI는 추린 결과만 읽는다(인스타 새 게시물·스토리, 에브리타임 글, 언론 기사).
3. `data-*.js`·`staff_current.json`·`everytime_current.json`을 통째로 열지 않는다. 수정은 `update_data.py --patch <json>` 항목 단위 패치(천안 `--campus cheonan`).
4. 공개 출처(인스타그램·언론) 먼저 → 업무 참고(에브리타임) 마지막. 업무 참고는 `decrypt_et.py --both`(죽전·천안 → `staff_current.json`·`staff_cheonan_current.json`) → 수정 → `encrypt_et.py --staff …`(+ `--campus cheonan --staff …`). 암호화는 gzip 뒤 AES-GCM(`"z":"gzip"`), **`staff-*.enc.json` 150KB 초과 시 검사 실패**(목표 100KB 이하).
   - 업무 참고 카드: 머리 → 3줄 요약(`brief3`) → 업무상 확인사항 → 확인된 사실(`facts_list`) → 날짜별 글 흐름(`daily_flow`) → 수집 범위·관련 글(`more` 최근 30건, 건수 `metrics.related`). 글 시각 목록은 `cum.buckets`(하루=시간별, 여러 날=날짜별, 끝=`metrics.related`).
   - `daily_flow`는 고쳐 쓰기, 이어 붙이기 금지 — 그날 줄의 `n`·`gist`만 고친다.
5. 검사: 자료만 바뀐 회차 → `python3 dku-student-briefing/check_data.py`(10초 이내, 실패 한 줄). `app.js`·`styles.css`·`index.html`·manifest·글꼴이 바뀐 회차 → `python3 dku-student-briefing/check_full.py`(시나리오 A~E·남색 바탕·PC 정렬·og:title·명조체 SHA-256, 약 1분). `--verbose`는 전체, 걸리면 고쳐 최대 3회 재점검, 그래도 걸리면 그 글만 이전 내용 유지(개인정보 즉시 내림).
6. **버전 분리**: `index.html`의 `styles.css?v=`·`app.js?v=`(코드 버전)는 코드가 바뀔 때만 올린다 — **자료 갱신 때는 `index.html`을 고치지 않는다.** 자료 파일(`data-*.js`·`staff-*.enc.json`) 주소에는 `status.json`의 `data_v`가 붙는다(`encrypt_et.py`·`update_data.py`가 올림; 따로면 `status_util.py --bump`). 명조체는 고정본 `assets/NotoSerifKR-v1.woff2?v=1` 그대로 — 재생성·`?v=` 갱신 금지.
7. 동기화·배포: `dku-student-briefing/`의 파일(`guide/`·`checks/` 포함, `work/dku/archive/`·비공개 캐시 금지)을 `work/dku-pages-repo/`로 동기화 → 커밋·push(회차당 1회) → Pages `built`·라이브 md5 확인 → 미니앱 → GoatCounter 2줄(아침만) → 사용 링크.
   - 미니앱: 자료만 바뀐 회차 `build_mini_bundle.py --data-only`, 코드가 바뀐 회차만 전체(`status.js`·`staff-*.enc.js` 포함, 80파일 상한).
- **1회 1커밋**: 커밋 전 검사 1회 통과 후 커밋. 변동 없는 회차는 `status.json`(확인 시각)만 바뀌고 `data_v` 유지.

## 3. 출처 표기
- 실제 출처만: `인스타그램` · `인스타그램 스토리` · `에브리타임` · `언론 보도`. 탭 이름을 출처로 쓰지 않는다. 공개 탭에 에브리타임 내용을 넣지 않는다.

## 4. 공개/잠금·시각
- 공개 3탭은 `data-jukjeon.js`(천안 `data-cheonan.js`) 평문. 특별 보고·업무 참고·규정 판정·카톡 재료는 암호문 `staff-{campus}.enc.json`만(`data-*.js`에는 `staff_enc_url` 포인터, 잠금 해제 때만 불러옴).
- **확인 시각·자료 버전은 `status.json` 한 파일**(캠퍼스별 `updated`·`updated_ig`·`updated_press`·`updated_et`·`updated_special`·`checked_at`·`last_check`·`status_asof` + `data_v`, 시각만 — 업무용 숫자·내용 금지). `data-*.js`·staff meta에 시각을 되돌려 넣지 않는다.
- 공개 `data-*.js` 평문에 `everytime`·`rule_*`·특별 보고·스토리 원문·내부 키워드 금지. 만료(24시간) 스토리는 공개 파일에서 빼 `work/dku/archive/stories-archive-{campus}.json`에 보관하고 화면엔 활성 스토리만.
- 비공개 보관은 저장소 밖 `work/dku/archive/`에만. 내부 모니터링 키워드·OCR 캐시도 `work/dku/` 비공개.

## 4-1. 캠퍼스(죽전·천안)
- 기본 죽전(`?c=cheonan`이면 천안). `⇄` 전환 — 주소·테마·머리말 제목만 바뀌고 탭·잠금 유지(마지막 선택 미저장). 링크·창 이름은 `단국 학생자치 브리핑` 고정(33장).
- 자료는 캠퍼스별: 공개 `data-jukjeon.js`/`data-cheonan.js`, 잠금 `staff-jukjeon.enc.json`/`staff-cheonan.enc.json`(같은 비밀번호·salt, 파일별 iv — 한 번 잠금 해제로 둘 다). 선택 캠퍼스 공개 자료만 받는다.
- 천안: 계정 17개(활성 15·휴면 2). `staff-cheonan.enc.json`에 `everytime`(자유게시판 1~4면·HOT·키워드)과 `taekhae`(`joint:true`·`et_keys`). 공개 평문 금지.
- 천안 색은 샌드 골드(`--panel #a68d5e`·`--panel-dark #8a744c`·`--blue #7a6440`), 주의 #5e4d2c·관심 #f5eee2. **천안 남색 바탕 금지**(전환 버튼 글자·테두리만), 샌드 위 작은 글씨 흰색·600.
- 천안 갱신: 정기 갱신에 천안 활성 15개 계정·에브리타임도 확인. `meta.soon_eta`는 실제 예약 작업이 있을 때만(30분 지나면 숨김).

## 5. 규정 수치·재학생 수
- 인원이 나오면 항상 재학생 대비 비율(소수점 첫째 자리): `980명(죽전 학부 재학생의 약 8.4%)`. 공동 사안 합산 인원은 양 캠퍼스 분모(`3,232명(양 캠퍼스 학부 재학생의 약 14.5%)`).
- 기준값 `enrollment`: ① 학생팀 확인값 ② 총학생회 공표 정회원(20,334명) ③ 2026.4.1 공시(죽전 11,649·천안 10,584). `rule_facts.json`·`data-*.js`의 `enrollment`가 같아야 한다.
- 조문 번호·핵심 수치는 `rule_facts.json` 기준. 새 조문은 원문 확인 뒤 조문표에 먼저 등록.

## 6. 특별 보고는 바뀐 사안만
- 개요(`overview`)는 신문 기사형 3단 `{head, lead, body, updated_at}`으로만 쓴다(제목 30자 이내·첫 문장 90자 안팎·본문 2문장 이내, 30장). 바꿀 때는 기존 개요를 `prev_overview`로 옮긴다.
- 변동 없는 사안의 `report`는 다시 쓰지 않는다. 확인 시각과 `'변동 없음'` 상태만(status.json·`status_change`). 숫자만 바뀌면 그 숫자와 비율만 패치. 새 사실이 확인된 사안만 해당 부분을 다시 쓴다.

## 7. 캡처·알림
- 캡처는 `app.js`·`styles.css`·`index.html`이 바뀐 회차에만, 폭 2개(412·1440).
- 긴급·갱신 실패·같은 글 2일 연속 검사 실패·연속 2회 이상 미반영은 3줄 이내 알림. 정상·`변동 없음` 생략.
- **누락 복구**: 회차 시작 시 직전 배포 시각을 확인해 연속 2회 이상 미반영이면 밀린 회차 즉시 보충·배포·알림.
