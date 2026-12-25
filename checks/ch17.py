# -*- coding: utf-8 -*-
"""17장 보고 문장과 공유 문구 — 카카오톡 보고 — 장별 검사 파일(2026-12-25 4차 최적화).

common.py 의 이름 공간에서 실행됩니다(공통 함수·자료 읽기는 common.py).
구획(# @@SEG)은 원래 실행 순서를 지키기 위한 것이며 common.SEGMENT_ORDER 가 차례로 실행합니다.
실행 입구: check_data.py(자료 검사) · check_full.py(자료+화면·코드).
"""

# @@SEG 1


def kakao_body_lines(t):
    """카카오톡 보고 사안별 줄(app.js spKakao와 같은 규칙, C-4): 앞으로·학교는·상황·여론·규정."""
    R = t.get('report') or {}
    j = sp_judge_label(t)
    out = []
    nxt, sch = sp_conclusion(t)
    D = sp_deadlines(t)[:3]
    if nxt:
        ln = '- 앞으로: ' + re.sub(r'</?strong>', '', nxt)
        if D:
            ln += ' (' + ' · '.join(sp_deadline_txt(x) for x in D) + ')'
        out.append(ln)
    A = (R.get('todos') or [])[:3]
    if sch or A:
        out.append('- 학교는:' + ((' ' + sch) if sch else ''))
        for k, x in enumerate(A):
            out.append(f'  {k + 1}) {x}')
    for key, lab in (('situation', '상황'), ('opinion', '여론')):
        v = R.get(key) or {}
        if isinstance(v, dict) and v.get('text'):
            out.append(f'- {lab}: ' + str(v['text']) + ((' ' + sp_src_txt(v.get('src'))) if v.get('src') else ''))
    v = R.get('rule') or {}
    if isinstance(v, dict) and v.get('text'):
        out.append('- 규정: ' + (f'[{j}] ' if j else '') + str(v['text']) + ((' ' + sp_src_txt(v.get('src'))) if v.get('src') else ''))
    return out

def kakao(topics):
    y, m, dd = REPORT.split('-')
    res = ['[학생자치기구 주요 동향 보고]',
           f'{int(m)}. {int(dd)}.({WD[REPORTD.weekday()]}) 작성']
    counts = []
    for i, t in enumerate(topics):
        lines = kakao_body_lines(t)
        ovp = sp_overview_parts(t)
        if ovp and ovp.get('head') and ovp.get('lead'):
            lines = ['개요: ' + ovp['head'] + ' — ' + ovp['lead']] + lines
        elif ovp:
            ov = sp_overview_text(t)
            oss = sp_overview_sents(ov) if ov else []
            if oss:
                lines = ['개요: ' + (oss[0] if len(oss) <= 1 else oss[0] + ' ' + oss[-1])] + lines
        counts.append(len(lines))
        res.append('')
        _head = ' · '.join(x for x in (sp_trend_label(t), sp_status_label(t)) if x)
        res.append(f"[{i + 1}. {t.get('short') or t.get('title')}] ({_head})")
        res += lines
    res += ['', '※ 세부 내용', HOME + '#special']
    return '\n'.join(res) + '\n', counts

def kakao_report(topics):
    """카카오톡 보고 복사 문구 전체(app.js spKakao와 같은 순서): 본문 + 규정 확인 블록 + 세부 내용 링크."""
    body, counts = kakao(topics)
    lines = body.rstrip('\n').split('\n')
    tail = ['', '※ 세부 내용', HOME + '#special']
    head = lines[:-len(tail)] if lines[-len(tail):] == tail else lines
    return '\n'.join(head + rule_footer() + tail) + '\n', counts

# @@SEG 2

text, counts = kakao(active_topics())
if len(text) > KAKAO_MAX:
    out.append(f'카카오톡 보고 본문 {len(text)}자(상한 {KAKAO_MAX}자 · 규정 확인 블록 제외)')
for i, n in enumerate(counts):
    if not (5 <= n <= 10):
        out.append(f'카카오톡 보고 {i + 1}번 사안 {n}줄(개요·앞으로·학교는·할 일·상황·여론·규정 5~10줄)')
KAKAO_TITLE_RE = re.compile(r'^\[(\d+)\. .+\] \((?:(?:↑|→|↓) [^·()]+ · )?(?:공식 변동 없음|공식 추가 동향|신규|종결|확인 보류|최초 확인)\)$')
for _ln in text.split('\n'):
    if _ln.startswith('- ') and len(_ln) > KAKAO_LINE_MAX:
        out.append(f'카카오톡 보고 줄 {len(_ln)}자(한 줄 {KAKAO_LINE_MAX}자 이내) — {_ln[:30]}…')
    if _ln.startswith('개요: ') and len(_ln) > KAKAO_LINE_MAX:
        out.append(f'카카오톡 보고 개요 줄 {len(_ln)}자(한 줄 {KAKAO_LINE_MAX}자 이내) — {_ln[:30]}…')
    if re.match(r'^\s+\d+\) ', _ln) and len(_ln) > KAKAO_LINE_MAX:
        out.append(f'카카오톡 보고 할 일 줄 {len(_ln)}자(한 줄 {KAKAO_LINE_MAX}자 이내) — {_ln[:30]}…')
    if _ln.startswith(('- 결론:', '- 다음 고비:', '- 학교가 할 일:')):
        out.append(f'카카오톡 보고에 옛 줄이 남아 있음(C-4는 - 앞으로:/ - 학교는:) — {_ln[:40]}')
    if _ln.startswith('[') and not _ln.startswith('[학생자치기구'):
        if not KAKAO_TITLE_RE.match(_ln):
            out.append(f'카카오톡 보고 사안 머리 형식 오류("[번호. 사안명] (추이 · 공식 변동)") — {_ln[:60]}')
    if _ln.startswith('- 앞으로:') and re.search(r'정기\s*갱신', _ln):
        out.append(f'카카오톡 보고 앞으로(날짜)에 "정기 갱신"이 들어감 — 실제 일정만 — {_ln[:50]}')
# 보고 문안 끝 '규정 확인 ○건' 블록: `- [판정] 사안명: 문제 요지 → 확인할 곳` 형식, 100자 이내, [기한 초과 의심] 먼저
RULE_ITEMS = rule_issues()
for g in RULE_ITEMS:
    for it in g['items']:
        if not it['where']:
            out.append(f"규정 확인 '{g['name']}': 확인할 곳(확인: …) 없음")
        if not it['point']:
            out.append(f"규정 확인 '{g['name']}': 문제 요지(rule_point) 없음")
RULE_LINE_RE = re.compile(r'^- \[(기한 초과 의심|확인 필요)\] .+: .+ → .+$')
_prev_rank = -1
for ln in [x for x in rule_footer() if x.startswith('- ')]:
    if len(ln) > FOOT_LINE_MAX:
        out.append(f'규정 확인 한 줄 {len(ln)}자(한 줄 {FOOT_LINE_MAX}자 이내) — {ln[:30]}…')
    m = RULE_LINE_RE.match(ln)
    if not m:
        out.append(f'규정 확인 한 줄 형식 오류("- [판정] 사안: 문제 요지 → 확인할 곳") — {ln[:40]}…')
    else:
        r = RULE_RANK[m.group(1)]
        if r < _prev_rank:
            out.append(f'규정 확인 줄 정렬 오류 — [기한 초과 의심]이 [확인 필요]보다 앞에 와야 함 — {ln[:40]}…')
        _prev_rank = r

# ── 카카오톡 보고 문구 검사 (2026-12-19 추가) ──
# 1) `규정 확인 N건 (인스타그램 A·특별 보고 B, 중복 C)`에서 A + B − C == N이고, B가 현재 게시 중인
#    특별 보고 사안의 규정 확인 건수와 같은지(raw 데이터에서 독립적으로 다시 센다).
# 2) 각 항목 줄이 문장 중간(→·…·미완결 조사 등)에서 잘려 끝나지 않는지.
KAKAO_FULL, _kcounts = kakao_report(active_topics())
_khead = re.compile(r'^※ 규정 확인 필요 (\d+)건 \(인스타그램 (\d+)·특별 보고 (\d+), 중복 (\d+)\)$')
_khl = [x for x in KAKAO_FULL.split('\n') if x.startswith('※ 규정 확인 필요 ')]
if RULE_ITEMS:
    if len(_khl) != 1:
        out.append(f'카카오톡 보고 문구: 규정 확인 건수 줄이 {len(_khl)}개(1개여야 함)')
    else:
        _hm = _khead.match(_khl[0])
        if not _hm:
            out.append(f'카카오톡 보고 문구: 규정 확인 건수 줄 형식 오류 — {_khl[0][:60]}')
        else:
            _n, _a, _b, _c = map(int, _hm.groups())
            if _a + _b - _c != _n:
                out.append(f'카카오톡 보고 문구: 규정 확인 {_n}건 ≠ 인스타그램 {_a} + 특별 보고 {_b} − 중복 {_c}')
            if _n != len(RULE_ITEMS):
                out.append(f'카카오톡 보고 문구: 규정 확인 {_n}건 ≠ 실제 규정 확인 항목 {len(RULE_ITEMS)}건')
            # 현재 게시 중인 특별 보고 사안(종결 아님·게시 기간 내·연결 게시물/보도 있음) 중 규정 확인 항목이 있는 사안 수
            _pids = {str(p.get('id')) for p in o.get('posts', [])}
            _posted = [t for t in o['meta'].get('special', {}).get('topics', [])
                       if not t.get('closed')
                       and (not t.get('from') or REF >= str(t['from'])[:10])
                       and (not t.get('until') or REF <= str(t['until'])[:10])
                       and (any(str(i) in _pids for i in (t.get('posts') or []))
                            or any(k in PRESS for k in (t.get('press') or [])))]
            _b_sp = [t for t in _posted if sp_rule_items(t)]
            if _b != len(_b_sp):
                out.append(f'카카오톡 보고 문구: 특별 보고 {_b}건 ≠ 현재 게시 중인 특별 보고 사안의 규정 확인 {len(_b_sp)}건(게시 사안 {len(_posted)}건)')
            if _b > len(_posted):
                out.append(f'카카오톡 보고 문구: 특별 보고 {_b}건이 현재 게시 중인 특별 보고 사안 {len(_posted)}건보다 많음 — 내려간 사안을 세고 있음')
CUT_END_RE = re.compile(r'(?:(?:→|…|\.\.\.)|[,;:·]|(?:[\d)\]}>A-Za-z.])\s?(?:이|가|은|는|을|를|의|에|와|과|도|로|만|부터|까지|에서|에게|으로)|(?:하며|하고|하여|이며|이나|지만|면서|어서|아서|여서))\s*$')
for _ln in KAKAO_FULL.split('\n'):
    if not re.match(r'^(?:\d+\. |- )', _ln):
        continue
    if re.search(r'(?:→|…|\.\.\.)\s*$', _ln):
        out.append(f'카카오톡 보고 문구: 줄이 문장 중간에서 잘림 — {_ln[:40]}')
        continue
    if _ln.startswith('- [') and re.match(r'^- \[(기한 초과 의심|확인 필요)\] ', _ln):
        _m = RULE_LINE_RE.match(_ln)
        if not _m:
            out.append(f'카카오톡 보고 문구: 규정 확인 줄 형식 오류 — {_ln[:40]}…')
        elif ' → ' in _ln and ': ' in _ln:
            _pt = _ln.split(': ', 1)[1].rsplit(' → ', 1)[0]
            if CUT_END_RE.search(_pt):
                out.append(f'카카오톡 보고 문구: 문제 요지가 문장 중간에서 끊김 — {_ln[:40]}…')
    elif CUT_END_RE.search(_ln):
        out.append(f'카카오톡 보고 문구: 줄이 문장 중간에서 끝남 — {_ln[:40]}…')
