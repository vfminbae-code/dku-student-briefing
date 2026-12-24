## 26. 업무 참고와 공개 탭 대조·동기화 (2026-12-20 추가)

1. **대조 의무.** 업무 참고(`everytime`)를 작성·갱신할 때는 같은 시점의 자치 소식(`posts`)·일정(`ev`)·특별 보고(`meta.special`)·언론 보도(`meta.press`)를 반드시 함께 대조한다. 공개 출처에 학생회 공식 게시물이 있는데 업무 참고에 `공식 소집 공지 없음`·`공식 … 미확인`처럼 적으면 서로 어긋난다.
2. **갱신 순서.** 정기 업데이트(`scheduled-actions/📋-죽전-학생자치-브리핑-업데이트/action.md`)는 인스타그램·언론(공개 출처)을 먼저 갱신하고, 업무 참고(에브리타임)를 마지막에 갱신한다. 앞선 공개 출처 결과를 보고 업무 참고의 공식 자료 줄·확인사항·확산 현황을 맞춘다.
3. **공식 자료 한 줄 + `post_id`.** 사안과 관련된 공식 자료가 있으면 `situation`의 `확인된 사실` 항목 `text`에 한 줄(공백 포함 54자 이내)로 적고 출처 날짜·시각을 괄호로 붙인다. 예: `{"label": "확인된 사실", "text": "공식 공지: …(자치 소식 12.19. 23:14)", "post_id": "<자치 소식 게시물 id>"}`. `post_id`는 `data.js` `posts`의 `id`와 같아야 한다(`check_writing.py`가 없는 id를 막는다). 화면은 `post_id`가 있는 항목의 내용을 링크(`.et-sit-link`)로 표시하고, 누르면 `#p-…` 주소로 이동해 자치 소식 탭과 해당 게시물 상세 모달(`open(post)`)이 열린다.
4. **확인사항·확산 현황·요약 동기화.** 공식 자료가 확인되면 `confirm`의 낡은 문구(예: 공식 소집 공지 여부)를 공식 자료에 맞게(예: 총의조사 결과·조건부 총회 소집 절차 진행 여부) 고치고, `spread`에도 공식 게시물의 시각·명의·핵심 수치를 적는다. `summary_by_period`·`summary`는 40자 이내·숫자 금지·보고 문체 규칙을 지키면서 공식 자료와 어긋난 표현을 고친다.
5. **반대 방향 금지.** 자치 소식·특별 보고·일정·언론 보도 등 공개 탭에는 업무 참고(에브리타임) 내용을 절대 넣지 않는다. 특별 보고 문구를 고칠 때도 공개 출처(인스타그램·언론)에서 확인한 사실만 쓴다.
6. **인스타 갱신 시 즉시 동기화.** 인스타그램 갱신에서 업무 참고 사안과 관련된 새 공식 게시물이 확인되면 다음 에브리타임 점검을 기다리지 말고, 업무 참고의 해당 사안 `situation`·`confirm`·`spread`(과 필요하면 `summary_by_period`·`summary`)만 바로 고쳐 `work/dku/everytime_current.json`에 반영하고 `python3 work/dku/encrypt_et.py`로 다시 암호화한다. 이때 `collected_at`(기준 시각)을 갱신 시각으로 바꾸고 `meta.source_status.everytime.collected_at`도 같은 값으로 맞춘다. 실제 에브리타임 점검 값인 `meta.updated_et`·`last_check`·`checked_count`·`new_related_posts`·`new_posts`는 건드리지 않는다.
7. **자동 검사(`check_writing.py`).** 업무 참고 사안의 제목·`gist`·`situation`·`confirm`·`spread`에 `공식 … 미확인`·`공식 … 없음` 문구가 있는데 `data.js posts`의 학생회 공식 계정(`dku_loud`·`dku_cheongui`·`dku_weave`·`dku_union_student`) 게시물 가운데 같은 주제 키워드(`총의조사`·`총회`·`소집`·`시국선언`·`탄핵`·`대법원장`·`집회`·`서명운동` 등)가 제목·요약·이미지·사실표에 든 글이 있으면 exit 1. `situation` 항목의 `post_id`가 `posts`에 없어도 exit 1.

