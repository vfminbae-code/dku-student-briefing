# -*- coding: utf-8 -*-
"""14장 자료 수집 상태와 기준시각 — status.json·source_status·collection_status — 장별 검사 파일(2026-12-25 4차 최적화).

common.py 의 이름 공간에서 실행됩니다(공통 함수·자료 읽기는 common.py).
구획(# @@SEG)은 원래 실행 순서를 지키기 위한 것이며 common.SEGMENT_ORDER 가 차례로 실행합니다.
실행 입구: check_data.py(자료 검사) · check_full.py(자료+화면·코드).
"""

# @@SEG 1

# ── 수집 상태·기준시각·변동 분류 (2·3·4번) ─────────────────
CS = o.get('meta', {}).get('collection_status')
if not isinstance(CS, dict):
    out.append('meta.collection_status 없음 — 계정별 실제 수집 상태를 기록할 것')
else:
    for k in ('checked_at', 'total', 'verified', 'partial', 'failed', 'has_log'):
        if k not in CS:
            out.append(f'meta.collection_status.{k} 없음')
    tot = CS.get('total')
    if tot != len(o.get('meta', {}).get('accounts', [])):
        out.append(f'meta.collection_status.total {tot} — 등록 계정 {len(o.get("meta", {}).get("accounts", []))}개와 불일치')
    n = sum(int(CS.get(k) or 0) for k in ('verified', 'partial', 'failed'))
    if CS.get('has_log'):
        if n != tot:
            out.append(f'meta.collection_status 확인 합계 {n} — 전체 {tot}개와 불일치')
        acc = CS.get('accounts') or {}
        if len(acc) != tot:
            out.append(f'meta.collection_status.accounts {len(acc)}개 — 전체 {tot}개 기록 필요')
        for h, a in list(acc.items()):
            if (a or {}).get('status') not in ('verified', 'partial', 'failed'):
                out.append(f'meta.collection_status.accounts.{h}.status 값 오류')
    else:
        if n:
            out.append('meta.collection_status: has_log=false인데 확인 건수를 기록함 — 임의 숫자를 만들지 말 것')
        if not CS.get('note'):
            out.append('meta.collection_status: has_log=false이면 확인 기록 없음 사유(note)를 남길 것')

SRC_T = ('updated_ig', 'updated_press', 'updated_special')
for k in SRC_T:
    v = str(o.get('meta', {}).get(k) or '')
    if not re.match(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}$', v):
        out.append(f'meta.{k} 없거나 형식 오류("{v}") — 자료별 최종 확인 시각(KST)을 분리 기록할 것')
if (isinstance(o_pub.get('staff_enc'), dict) or isinstance(o_pub.get('et_enc'), dict)) and not re.match(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}$', str(o.get('meta', {}).get('updated_et') or '')):
    out.append('meta.updated_et 없음 — 내부 참고 최종 확인 시각을 기록할 것')
# 2026-12-18 밤 13차: 언론 보도 갱신 시각은 meta.updated_press 한 곳에만 둔다(meta.press.updated 금지).
if isinstance(o.get('meta', {}).get('press'), dict) and 'updated' in o['meta']['press']:
    out.append('meta.press.updated 남아 있음 — 언론 보도 갱신 시각은 meta.updated_press 한 곳에만 기록할 것')
RD = str(o.get('meta', {}).get('report_date') or '')
if not re.match(r'^\d{4}-\d{2}-\d{2}$', RD):
    out.append('meta.report_date 없음 — 보고서 작성일(오늘 요약·카톡 기준일)을 기록할 것')

# @@SEG 2
_VAC = o.get('meta', {}).get('vacation')
if _VAC is not None:
    if not isinstance(_VAC, dict):
        out.append('meta.vacation 형식 오류 — {from,to,weekday,weekend} 객체')
    else:
        for _k in ('weekday', 'weekend'):
            _a = _VAC.get(_k)
            if not isinstance(_a, list) or not _a or any(not re.match(r'^([01]?\d|2[0-3]):[0-5]\d$', str(t)) for t in _a):
                out.append(f'meta.vacation.{_k} 오류 — HH:MM 시각 목록(예 ["09:10","22:40"])')

# @@SEG 3


# ── 2026-12-25 3차 최적화: 암호문 크기 상한(150KB) · status.json · 자료 버전 검사 ──
STAFF_ENC_MAX = 150 * 1024


def check_staff_size():
    errs = []
    for fn in ('staff-jukjeon.enc.json', 'staff-cheonan.enc.json'):
        p = os.path.join(HERE, fn)
        if not os.path.exists(p):
            continue
        sz = os.path.getsize(p)
        if sz > STAFF_ENC_MAX:
            errs.append(f'{fn}: {sz:,}B — 150KB 초과(staff-*.enc.json은 gzip 뒤 150KB 이하여야 함: more 최근 30건·cum.buckets·보관 정리)')
        elif fn == 'staff-jukjeon.enc.json' and sz > 100 * 1024:
            _WARNS.append(f'{fn}: {sz:,}B — 목표 100KB 초과(150KB 상한 이내이지만 다이어트 필요)')
    return errs


def check_status_file():
    errs = []
    if not isinstance(STATUS, dict):
        return errs   # 위에서 이미 실패를 기록
    if STATUS.get('v') != 1:
        errs.append(f"status.json: v(1) 없음 — {STATUS.get('v')!r}")
    if not re.match(r'^\d{12}$', str(STATUS.get('data_v') or '')):
        errs.append(f"status.json: data_v(YYYYMMDDHHMM) 없음/형식 오류 — {STATUS.get('data_v')!r}")
    for _cp in ('jukjeon', 'cheonan'):
        _c = (STATUS.get('campus') or {}).get(_cp)
        if not isinstance(_c, dict):
            errs.append(f'status.json: campus.{_cp} 없음 — 캠퍼스별 확인 시각을 둘 것')
            continue
        for _k in ('updated', 'updated_ig', 'updated_press', 'updated_et', 'updated_special', 'checked_at', 'status_asof'):
            if not re.match(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}$', str(_c.get(_k) or '')):
                errs.append(f'status.json: campus.{_cp}.{_k} 없음/형식 오류 — {_c.get(_k)!r}')
        _lc = _c.get('last_check') or {}
        for _k in ('instagram', 'press', 'everytime'):
            if not re.match(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}$', str(_lc.get(_k) or '')):
                errs.append(f'status.json: campus.{_cp}.last_check.{_k} 없음/형식 오류 — {_lc.get(_k)!r}')
        for _k in _c:
            if _k not in ('updated', 'updated_ig', 'updated_press', 'updated_et', 'updated_special', 'checked_at', 'last_check', 'status_asof'):
                errs.append(f'status.json: campus.{_cp}에 알 수 없는 항목 "{_k}" — 공개해도 되는 시각만 둘 것(업무용 숫자·내용 금지)')
    # 확인 시각은 data-*.js·staff meta에 남아 있지 않아야 한다(옮겨졌는지)
    for _fn in ('data-jukjeon.js', 'data-cheonan.js'):
        _p = os.path.join(HERE, _fn)
        if not os.path.exists(_p):
            continue
        try:
            _tx = open(_p, encoding='utf-8').read()
            _dd = json.loads(_tx[_tx.index('{'):_tx.rindex('}') + 1])
            _mm = _dd.get('meta') or {}
            for _k in ('updated', 'updated_ig', 'updated_press'):
                if _k in _mm:
                    errs.append(f'{_fn}: meta.{_k}가 공개 자료에 남아 있음 — 확인 시각은 status.json으로 옮길 것')
            if isinstance(_mm.get('collection_status'), dict) and 'checked_at' in _mm['collection_status']:
                errs.append(f'{_fn}: meta.collection_status.checked_at이 남아 있음 — status.json으로 옮길 것')
            for _src in ('instagram', 'press'):
                if isinstance((_mm.get('source_status') or {}).get(_src), dict) and 'last_check' in _mm['source_status'][_src]:
                    errs.append(f'{_fn}: meta.source_status.{_src}.last_check가 남아 있음 — status.json으로 옮길 것')
            if _fn == 'data-jukjeon.js' and _mm.get('report_date') and not re.match(r'^\d{4}-\d{2}-\d{2}$', str(_mm.get('report_date'))):
                errs.append('data-jukjeon.js: meta.report_date 형식 오류')
        except Exception as _exc:  # noqa: BLE001
            errs.append(f'{_fn}: status 분리 검사 중 읽기 실패 — {_exc}')
    # status.json에는 시각·버전·캠퍼스 구조만(숫자 내용 없음) — 값은 시각 문자열과 v·data_v뿐이어야 한다
    _ints = [v for v in _walk_vals(STATUS) if isinstance(v, bool) or isinstance(v, (int, float)) and v != 1]
    if _ints:
        errs.append(f'status.json: 시각이 아닌 값 {_ints[:4]} — 공개해도 되는 시각만 둘 것(업무용 숫자·내용 금지)')
    return errs


def _walk_vals(x):
    if isinstance(x, dict):
        for _k, _v in x.items():
            if _k == 'v':
                continue
            yield from _walk_vals(_v)
    elif isinstance(x, list):
        for _v in x:
            yield from _walk_vals(_v)
    else:
        yield x
