# -*- coding: utf-8 -*-
"""30장 특별 보고 개요 — 신문 기사형(제목·첫 문장·본문) — 장별 검사 파일(2026-12-25 4차 최적화).

common.py 의 이름 공간에서 실행됩니다(공통 함수·자료 읽기는 common.py).
구획(# @@SEG)은 원래 실행 순서를 지키기 위한 것이며 common.SEGMENT_ORDER 가 차례로 실행합니다.
실행 입구: check_data.py(자료 검사) · check_full.py(자료+화면·코드).
"""

# @@SEG 1
# ── 2026-12-25 신문 기사형 '개요'(제목·첫 문장·본문, #14857) ──
OVERVIEW_GUIDE_RULES = (
    '개요 쓰는 규칙',
    '신문 기사형',
    '`overview = { head, lead, body, updated_at }`',
    '공백 포함 30자 이내',
    '90자 안팎',
    '2문장 이내',
    '결과 먼저, 경과는 뒤에',
    '분 단위 시각·중간 집계 금지',
    'HH:MM 숫자명',
    '숫자·시각은 공식 게시물 우선',
    '다시 쓰기 규칙',
    '덧붙이지 말고 전체 다시 쓰기',
    '시각·조회수만 변경 시 수정 금지',
    'prev_overview',
    '이전 개요(갱신 시각)',
    '`개요: 제목 — 첫 문장`',
)

# @@SEG 2
def sp_overview_parts(t):
    """사안 개요(overview) 신문 기사형(#14857): t.overview(또는 report.overview) → {head, lead, body, updated_at}.
    예전 문자열 overview는 body로 읽는다(호환). 없으면 None."""
    if not isinstance(t, dict):
        return None
    v = t.get('overview')
    if v is None and isinstance(t.get('report'), dict):
        v = t['report'].get('overview')
    if not v:
        return None
    if isinstance(v, str):
        b = v.strip()
        return {'head': '', 'lead': '', 'body': b, 'updated_at': ''} if b else None
    if not isinstance(v, dict):
        return None
    d = {k: str(v.get(k) or '').strip() for k in ('head', 'lead', 'body')}
    d['updated_at'] = str(v.get('updated_at') or v.get('at') or '').strip()
    return d if (d['head'] or d['lead'] or d['body']) else None

def sp_overview_text(t):
    """사안 개요(overview) 글 전체: 신문 기사형 {head, lead, body}는 셋을 공백으로 이어 붙이고, 옛 문자열·{text}도 읽는다."""
    if not isinstance(t, dict):
        return ''
    v = t.get('overview')
    if v is None and isinstance(t.get('report'), dict):
        v = t['report'].get('overview')
    if isinstance(v, dict):
        if any(k in v for k in ('head', 'lead', 'body')):
            return ' '.join(str(v.get(k) or '').strip() for k in ('head', 'lead', 'body') if str(v.get(k) or '').strip())
        v = v.get('text')
    return str(v or '').strip()

def sp_overview_sents(s):
    """개요 문장 나누기(문장 끝 마침표를 남김). 날짜(12.10.)는 문장 경계로 보지 않는다."""
    t = str(s or '').strip()
    if not t:
        return []
    out, st = [], 0
    for i, c in enumerate(t):
        pv = t[i - 1] if i > 0 else ''
        nx = t[i + 1] if i + 1 < len(t) else ''
        bd = (c == '.' and bool(re.search(r'[다음함임됨)\]]', pv))) or (c in '?!' and i > 0)
        if bd and (nx == '' or nx.isspace()):
            out.append(t[st:i + 1].strip())
            st = i + 1
    tail = t[st:].strip()
    if tail:
        out.append(tail)
    return [x for x in out if x]

OVERVIEW_HEAD_MAX = 30          # #14857 제목(head) 공백 포함 30자 이내
OVERVIEW_BODY_MAX_SENTS = 2     # 본문(body) 2문장 이내
OV_MID_AGG_RE = re.compile(r'\d{1,2}:\d{2}\s*(?:기준\s*)?(?:정족수\s*)?[\d,]+\s*명')   # 'HH:MM 숫자명' 중간 집계

def sp_sent_split(s):
    """날짜(12.10.)를 문장 경계로 보지 않는 문장 나누기 — gist·report의 '폐회.' 같은 명사 끝 문장도 끊는다."""
    t = str(s or '').strip()
    out, st = [], 0
    for m in re.finditer(r'[.!?](?=\s|$)', t):
        i = m.start()
        if t[i] == '.' and i > 0 and t[i - 1].isdigit():
            continue
        out.append(t[st:i + 1].strip())
        st = i + 1
    tail = t[st:].strip()
    if tail:
        out.append(tail)
    return [x for x in out if x]

def _ov_anchor_times(text, anchor):
    """같은 문장에서 anchor(폐회·개회)에 가장 가까운 HH:MM 시각(앞 우선, 없으면 뒤)."""
    res = set()
    for s in sp_sent_split(text):
        for m in re.finditer(anchor, s):
            before = list(re.finditer(r'(?<!\d)(\d{1,2}:\d{2})(?!\d)', s[:m.start()]))
            after = list(re.finditer(r'(?<!\d)(\d{1,2}:\d{2})(?!\d)', s[m.end():]))
            if before:
                res.add(before[-1].group(1))
            elif after:
                res.add(after[0].group(1))
    return res

def _ov_attendance_nums(text):
    """최종 인원으로 읽히는 'N명'(최종·입장·참석·결과보고 맥락) — 참석 희망·소집 기준·중간 집계는 뺀다."""
    res = set()
    x = str(text or '')
    for m in re.finditer(r'(\d[\d,]*)\s*명', x):
        b4 = x[max(0, m.start() - 14):m.start()]
        af = x[m.end():m.end() + 10]
        if not re.search(r'(최종|입장|참석|결과보고)', b4 + ' ' + af):
            continue
        if re.search(r'(참석\s*희망|소집\s*기준|수요조사|기준)\s*$', b4) or re.search(r'\d{1,2}:\d{2}\s*(?:기준\s*)?(?:정족수\s*)?$', b4):
            continue
        res.add(m.group(1).replace(',', ''))
    return res

def _ov_official_hint(t, kw):
    """불일치 안내용 공식 게시물 값 기준 — 사안에 연결된 자치 소식 게시물 가운데 kw가 제목·요약에 있는 것."""
    hits = []
    for pid in (t.get('posts') or []):
        p = posts_by_id.get(str(pid)) or {}
        tx = str(p.get('title') or '') + ' ' + str(p.get('sum') or '')
        if kw in tx:
            hits.append(f'{p.get("id")} 「{str(p.get("title") or "")[:56]}」')
    return (' · 공식 게시물 값 기준: ' + ' ; '.join(hits[:2])) if hits else ' · 공식 게시물 값 기준으로 맞출 것'

def sp_overview_check(t, where=''):
    """신문 기사형 개요(#14857) 검사: head 30자 초과·lead 없음·body 3문장 이상·'HH:MM 숫자명' 중간 집계·시각·인원 불일치 → 실패(exit 1)."""
    errs = []
    if not isinstance(t, dict):
        return errs
    name = t.get('short') or t.get('title') or t.get('key') or '사안'
    ov = t.get('overview')
    if ov is None and isinstance(t.get('report'), dict):
        ov = t['report'].get('overview')
    if ov is None:
        return errs
    label = f'특별 보고 {"[" + where + "] " if where else ""}"{name}"'
    if isinstance(ov, str):
        errs.append(f'{label}: 개요(overview)가 옛 문자열 — {{head, lead, body, updated_at}} 객체로 바꿀 것(30장)')
        return errs
    if not isinstance(ov, dict):
        errs.append(f'{label}: 개요(overview)는 {{head, lead, body, updated_at}} 객체여야 함')
        return errs
    p = sp_overview_parts(t) or {'head': '', 'lead': '', 'body': '', 'updated_at': ''}
    head, lead, body = p['head'], p['lead'], p['body']
    if not head:
        errs.append(f'{label}: 개요 head(제목) 없음 — 한 줄 제목(30자 이내, 핵심 숫자·결과 1개)을 넣을 것')
    elif len(head) > OVERVIEW_HEAD_MAX:
        errs.append(f'{label}: 개요 head {len(head)}자(공백 포함 30자 이내) — "{head[:40]}"')
    if not lead:
        errs.append(f'{label}: 개요 lead(첫 문장) 없음 — 누가·언제·어디서·무엇을·결과를 한 문장(90자 안팎)으로 넣을 것')
    if body and len(sp_overview_sents(body)) > OVERVIEW_BODY_MAX_SENTS:
        errs.append(f'{label}: 개요 body {len(sp_overview_sents(body))}문장(2문장 이내) — 1문장 배경 + 1문장 지금 상황·다음 일로 줄일 것')
    for k, v in (('head', head), ('lead', lead), ('body', body)):
        m = OV_MID_AGG_RE.search(v)
        if m:
            errs.append(f'{label}: 개요 {k}에 중간 집계 "{m.group(0)}" — 분 단위 시각·중간 집계는 개요에 쓰지 말고 최종 수치만 쓸 것')
    R = t.get('report') if isinstance(t.get('report'), dict) else {}
    srcs = {'overview': ' '.join([head, lead, body]).strip(), 'gist': str(t.get('gist') or '').strip(),
            'report': ' '.join(report_strings(t) + [str(R.get('change_note') or ''), str(t.get('change_detail') or '')]).strip()}
    for anchor in ('폐회', '개회'):
        sets = {k: _ov_anchor_times(v, anchor) for k, v in srcs.items()}
        for src_k, ts in sets.items():
            others = set().union(*[sets[o] for o in sets if o != src_k])
            for tm in sorted(ts):
                if others and tm not in others:
                    errs.append(f'{label}: {anchor} 시각 불일치 — {src_k} {tm} ≠ 다른 자료 {"·".join(sorted(others))} ({src_k}: {"·".join(sorted(ts))}){_ov_official_hint(t, anchor)}')
    nsets = {k: _ov_attendance_nums(v) for k, v in srcs.items()}
    for src_k, ns_ in nsets.items():
        others = set().union(*[nsets[o] for o in nsets if o != src_k])
        for n in sorted(ns_):
            if others and n not in others:
                errs.append(f'{label}: 인원 불일치 — {src_k} {int(n):,}명 ≠ 다른 자료 {"·".join(f"{int(x):,}명" for x in sorted(others))} ({src_k}: {"·".join(f"{int(x):,}명" for x in sorted(ns_))}){_ov_official_hint(t, "결과보고")}')
    return errs

def sp_overview_warnings(topics):
    """활성 특별 보고 사안 개요 없음 경고(exit 0 유지) — 신문 기사형(head·lead·body) 개요를 넣을 것."""
    warns = []
    for i, t in enumerate(topics or []):
        if not isinstance(t, dict) or t.get('closed'):
            continue
        name = t.get('short') or t.get('title') or t.get('key') or f'사안 {i + 1}'
        if not sp_overview_parts(t):
            warns.append(f'특별 보고 "{name}": 개요(overview) 없음 — 신문 기사형 {{head, lead, body}} 개요를 넣을 것(WRITING-GUIDE 30장)')
    return warns

# @@SEG 3


_WARNS += sp_overview_warnings(active_topics())
for _ovt in topics:   # 2026-12-25 #14857 신문 기사형 개요 검사 — 종결 사안 포함 죽전 전체 사안
    _push_from(sp_overview_check(_ovt, '죽전'), 'sp_overview_check')
