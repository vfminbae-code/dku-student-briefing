# -*- coding: utf-8 -*-
"""15장 전일 대비 변동 분류 · 신규 배지 검증 — 장별 검사 파일(2026-12-25 4차 최적화).

common.py 의 이름 공간에서 실행됩니다(공통 함수·자료 읽기는 common.py).
구획(# @@SEG)은 원래 실행 순서를 지키기 위한 것이며 common.SEGMENT_ORDER 가 차례로 실행합니다.
실행 입구: check_data.py(자료 검사) · check_full.py(자료+화면·코드).
"""

# @@SEG 1

STATUSES = ('신규', '추가 동향', '변동 없음', '종결', '확인 보류', '최초 확인')
def sp_new(t):
    """직전 정상 보고 스냅샷과 비교한 결과(status_change)를 우선 쓴다. 없으면 날짜로 추정."""
    if t.get('closed'):
        return '종결'
    if t.get('status_change') in STATUSES:
        return t['status_change']
    b = (REFD - datetime.timedelta(days=1)).isoformat()
    first = t.get('first') or ''
    up = max([t.get('last') or ''] + [x.get('date') or '' for x in pr_hit(t)] + [first])
    return '신규' if first >= b else ('추가 동향' if up >= b else '변동 없음')

def sp_status_label(t):
    """화면·복사 문구의 공식 변동 딱지(app.js spStatLabel과 같은 규칙, 2026-12-20): '공식 변동 없음'·'공식 추가 동향'."""
    st = '종결' if t.get('closed') else sp_new(t)
    return {'변동 없음': '공식 변동 없음', '추가 동향': '공식 추가 동향'}.get(st, st)
