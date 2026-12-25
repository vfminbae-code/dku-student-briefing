# 죽전 학생자치 브리핑 운영 런북 (매 회차 먼저 읽는 요약)

> 세부 규칙은 `WRITING-GUIDE.md`의 장 목차에서 해당 장 `guide/XX-….md` 하나만 펼쳐 읽는다(예: 28 특별보고, 24 업무 참고, 27 잠금, 31 단계, 33 캠퍼스). `CHANGELOG.md`는 읽지 않는다.

## 1. 실행 유형·시각 (KST)
- 정기: 평일 07:10·16:40·22:40, 주말·공휴일 09:10·22:40, 매일 23:30 심야(7대 중대 사안만 갱신), 07:05 야간 알림.
  - 아침(평일 07:10·휴일 09:10): 인스타 50개+언론·유튜브+특별 보고+업무 참고 + **신설 발굴·GoatCounter 하루 1회**.
  - 오후(16:40): 위와 같되 신설 발굴·GoatCounter 생략.
  - 저녁(22:40)·심야(23:30): 주요 13개+언론·유튜브(+업무 참고). GoatCounter 생략.
- 빠른 점검: 2시간 간격(01·03·07·09·11·13·15·17·19·21·23시), `주의` 이상일 때만(천안 포함). 사용량 절약(`usage_saver`)이면 정기 갱신만 확인.
- 단계 4종(평시·관심·주의·긴급), 주기 평시 정기·관심 3시간·주의 2시간·긴급 1시간. 24시간 새 동향 없으면 한 단계 하향, 72시간이면 평시(예정 날짜 남으면 보류). 바꾸면 `stage_reason` 한 줄(31장).

## 2. 회차 절차 (순서 고정)
1. `python3 work/dku/precheck.py`로 변동 확인. `changed:false`면 `--touch-checked-at`으로 확인 시각만 갱신하고 `check_writing.py --data` 1회·커밋 1회 후 끝낸다.
2. 수집 결과는 `collect_filter.py`로 먼저 거른다. AI는 추린 결과만 읽는다(인스타 새 게시물·스토리, 에브리타임 제목+앞 100자+공감·댓글, 언론 새 기사).
3. `data-jukjeon.js`·`staff_current.json`·`everytime_current.json`을 통째로 열지 않는다. 수정은 `update_data.py --patch <json>` 항목 단위 패치(천안 `--campus cheonan`).
4. 공개 출처(인스타그램·언론) 먼저 → 업무 참고(에브리타임) 마지막. 업무 참고는 `decrypt_et.py`(→ `staff_current.json` 복호화) → 수정 → `encrypt_et.py --staff work/dku/staff_current.json`(또는 `--everytime work/dku/everytime_current.json`).
   - 업무 참고 카드 순서: 머리 → 3줄 요약(`brief3`) → 업무상 확인사항 → 확인된 사실(`facts_list`) → 날짜별 글 흐름(`daily_flow`) → 수집 범위·관련 글.
   - 날짜별 흐름은 고쳐 쓰기, 이어 붙이기 금지 — `daily_flow` 그날 줄의 `n`·`gist`만 고치고 누적 문단에 ` · … 추가`를 덧붙이지 않는다.
5. 검사: 자료만 바뀐 회차는 `python3 dku-student-briefing/check_writing.py --data`, `app.js`·`styles.css`·`index.html`이 바뀐 회차만 전체 `python3 dku-student-briefing/check_writing.py`. 실패·경고는 `FAIL [장] … → 고치는 법: …` 한 줄, 전체는 `--verbose`. 걸리면 고쳐 최대 3회 재점검, 그래도 걸리면 그 글만 이전 내용 유지(개인정보는 즉시 내림).
6. `index.html`의 `?v=YYYYMMDDHHMM`(styles·app 2곳)과 `styles.css` 1행 글꼴 `?v=` 갱신(자료 `data-{campus}.js`는 app.js의 같은 `?v=`). 새 글에 서브셋 폰트에 없는 글자가 있으면 `python3 work/build_font_subset.py`.
7. 동기화·배포: `dku-student-briefing/`의 파일(`guide/` 포함, `work/dku/archive/`·비공개 캐시 복사 금지)을 `work/dku-pages-repo/`로 동기화 → 커밋·push(회차당 1회) → Pages `built`·라이브 md5 확인 → 미니앱 → GoatCounter 2줄(아침 회차만) → 사용 링크.
   - 미니앱: 자료만 바뀐 회차는 `python3 work/dku/build_mini_bundle.py --data-only`, 코드(index.html·styles.css)가 바뀐 회차만 전체. 미니앱은 json을 못 받아 암호문을 `staff-{campus}.enc.js`로 넣는다(80파일 상한: 이미지 74+코드·자료·암호문 6, 넘는 이미지는 `mini_bundle_skip.txt`).
- **1회 1커밋**: 커밋 전 검사 1회 통과 후 커밋한다.

## 3. 출처 표기
- 실제 출처만 쓴다: `인스타그램` · `인스타그램 스토리` · `에브리타임` · `언론 보도`.
- 탭 이름(`자치 소식`·`업무 참고` 등)을 출처로 쓰지 않는다. 공개 탭에 에브리타임 내용을 넣지 않는다.

## 4. 공개/잠금 구분
- 공개 3탭(자치 소식·일정·언론 보도)은 `data-jukjeon.js`(천안은 `data-cheonan.js`) 평문. 관계자 잠금 5탭의 특별 보고·업무 참고·규정 판정·카카오톡 재료는 암호문 `staff-{campus}.enc.json` 안에만 둔다(`data-*.js`에는 `staff_enc_url` 포인터만, 잠금 해제 때만 불러온다).
- 공개 `data-jukjeon.js`·`data-cheonan.js` 평문에 `everytime`·`rule_*`·특별 보고·스토리 원문(`story_quote`)·내부 전용 키워드·규정 판정 평문 금지.
- 비공개 보관 파일은 저장소 밖 `work/dku/archive/`에만 둔다. 내부 모니터링 키워드·OCR 캐시(`img_ocr_cache.json`·`ocr_resized/`·`ocr_models/`)도 `work/dku/` 비공개로만.

## 4-1. 캠퍼스(죽전·천안)
- 기본 죽전(`?c=cheonan`이면 천안). 오른쪽 아래 `⇄`로 전환 — 주소·테마(`data-campus`)·제목만 바뀌고 탭·잠금 상태는 유지, 마지막 선택 저장 안 함.
- 자료는 캠퍼스별: 공개 `data-jukjeon.js`/`data-cheonan.js`, 잠금 `staff-jukjeon.enc.json`/`staff-cheonan.enc.json`. 두 암호문은 같은 비밀번호·같은 salt·파일별 iv라 한 번 잠금 해제로 둘 다 풀린다(공개 방문자 업무용 파일 요청 0건). 선택 캠퍼스 공개 자료만 받고, 스크립트는 `--campus jukjeon|cheonan`.
- 천안은 `data-cheonan.js`/`staff-cheonan.enc.json` 분리 구조. 자료 0건 탭은 빈 달력·필터·검색창 없이 안내 상자 하나만.
- 천안 3단계(2026-12-25): 계정 17개(활성 15·휴면 2) 수집 — 게시물 73·일정 42. `staff-cheonan.enc.json`에 `everytime`(자유게시판 1~4면·HOT·키워드, 2개 사안)과 `taekhae`(`joint:true`·`et_keys`)를 둔다. 공개 `data-cheonan.js` 평문 금지.
- **천안 갱신 포함**: 정기 갱신에 천안 활성 15개 계정 피드·공지성 스토리와 천안캠 에브리타임(자유게시판·HOT·키워드)도 항상 확인하고, 천안에 `주의` 이상 사안이 있으면 빠른 점검에도 넣는다. 변동이 없으면 `updated`·`updated_ig`·`updated_press`·`checked_at`·`last_check`·`status_asof`만 현재 시각으로 갱신한다.
- `meta.soon_eta`는 실제 예약 작업이 있을 때만, 30분 지나면 화면에서 시각을 숨긴다.
- 천안 색은 샌드 골드(`--panel #a68d5e`·`--panel-dark #8a744c`·`--blue #7a6440`, 작은 강조 #1f2430), 주의 #5e4d2c·관심 #f5eee2. **천안 화면 남색 바탕 금지**(전환 버튼 #14284f 글자·테두리만 허용), 샌드 위 작은 글씨 흰색·600.

## 5. 규정 수치·재학생 수
- 인원이 나오면 항상 재학생 대비 비율(소수점 첫째 자리)을 함께 쓴다: `980명(죽전 학부 재학생의 약 8.4%)`.
- 기준값 `enrollment` 우선순위: ① 학생팀 확인값(`meta.enrollment.staff`) ② 총학생회 공표 정회원 수(12.22 양캠 20,334명) ③ 2026.4.1 공시값(죽전 11,649명·천안 10,584명). `rule_facts.json`·`data-jukjeon.js`·`data-cheonan.js`의 `enrollment`가 같아야 한다.
- 조문 번호·핵심 수치는 `dku-student-briefing/rule_facts.json` 조문표 기준. 새 조문은 원문을 확인해 조문표에 먼저 등록한다.

## 6. 특별 보고는 바뀐 사안만
- 변동 없는 사안의 `report`(개요·판단·근거)는 다시 쓰지 않는다. 확인 시각과 `'변동 없음'` 상태만 갱신한다.
- 숫자만 바뀐 경우(참여 인원 등)는 그 숫자와 재학생 대비 비율만 `update_data.py` 패치로 고친다.
- 새 사실이 확인된 사안만 해당 부분을 다시 쓰고, 전체 보고서를 새로 쓰지 않는다.

## 7. 캡처 검사
- 자료만 바뀐 회차는 캡처하지 않는다.
- `app.js`·`styles.css`·`index.html`이 바뀐 회차에만 캡처하고, 폭 2개(412·1440)만 찍는다.

## 8. 알림·누락 복구
- 긴급·갱신 실패·같은 글 2일 연속 검사 실패·연속 2회 이상 미반영은 3줄 이내 알림. 정상·`변동 없음`은 생략.
- **누락 복구**: 회차 시작 시 직전 배포 시각을 확인해 **연속 2회 이상 미반영**이면 밀린 회차를 즉시 보충·배포하고 알린다.
