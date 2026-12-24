# 죽전 학생자치 브리핑 운영 런북 (매 회차 먼저 읽는 요약)

> 세부 규칙은 화면·구조·판정 기준을 바꿀 때만 `WRITING-GUIDE.md`의 해당 장을 펼쳐 읽는다(맨 위 장 목차). 날짜별 변경 기록은 `CHANGELOG.md`(일상 회차에는 읽지 않음).

## 1. 실행 유형·시각 (KST)
- 정기 갱신: 평일 07:10·16:40·22:40, 주말·공휴일 09:10·22:40, 매일 23:30 심야(주요 13개+주요 언론, 7대 중대 사안일 때만 갱신), 07:05 야간 알림.
  - 아침·오후 전체(07:10·09:10·16:40): 인스타 50개 전체+언론·유튜브+특별 보고+업무 참고, 신설 계정 발굴.
  - 저녁 경량(22:40)·심야(23:30): 주요 13개 계정 + 언론·유튜브(+업무 참고)만.
- 빠른 점검: 2시간 간격(01·03·07·09·11·13·15·17·19·21·23시), `주의` 이상일 때만. 사용량 절약(`usage_saver`)이면 정기 갱신만 확인.
- 단계 4종(평시·관심·주의·긴급)과 확인 주기(평시 정기 / 관심 3시간 / 주의 2시간 / 긴급 1시간). 24시간 새 동향 없으면 한 단계 하향, 72시간이면 평시(예정 날짜 남으면 보류). 단계를 바꾸면 `stage_reason` 한 줄을 남긴다(31장).

## 2. 회차 절차 (순서 고정)
1. `python3 work/dku/precheck.py`로 변동 확인. `changed:false`면 `--touch-checked-at`으로 확인 시각만 갱신하고 검사 1회·커밋 1회 후 끝낸다.
2. 수집 결과는 `python3 work/dku/collect_filter.py`로 먼저 거른다. AI는 추린 결과만 읽는다(인스타 새 게시물·스토리, 에브리타임 제목+앞 100자+공감·댓글, 언론 새 기사).
3. `data.js`·`staff_current.json`·`everytime_current.json`을 통째로 열지 않는다. 수정은 `python3 work/dku/update_data.py --patch <json>`으로 항목 단위 패치.
4. 공개 출처(인스타그램·언론) 먼저 → 업무 참고(에브리타임) 마지막. 업무 참고는 `python3 work/dku/decrypt_et.py` → 수정 → `python3 work/dku/encrypt_et.py --staff work/dku/staff_current.json`(또는 `--everytime work/dku/everytime_current.json`).
5. `python3 dku-student-briefing/check_writing.py` 1회 실행(실패 항목만 한 줄씩 출력, 전체는 `--verbose`). 걸리면 고쳐 최대 3회 재점검, 그래도 걸리면 그 글만 이전 내용 유지(개인정보는 즉시 내림).
6. `index.html`의 `?v=YYYYMMDDHHMM` 갱신. 새 글에 서브셋 폰트에 없는 글자가 있으면 `python3 work/build_font_subset.py`.
7. `work/dku-pages-repo/` 동기화 → 커밋·push(회차당 1회) → Pages `built`·라이브 `data.js` md5 확인 → `python3 work/dku/build_mini_bundle.py` → `mini-app update`(80파일 이하) → GoatCounter 2줄 → 사용 링크.
- **같은 회차에 두 번 커밋하지 않는다.** 커밋 전에 검사를 한 번 돌려 고친 뒤 한 번만 커밋한다.

## 3. 출처 표기
- 실제 출처만 쓴다: `인스타그램` · `인스타그램 스토리` · `에브리타임` · `언론 보도`.
- 탭 이름(`자치 소식`·`업무 참고` 등)을 출처로 쓰지 않는다. 공개 탭에 에브리타임 내용을 넣지 않는다.

## 4. 공개/잠금 구분
- 공개 3탭(자치 소식·일정·언론 보도)은 `data.js` 평문. 관계자 잠금 5탭의 특별 보고·업무 참고·규정 판정·카카오톡 재료는 `staff_enc` 안에만.
- 공개 `data.js` 평문에 `everytime`·`rule_*`·특별 보고·스토리 원문(`story_quote`)·내부 전용 키워드·규정 판정 평문 금지.
- 비공개 보관 파일은 저장소 밖 `work/dku/archive/`에만 둔다. 내부 전용 모니터링 키워드는 `work/dku/` 비공개 설정에만 둔다.

## 5. 규정 수치·재학생 수
- 인원이 나오면 항상 재학생 대비 비율(소수점 첫째 자리)을 함께 쓴다: `980명(죽전 학부 재학생의 약 8.4%)`.
- 기준값 `enrollment`: ① 학생팀 확인값(`meta.enrollment.staff`) 우선, 없으면 ② 2026.4.1 공시값(죽전 학부 11,649명). `rule_facts.json`의 `enrollment`와 `data.js`가 같은 값이어야 한다.
- 조문 번호·핵심 수치는 `dku-student-briefing/rule_facts.json` 조문표 기준. 새 조문은 원문을 확인해 조문표에 먼저 등록한다.

## 6. 화면 캡처 검사 규칙
- 자료만 바뀐 회차에는 캡처를 하지 않는다.
- `app.js`·`styles.css`·`index.html`이 바뀐 회차에만 캡처하고, 폭 2개(412·1440)만 찍는다.

## 7. 알림
- 긴급 사안·갱신 실패·같은 글이 이틀 연속 검사에 걸린 경우에만 3줄 이내로 알린다. 정상 갱신·`변동 없음`은 알리지 않는다.
