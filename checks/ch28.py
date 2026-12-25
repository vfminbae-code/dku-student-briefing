# -*- coding: utf-8 -*-
"""28장 특별 보고 표준 양식(개요 30장·규정 22장 제외) — 장별 검사 파일(2026-12-25 4차 최적화).

common.py 의 이름 공간에서 실행됩니다(공통 함수·자료 읽기는 common.py).
구획(# @@SEG)은 원래 실행 순서를 지키기 위한 것이며 common.SEGMENT_ORDER 가 차례로 실행합니다.
실행 입구: check_data.py(자료 검사) · check_full.py(자료+화면·코드).
"""

# @@SEG 1

# ── 특별보고 심층 분석 도구 ──────────────────────────────
SEC_OK = {'발생 배경', '주요 경과', '주요 내용 및 쟁점 분석', '주요 내용 및 쟁점',
          '학내 반응 및 확산 추이', '타 대학 및 대외 동향', '대학에 미치는 영향',
          '대학 차원의 영향', '향후 전개 가능성', '상황별 검토 및 대응사항',
          '향후 전망', '검토 및 대응사항', '관련 근거 및 자료 출처',
          '보도 배경', '주요 논조 및 사실관계', '확산 추이', '대학 관련성',
          '성립 요건', '참여율 및 확인 한계', '안건별 내용',
          '의결 결과 및 후속 계획', '향후 확인사항', '개요',
          '기구별 선언 요지', '타 대학·전국 동향', '발언 내용 및 영상 표기', '규정 판정', '근거·출처'}
# ── 2026-12-20참고 자료(원문·출처) 정리 검사(#10417) ──
# 참고 자료 칸에는 위 칸(한 줄 결론·핵심 3줄·통합 경과·규정 쟁점 표·경우별 대응)에 없는 정보만 넣는다.
# 아래 옛 심층 분석 절은 위 칸과 겹쳐 지운 이름이라 다시 들어오면 실패한다.
# '규정 판정' 절은 규정 상세(spRuleBoxes)가 읽는 판정 항목 전용이라 참고 자료에는 그리지 않는다(dpInnerRaw가 걸러 냄).
REF_BANNED_SECTIONS = {'발생 배경', '보도 배경', '주요 경과', '주요 내용 및 쟁점 분석', '주요 내용 및 쟁점',
                       '주요 논조 및 사실관계', '학내 반응 및 확산 추이', '확산 추이',
                       '대학에 미치는 영향', '대학 차원의 영향', '대학 관련성',
                       '상황별 검토 및 대응사항', '검토 및 대응사항'}
REF_BANNED_PHRASES = ('설문 결과를 투명하게 공개', '총의조사 게시물은')
REF_MAX_LINES = {'타 대학·전국 동향': 3}
REF_GUIDE_RULE = '참고 자료 칸에는 위 칸에 없는 정보만 넣는다.'
REF_UNIFY_RULE = '참고 자료(원문·출처) 소제목은 위 칸 소제목(.spv2-h)과 같이 번호 없이 고딕 14px 굵게·왼쪽 세로 막대로 쓰고, 본문은 15px·행간 1.55로 맞춘다.'

# @@SEG 2
# ── 2026-12-20 사안 카드 '판단 / 근거' 표(C-4) 규칙(#11404) ──
C4_GUIDE_RULES = (
    "'판단 / 근거' 표(C-4)",
    'report.conclusion = {next, school}',
    '이름 칸 48px·12.5px·굵게·`#1d458f`·칸 사이 10px',
    '개요와 표 사이 옅은 점선 1px 하나만',
    '판단 묶음',
    '근거 묶음',
    '앞으로:',
    '학교는:',
    '.spdue',
    '.sptodo',
)

# @@SEG 3
REF_OLD_NAME = '관련 근거 및 자료 출처'
_JUDGE_LEAD_RE = re.compile(r'^\s*\[(이상 없음|확인 필요|기한 초과 의심)\]')
DEEP_BAD = ['확률', '가능성이 높', '것으로 전망', '전망된다', '것으로 보인다', '에브리타임']
SUMMARY_MAX = 340   # 2026-12-21 #12266 인원 비율 표기로 300 → 340
KAKAO_MAX = 1500   # 2026-12-21 #12266 인원 비율 표기로 1400 → 1500
KAKAO_LINE_MAX = 190   # 2026-12-21 #12266 인원 비율 표기로 160 → 190
BRIEF_LINE_MAX = 90
FOOT_LINE_MAX = 100

def deep_texts(t):
    secs = [x for x in ((t.get('deep') or {}).get('sec') or []) if isinstance(x, dict)]
    res = []
    for s in secs:
        for x in (s.get('p') or []) + (s.get('li') or []):
            if isinstance(x, str) and x.strip():
                res.append((s.get('t'), x))
        for r in (s.get('tl') or []):
            if isinstance(r, (list, tuple)) and len(r) == 2:
                res.append((s.get('t'), str(r[0]) + ' ' + str(r[1])))
    return secs, res

def _report_above_fields(R, DET):
    """위 칸(1단계 보고자료 + 2단계 통합 경과·규정 쟁점 표·경우별 대응) 산문 전부."""
    F = _report_prose_fields(R, DET)
    for i, b in enumerate(DET.get('branches') or []):
        if isinstance(b, dict) and str(b.get('cond') or '').strip():
            F.append((f'경우별 대응 {i + 1} 조건', str(b.get('cond'))))
    return F

def _ref_dup_check(t, w):
    """참고 자료(원문·출처) 산문이 위 칸(1단계·2단계 본문)과 같은 문장이면 실패(#10417)."""
    R = t.get('report') if isinstance(t.get('report'), dict) else {}
    DET = R.get('detail') if isinstance(R.get('detail'), dict) else {}
    seen = {}
    for where, s in _report_above_fields(R, DET):
        for x in sents(s):
            n = norm(x)
            if len(n) >= 15:
                seen.setdefault(n, where)
    if not seen:
        return
    for sec in ((t.get('deep') or {}).get('sec') or []):
        if not isinstance(sec, dict):
            continue
        items = list(sec.get('p') or []) + list(sec.get('li') or [])
        items += [str(r[1]) for r in (sec.get('tl') or []) if isinstance(r, (list, tuple)) and len(r) == 2]
        for x in items:
            if _JUDGE_LEAD_RE.match(str(x or '').strip()):
                continue
            for st in sents(x):
                n = norm(st)
                if len(n) < 15:
                    continue
                for pn, pw in seen.items():
                    if n == pn or (len(n) >= 20 and (n in pn or pn in n)) or (len(pn) >= 20 and (pn in n)):
                        out.append(f'{w}: 참고 자료에 위 칸({pw})과 같은 문장 — "{st[:26]}…" (참고 자료 칸에는 위 칸에 없는 정보만 넣는다)')
                        break

def deep_check(t, w):
    d = t.get('deep') or {}
    if not d:
        return
    secs, texts = deep_texts(t)
    if not secs:
        out.append(f'{w}: deep.sec가 비어 있음(심층 분석을 넣을 거면 항목 필수)')
        return
    _has_rep = isinstance(t.get('report'), dict) and bool(t.get('report'))
    _open = (not t.get('closed')) and _has_rep
    for s in secs:
        name = s.get('t') or ''
        if name not in SEC_OK:
            out.append(f'{w}: 심층 항목명 "{name}"이(가) 허용 항목 목록에 없음')
        if re.match(r'^\s*\d+\s*[.)]\s*', name):
            out.append(f'{w}: 심층 항목명 "{name}"에 앞 번호가 붙음 — 번호 없이 쓸 것')
        if _open and name in REF_BANNED_SECTIONS:
            out.append(f'{w}: 참고 자료에 지운 옛 섹션 "{name}"이 남아 있음 — 위 칸과 겹쳐 참고 자료 칸에는 위 칸에 없는 정보만 넣는다')
        if _open and name in REF_MAX_LINES:
            _nl = len(s.get('p') or []) + len(s.get('li') or []) + len(s.get('tl') or [])
            if _nl > REF_MAX_LINES[name]:
                out.append(f'{w}/{name}: {_nl}줄(위 칸에 없는 것만, {REF_MAX_LINES[name]}줄 이내)')
        if _open and name == '기구별 선언 요지':
            _nl = len(s.get('li') or [])
            if _nl != 4:
                out.append(f'{w}/기구별 선언 요지: {_nl}개 항목(4건, 한 줄씩)')
        for x in (s.get('p') or []):
            if not isinstance(x, str) or not x.strip():
                out.append(f'{w}/{name}: 빈 문단')
        for x in (s.get('li') or []):
            if not isinstance(x, str) or not x.strip():
                out.append(f'{w}/{name}: 빈 항목')
        for r in (s.get('tl') or []):
            if not isinstance(r, (list, tuple)) or len(r) != 2 or not str(r[0]).strip() or not str(r[1]).strip():
                out.append(f'{w}/{name}: 경과 표는 [날짜, 내용] 두 칸이어야 함')
        for l in (s.get('link') or []):
            if not isinstance(l, (list, tuple)) or len(l) != 2 or not str(l[0]).strip():
                out.append(f'{w}/{name}: 링크는 [이름, 주소] 두 칸이어야 함')
            elif not re.match(r'^https?://\S+$', str(l[1])):
                out.append(f'{w}/{name}: 링크 주소 형식 오류 {str(l[1])[:40]}')
        if not (s.get('p') or s.get('li') or s.get('tl') or s.get('link')):
            out.append(f'{w}/{name}: 내용 없음')
        # 배경 설명은 두 문장 이내
        if name in ('발생 배경', '보도 배경'):
            n = 0
            for x in (s.get('p') or []) + (s.get('li') or []):
                n += len(sents(x))
            if n > 2:
                out.append(f'{w}/{name}: 배경 설명 {n}문장(두 문장 이내)')
    for _, x in texts:
        look(f'{w}/심층', x)
        private(f'{w}/심층', x)
        weekday_check(f'{w}/심층', x)
        person(f'{w}/심층', x)
        for b in DEEP_BAD:
            if b in x:
                out.append(f'{w}/심층: "{b}" 표현')
    note = d.get('note') or ''
    look(w, note)
    for b in DEEP_BAD:
        if b in note:
            out.append(f'{w}: "{b}" 표현')
    if len(sents(note)) > 1:
        out.append(f'{w}: deep.note는 확인 한계 한 줄로')
    if _open:
        for s in secs:
            for x in (s.get('p') or []) + (s.get('li') or []):
                if _JUDGE_LEAD_RE.match(str(x or '').strip()):
                    continue
                for ph in REF_BANNED_PHRASES:
                    if ph in str(x):
                        out.append(f'{w}/참고 자료: 위 칸과 겹치는 문구 "{ph}"가 남아 있음 — 참고 자료 칸에는 위 칸에 없는 정보만 넣는다')
        _ref_dup_check(t, w)
    else:
        # 옛 심층 분석(보고자료 형식 이전 사안)은 요약에 없는 사실 3개 이상일 때만
        summ = norm(t.get('gist', '') + t.get('spread', '') + t.get('impact', ''))
        fresh = 0
        for _, x in texts:
            n = norm(x)
            if n and n not in summ and (re.search(r'\d', x) or '「' in x):
                fresh += 1
        if fresh < 3:
            out.append(f'{w}: 심층 분석의 새 사실 {fresh}개(3개 이상일 때만 작성)')

def dup_sentences(t, w):
    """같은 문장을 요약과 심층, 또는 사안 안에서 두 번 쓰지 않는다."""
    seen = {}
    texts = [('요약', t.get(k, '')) for k in ('gist', 'spread', 'impact')]
    texts += [('심층', x) for _, x in deep_texts(t)[1]]
    texts += [('카톡', x) for x in (t.get('brief') or [])]
    for where, s in texts:
        for x in sents(s):
            n = norm(x)
            if len(n) < 15:
                continue
            hit = None
            for pn, pw in seen.items():
                if n == pn or (len(n) >= 20 and (n in pn or pn in n)):
                    hit = pw
                    break
            if hit:
                out.append(f'{w}: {hit}·{where}에 같은 문장 반복 — "{x[:26]}…"')
            else:
                seen[n] = where

def dup_clauses(t, w, locs):
    """같은 핵심 구절이 한 사안(요약+심층+카톡)에 두 번 넘게 나오면 실패(2026-12-18 기준)."""
    seen = {}
    for k in ('요약', '심층', '카카오톡'):
        for s in locs.get(k, []):
            for x in sents(s):
                for cl in re.split(r'[,·;]', x):
                    n = norm(cl)
                    if len(n) < 16:
                        continue
                    seen.setdefault(n, []).append((k, cl.strip()))
    for n, v in seen.items():
        if len(v) > 1:
            where = '/'.join(sorted({x[0] for x in v}))
            out.append(f'{w}: 같은 내용이 {len(v)}회 반복({where}) — "{v[0][1][:26]}…"')

# ── 카카오톡 보고 재현(화면 spKakao와 같은 규칙) ──────────
HOME = 'https://vfminbae-code.github.io/dku-student-briefing/'
PRESS = {x['title']: x for x in o.get('meta', {}).get('press', {}).get('items', [])}

def pr_hit(t):
    return [PRESS[k] for k in (t.get('press') or []) if k in PRESS]

# @@SEG 4

SPR_SRC_OK = {'자치 소식', '언론', '업무 참고', '규정', '스토리'}
SPR_TREND_OK = {'up': '↑ 여론 확산', 'flat': '→ 여론 유지', 'down': '↓ 여론 진정'}
SPR_TREND_AR = {'up': '↑', 'flat': '→', 'down': '↓'}
SPR_TREND_WORD = {'up': '확산', 'flat': '유지', 'down': '진정'}
SPR_TREND_SUBJ_OK = ('여론', '언론')
SPR_LABELS = (('situation', '상황'), ('opinion', '여론'), ('rule', '규정'))

def sp_trend_label(t):
    """추이 딱지(app.js sprTrend와 같은 규칙): '↑ 여론 확산'·'→ 언론 유지'·'↓ 여론 진정'. 전일 대비 정기 갱신은 빼고 실제 일정만."""
    R = t.get('report') if isinstance(t.get('report'), dict) else {}
    tr = R.get('trend')
    if tr not in SPR_TREND_WORD:
        return ''
    sub = str(R.get('trend_subject') or '여론').strip() or '여론'
    return f'{SPR_TREND_AR[tr]} {sub} {SPR_TREND_WORD[tr]}'

def sp_deadlines(t):
    """다음 고비: '정기 갱신' 같은 안내 일정은 넣지 않고 실제 일정만(app.js sprDeadlines와 같은 규칙)."""
    R = t.get('report') if isinstance(t.get('report'), dict) else {}
    return [x for x in (R.get('deadlines') or []) if isinstance(x, dict) and not re.search(r'정기\s*갱신', str(x.get('event') or ''))]

def sp_judge_label(t):
    """특별 보고 규정 판정 라벨: verdict.judgment 맨 앞 [이상 없음|확인 필요|기한 초과 의심]."""
    m = re.match(r'^\[(이상 없음|확인 필요|기한 초과 의심)\]', str(((t or {}).get('verdict') or {}).get('judgment') or ''))
    return m.group(1) if m else ''

def sp_conclusion(t):
    """report.conclusion → (next, school). {next, school} 객체 또는 옛 한 문장('→' 앞뒤, '학교는 ' 접두사 제거) — app.js sprConcl과 같은 규칙."""
    R = t.get('report') if isinstance(t.get('report'), dict) else {}
    c = R.get('conclusion')
    if isinstance(c, dict):
        return str(c.get('next') or '').strip(), str(c.get('school') or '').strip()
    s = str(c or '').strip()
    if not s:
        return '', ''
    if '→' in s:
        a, b = s.split('→', 1)
        b = re.sub(r'^학교는\s*', '', b.strip()).strip()
        return a.strip(), b
    return s, ''

def report_strings(t):
    """특별 보고 '보고자료' 형식(report)에 담긴 글 전부."""
    R = t.get('report') if isinstance(t.get('report'), dict) else {}
    _cn, _cs = sp_conclusion(t)
    res = [str(R.get('background') or ''), re.sub(r'</?strong>', '', _cn), re.sub(r'</?strong>', '', _cs), str(R.get('change') or '')]
    for k in ('situation', 'opinion', 'rule'):
        v = R.get(k) or {}
        res.append(str(v.get('text') or '') if isinstance(v, dict) else '')
    for x in (R.get('deadlines') or []):
        if isinstance(x, dict):
            res.append(str(x.get('event') or ''))
    res += [str(x) for x in (R.get('todos') or [])]
    return [x for x in res if x]

SPR_SRC_LABEL = {'자치 소식': '인스타그램', '업무 참고': '에브리타임', '스토리': '인스타그램 스토리'}

def sp_src_txt(src):
    """카카오톡 보고 [출처] 표기 — app.js srcLabel과 같은 규칙(자치 소식→인스타그램, 업무 참고→에브리타임, 스토리→인스타그램 스토리)."""
    return ' '.join(f'[{SPR_SRC_LABEL.get(x, x)}]' for x in (src or []) if x)

def sp_deadline_txt(x):
    d = str(x.get('date') or '')
    try:
        dd = datetime.date.fromisoformat(d[:10])
        ds = f'{dd.month}.{dd.day}.({WD[dd.weekday()]})'
    except ValueError:
        ds = d
    return (ds + ((' ' + str(x.get('time'))) if x.get('time') else '') + ' ' + str(x.get('event') or '')).strip()

SPR_JUDGE_OK = ('이상 없음', '확인 필요', '기한 초과 의심')
SPR_DETAIL_PUBLIC = ('자치 소식', '언론', '스토리')
SPR_DETAIL_ART = re.compile(r'제\s*(\d+)\s*조(?:\s*(?:제\s*)?(\d+)\s*호|\s*([①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳]))?')


def _rule_facts_mini():
    """report.detail.ruleTable 근거(조문) 대조용 조문표(rule_facts.json)."""
    try:
        rf = json.load(open(os.path.join(HERE, 'rule_facts.json'), encoding='utf8'))
    except Exception:
        return [], []
    ents = [e for e in (rf.get('entries') or []) if isinstance(e, dict)]
    names = sorted({str(r.get('name')) for r in (rf.get('rules') or []) if isinstance(r, dict) and r.get('name')}, key=len, reverse=True)
    return ents, names


def _detail_rule_refs(basis):
    """근거(조문) 문자열에서 규정명·조문을 뽑아 rule_facts.json에 실제 있는 조문인지 대조한다."""
    ents, names = _rule_facts_mini()
    s = str(basis or '')
    refs, errs = [], []
    for m in SPR_DETAIL_ART.finditer(s):
        no = int(m.group(1))
        sub = f'{m.group(2)}호' if m.group(2) else (m.group(3) if m.group(3) else None)
        cited = re.sub(r'\s+', '', m.group(0))
        prefix = s[:m.start()]
        rule = None
        pos = -1
        for nm in names:
            i = prefix.rfind(nm)
            if i > pos:
                pos, rule = i, nm
        if not rule:
            errs.append(f'조문 "{cited}" 앞에 규정명이 없음')
            continue
        cands = [e for e in ents if e.get('rule') == rule and e.get('article_no') == no]
        if sub is None:
            ok = bool(cands)
        else:
            ok = any(sub in (e.get('subs') or []) or str(e.get('article')) == f'제{no}조{sub}' for e in cands)
        if not ok:
            known = ', '.join(sorted(str(e.get('article')) for e in ents if e.get('rule') == rule)) or '없음'
            errs.append(f'조문표(rule_facts.json)에 없는 조문 — {rule} {cited} (등록된 조문: {known})')
        refs.append((rule, cited))
    return refs, errs


def _rep_num_tokens(s):
    """보고자료 글에서 같은 사실을 가리키는 숫자 토큰(명·건·회·곳·개·% 또는 100 이상 수)을 뽑는다.
    날짜(12.19.)·시각(16:00)·조문(제13조②)·% 와 함께 쓰인 단위는 토큰으로 만들고, 일수·개월 같은 기간 표기는 뺀다."""
    x = re.sub(r'</?\s*strong\s*>', '', str(s or ''))
    x = re.sub(r'제\s*\d+\s*조(?:[①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳]|\d+\s*호)*', ' ', x)
    x = re.sub(r'(?:20\d{2}\.)?\d{1,2}\.\s?\d{1,2}\.?', ' ', x)
    x = re.sub(r'\d{1,2}:\d{2}', ' ', x)
    toks = []
    for m in re.finditer(r'(\d[\d,]*(?:\.\d+)?)\s*(명|건|회|곳|개|%|퍼센트)', x):
        toks.append(m.group(1).replace(',', '') + m.group(2).replace('퍼센트', '%'))
    rest = re.sub(r'\d[\d,]*(?:\.\d+)?\s*(?:명|건|회|곳|개|%|퍼센트)', ' ', x)
    for m in re.finditer(r'(?<![\d.,])(\d{1,3}(?:,\d{3})+|\d{3,})(?![\d.,])', rest):
        toks.append(m.group(1).replace(',', ''))
    return toks


def _report_prose_fields(R, DET):
    """보고자료 1단계 + 2단계의 산문 칸. (경우별 대응 조건 cond는 1단계 결론의 기준을 가리키므로 숫자 검사에서 빼고 문장 검사에만 넣는다.)"""
    _cc = R.get('conclusion')
    if isinstance(_cc, dict):
        _cn, _cs = str(_cc.get('next') or ''), str(_cc.get('school') or '')
    else:
        _cc0 = str(_cc or '')
        if '→' in _cc0:
            _a, _b = _cc0.split('→', 1)
            _cn, _cs = _a.strip(), re.sub(r'^학교는\s*', '', _b.strip()).strip()
        else:
            _cn, _cs = _cc0.strip(), ''
    F = [('배경', R.get('background')), ('전일 대비', R.get('change')),
         ('앞으로', re.sub(r'</?\s*strong\s*>', '', _cn)), ('학교는', re.sub(r'</?\s*strong\s*>', '', _cs))]
    for key, lab in SPR_LABELS:
        v = R.get(key) or {}
        if isinstance(v, dict):
            F.append((f'{lab} 줄', v.get('text')))
    for i, x in enumerate(R.get('todos') or []):
        F.append((f'학교가 할 일 {i + 1}', x))
    for i, x in enumerate(DET.get('timeline') or []):
        if isinstance(x, dict):
            F.append((f'통합 경과 {i + 1}', x.get('text')))
    for i, x in enumerate(DET.get('ruleTable') or []):
        if isinstance(x, dict):
            F += [(f'규정 쟁점 {i + 1} 쟁점', x.get('issue')), (f'규정 쟁점 {i + 1} 근거', x.get('basis')),
                  (f'규정 쟁점 {i + 1} 상태', x.get('status'))]
    for i, x in enumerate(DET.get('branches') or []):
        if isinstance(x, dict):
            F += [(f'경우별 대응 {i + 1} 결과', x.get('then')), (f'경우별 대응 {i + 1} 대응', x.get('act'))]
    return [(k, str(v or '')) for k, v in F if str(v or '').strip()]


def _detail_dup_check(w, R, DET):
    """같은 사안 보고자료(1단계+2단계) 안에서 같은 문장·같은 숫자 사실이 두 번 나오면 실패."""
    F = _report_prose_fields(R, DET)
    S = list(F) + [(f'경우별 대응 {i + 1} 조건', (b or {}).get('cond')) for i, b in enumerate(DET.get('branches') or []) if isinstance(b, dict)]
    seen = {}
    for where, s in S:
        for x in sents(s):
            n = norm(x)
            if len(n) < 15:
                continue
            hit = None
            for pn, pw in seen.items():
                if n == pn or (len(n) >= 20 and (n in pn or pn in n)):
                    hit = pw
                    break
            if hit:
                out.append(f'{w}: 보고자료 {hit}·{where}에 같은 문장 반복 — "{x[:26]}…"')
            else:
                seen[n] = where
    num = {}
    for where, s in F:
        for tok in _rep_num_tokens(s):
            L = num.setdefault(tok, [])
            if where not in [x for x in L]:
                L.append(where)
    for tok, L in num.items():
        if len(L) > 1:
            out.append(f'{w}: 보고자료에 같은 숫자 "{tok}" 반복({", ".join(L)}) — 같은 사실은 한 번만 쓸 것')


def check_report_detail(t, w):
    """2026-12-20 특별 보고 2단계 상세 검사(2026-12-21 4개 독립 펼침): 1단계 필수 요소·통합 경과·규정 쟁점 표·경우별 대응·중복 금지."""
    R = t.get('report') if isinstance(t.get('report'), dict) else {}
    if not R:
        return
    # 1단계 필수: 판단(앞으로·학교는)·핵심 3줄·다음 고비
    _cn, _cs = sp_conclusion(t)
    if not (_cn or _cs):
        out.append(f'{w}: 1단계 판단(report.conclusion.next·school) 없음')
    elif not _cn or not _cs:
        out.append(f'{w}: report.conclusion은 {{next, school}} 모두 있어야 함 — next={bool(_cn)}, school={bool(_cs)}')
    for key, lab in SPR_LABELS:
        v = R.get(key)
        if not isinstance(v, dict) or not str(v.get('text') or '').strip():
            out.append(f'{w}: 1단계 핵심 3줄 가운데 {lab} 줄(report.{key}) 없음')
        else:
            src = v.get('src')
            if not isinstance(src, list) or not src or any(x not in SPR_SRC_OK for x in src):
                out.append(f'{w}: report.{key}.src 출처 딱지 없음 — 핵심 3줄 각 줄에 출처 딱지(자치 소식·언론·업무 참고·규정·스토리)가 필요하다')
    if not sp_deadlines(t):
        out.append(f'{w}: 다음 고비(report.deadlines) 없음')
    # 2단계(report.detail)
    DET = R.get('detail')
    if not isinstance(DET, dict) or not DET:
        out.append(f'{w}: 2단계 상세(report.detail) 없음 — 통합 경과·규정 쟁점 표·경우별 대응')
        return
    TL = DET.get('timeline')
    if not isinstance(TL, list) or len(TL) < 3:
        out.append(f'{w}: report.detail.timeline(통합 경과)은 3줄 이상 — {len(TL) if isinstance(TL, list) else 0}줄')
    else:
        prev_date = ''
        prev_hhmm = ''
        hot_idx = []
        pub_last = -1
        for i, x in enumerate(TL):
            if not isinstance(x, dict):
                out.append(f'{w}: 통합 경과 {i + 1}번째 항목은 객체여야 함')
                continue
            ds = str(x.get('date') or '')
            try:
                dd_ = datetime.date.fromisoformat(ds[:10])
            except ValueError:
                out.append(f'{w}: 통합 경과 {i + 1} 날짜 형식 오류 "{ds}"')
                continue
            if dd_ > REFD:
                out.append(f'{w}: 통합 경과 {i + 1} 날짜 {ds}가 기준일 {REF}보다 뒤 — 지난 경과만 적을 것')
            tm = str(x.get('time') or '')
            if tm and not re.match(r'^([01]?\d|2[0-3]):[0-5]\d$|^(오전|오후|밤|낮|새벽|아침|저녁)$', tm):
                out.append(f'{w}: 통합 경과 {i + 1} 시각 형식 오류 "{tm}"')
            hhmm = bool(re.match(r'^([01]?\d|2[0-3]):[0-5]\d$', tm))
            if prev_date and ds[:10] < prev_date:
                out.append(f'{w}: 통합 경과가 날짜순이 아님 — {i + 1}번째({ds[:10]})가 앞 항목({prev_date})보다 앞')
            elif ds[:10] == prev_date and hhmm and prev_hhmm and tm < prev_hhmm:
                out.append(f'{w}: 통합 경과 같은 날 시각 순서 오류 — {i + 1}번째 {tm}이 앞 항목 {prev_hhmm}보다 앞')
            prev_date = ds[:10]
            prev_hhmm = tm if hhmm else ''
            tx = str(x.get('text') or '').strip()
            if not tx:
                out.append(f'{w}: 통합 경과 {i + 1} 내용 없음')
            else:
                look(w + ' 통합 경과', tx); private(w + ' 통합 경과', tx); person(w + ' 통합 경과', tx)
                if len(tx) > 80:
                    out.append(f'{w}: 통합 경과 {i + 1} {len(tx)}자(한 줄 80자 이내)')
            src = x.get('src')
            if not isinstance(src, list) or not src or any(s_ not in SPR_SRC_OK for s_ in src):
                out.append(f'{w}: 통합 경과 {i + 1} 출처 딱지 없음/오류 — 자치 소식·언론·업무 참고·규정·스토리 가운데 하나 이상')
            elif any(s_ in SPR_DETAIL_PUBLIC for s_ in src):
                pub_last = i
            if x.get('hot'):
                hot_idx.append(i)
        if len(hot_idx) != 1:
            out.append(f'{w}: 통합 경과 최근 핵심 사건 빨간 점(hot)은 1개여야 함 — {len(hot_idx)}개')
        elif hot_idx[0] != pub_last:
            out.append(f'{w}: 통합 경과 빨간 점(hot)이 가장 최근 핵심 사건이 아님 — 마지막 공개 출처(자치 소식·언론) 항목({pub_last + 1}번째)에 둘 것')
    RT = DET.get('ruleTable')
    if not isinstance(RT, list) or not RT:
        out.append(f'{w}: report.detail.ruleTable(규정 쟁점 표) 없음')
    else:
        for i, r in enumerate(RT):
            if not isinstance(r, dict):
                out.append(f'{w}: 규정 쟁점 {i + 1}행은 객체여야 함')
                continue
            for k, lab in (('issue', '쟁점'), ('basis', '근거(조문)'), ('status', '현재 상태'), ('judge', '판정')):
                if not str(r.get(k) or '').strip():
                    out.append(f'{w}: 규정 쟁점 {i + 1} {lab} 없음')
            j = str(r.get('judge') or '').strip()
            if j and j not in SPR_JUDGE_OK:
                out.append(f'{w}: 규정 쟁점 {i + 1} 판정은 이상 없음·확인 필요·기한 초과 의심 가운데 하나 — "{j}"')
            bs = str(r.get('basis') or '').strip()
            if bs:
                refs, rerrs = _detail_rule_refs(bs)
                for e in rerrs:
                    out.append(f'{w}: 규정 쟁점 {i + 1} 근거(조문) — {e}')
                if not refs:
                    out.append(f'{w}: 규정 쟁점 {i + 1} 근거(조문)에 조문 번호(제N조) 없음 — "{bs}"')
            for k in ('issue', 'basis', 'status'):
                tx = str(r.get(k) or '').strip()
                if tx:
                    look(f'{w} 규정 쟁점', tx); private(f'{w} 규정 쟁점', tx); person(f'{w} 규정 쟁점', tx)
    BR = DET.get('branches')
    if not isinstance(BR, list) or not (2 <= len(BR) <= 3):
        out.append(f'{w}: report.detail.branches(경우별 대응)는 2~3개 — {len(BR) if isinstance(BR, list) else 0}개')
    else:
        for i, b in enumerate(BR):
            if not isinstance(b, dict):
                out.append(f'{w}: 경우별 대응 {i + 1}은 객체여야 함')
                continue
            for k, lab, cap in (('cond', '조건', 30), ('then', '결과', 50), ('act', '대응', 70)):
                tx = str(b.get(k) or '').strip()
                if not tx:
                    out.append(f'{w}: 경우별 대응 {i + 1} {lab} 없음')
                    continue
                look(f'{w} 경우별 대응', tx); private(f'{w} 경우별 대응', tx); person(f'{w} 경우별 대응', tx)
                if len(tx) > cap:
                    out.append(f'{w}: 경우별 대응 {i + 1} {lab} {len(tx)}자({cap}자 이내)')
            src = b.get('src')
            if not isinstance(src, list) or not src or any(s_ not in SPR_SRC_OK for s_ in src):
                out.append(f'{w}: 경우별 대응 {i + 1} 출처 딱지 없음/오류 — 자치 소식·언론·업무 참고·규정·스토리 가운데 하나 이상')
    _detail_dup_check(w, R, DET)

# @@SEG 5
# ── 특별 보고 3줄 결론(판단 / 조치 / 다음 확인일) 검사 (2026-12-18 저녁 추가) ──
# 모든 특별 보고 사안은 verdict{judgment, action, next_check}를 빠짐없이 갖고, 다음 확인일은
# 정기 업데이트 시각표(07:10·09:10·16:40·22:40·23:30) 가운데 하나를 적어야 한다.
VERDICT_KEYS = (('judgment', '판단'), ('action', '조치'), ('next_check', '다음 확인일'))
VERDICT_SLOTS = ('07:10', '09:10', '16:40', '22:40', '23:30')
# 2026-12-18 밤 13차: 판단(judgment)은 줄 맨 앞에 판정 딱지로 시작하고, 딱지 바로 뒤에 마침표(.)가 오면 실패.
VERDICT_LABEL_RE = re.compile(r'^\[(이상 없음|확인 필요|기한 초과 의심)\]')
VERDICT_LABEL_DOT_RE = re.compile(r'^\[(이상 없음|확인 필요|기한 초과 의심)\]\.')
for t in topics:
    wv = '특별보고 ' + str(t.get('title') or '')[:24]
    vv = t.get('verdict')
    if not isinstance(vv, dict):
        out.append(f'{wv}: 3줄 결론(verdict: 판단·조치·다음 확인일) 없음')
        continue
    for k, lab in VERDICT_KEYS:
        xx = vv.get(k)
        if not isinstance(xx, str) or not xx.strip():
            out.append(f'{wv}: 3줄 결론 "{lab}"({k}) 없음')
            continue
        look(f'{wv} {lab}', xx)
        private(f'{wv} {lab}', xx)
        weekday_check(f'{wv} {lab}', xx)
        person(f'{wv} {lab}', xx)
    nc = str(vv.get('next_check') or '')
    if nc.strip() and not any(sl in nc for sl in VERDICT_SLOTS):
        out.append(f'{wv}: 다음 확인일(next_check)에 정기 업데이트 시각 없음 — "{nc[:40]}"')
    jx = str(vv.get('judgment') or '').strip()
    if jx:
        if not VERDICT_LABEL_RE.match(jx):
            out.append(f'{wv}: 3줄 결론 판단(judgment)이 [판정] 딱지로 시작하지 않음 — "{jx[:30]}…"')
        elif VERDICT_LABEL_DOT_RE.match(jx):
            out.append(f'{wv}: 3줄 결론 판단(judgment) 딱지 바로 뒤에 마침표가 붙음 — "{jx[:30]}…"')
for t in topics:
    w = '특별보고 ' + (t.get('title') or '')[:24]
    for k in ('short', 'gist', 'spread', 'impact', 'brief', 'first', 'last', 'level', 'kind'):
        if not t.get(k):
            out.append(f'{w}: {k} 없음')
    for k in ('title', 'gist', 'spread', 'impact', 'note'):
        look(w, t.get(k, ''))
        private(w, t.get(k, ''))
        weekday_check(w, t.get(k, ''))
        person(w, t.get(k, ''))
    s3 = sum(len(t.get(k, '')) for k in ('gist', 'spread', 'impact'))
    if s3 > SUMMARY_MAX:
        out.append(f'{w}: 상단 요약 {s3}자(상한 {SUMMARY_MAX}자)')
    brief = t.get('brief') or []
    if not (2 <= len(brief) <= 3):
        out.append(f'{w}: 카카오톡 {len(brief)}줄(사안당 2~3줄)')
    for b in brief:
        look(w, b)
        private(w, b)
        weekday_check(w, b)
        person(w, b)
        if len(b) > BRIEF_LINE_MAX:
            out.append(f'{w}: 카카오톡 문구가 {len(b)}자(한 줄 {BRIEF_LINE_MAX}자 이내)')
    # ── 2026-12-20 특별 보고 1단계 '보고자료' 형식(report) 검사 ──
    if not t.get('closed'):
        R = t.get('report')
        if not isinstance(R, dict) or not R:
            out.append(f'{w}: 보고자료 형식(report) 없음 — 배경·추이·한 줄 결론·상황·여론·규정·다음 고비·학교가 할 일')
        else:
            bg = str(R.get('background') or '').strip()
            if not bg:
                out.append(f'{w}: report.background(배경 한 줄) 없음')
            else:
                look(w + ' 배경', bg); private(w + ' 배경', bg); weekday_check(w + ' 배경', bg); person(w + ' 배경', bg)
                if len(bg) > 60:
                    out.append(f'{w}: report.background {len(bg)}자(60자 이내 — 한 줄)')
            if R.get('trend') not in SPR_TREND_OK:
                out.append(f'{w}: report.trend는 up·flat·down 가운데 하나 — {R.get("trend")!r}')
            _sj = R.get('trend_subject')
            if _sj is not None and str(_sj).strip() not in SPR_TREND_SUBJ_OK:
                out.append(f'{w}: report.trend_subject는 여론·언론 가운데 하나 — {_sj!r}')
            if str(R.get('trend_subject') or '여론').strip() == '언론' and any(str(((R.get(k) or {}) if isinstance(R.get(k), dict) else {}).get('src') or []) == ['업무 참고'] for k in ('situation', 'opinion', 'rule')):
                out.append(f'{w}: report.trend_subject가 언론인데 출처가 업무 참고만임 — 데이터 성격에 맞게 여론으로 둘 것')
            _cobj = R.get('conclusion')
            _cn, _cs = sp_conclusion(t)
            if not (_cn or _cs):
                out.append(f'{w}: report.conclusion(판단: 앞으로·학교는) 없음')
            else:
                if not isinstance(_cobj, dict):
                    out.append(f'{w}: report.conclusion이 {{next, school}} 객체가 아님 — 화면은 "→" 앞뒤로 자동 분리하지만 자료는 객체로 나눠 저장할 것')
                if not _cn:
                    out.append(f'{w}: report.conclusion.next(앞으로 조건) 없음')
                else:
                    if '<strong>' not in _cn:
                        out.append(f'{w}: report.conclusion.next(앞으로)에 핵심 날짜 굵게(<strong>) 없음')
                    if re.search(r'<(?!\/?strong>)[a-zA-Z][^>]*>', _cn):
                        out.append(f'{w}: report.conclusion.next에 <strong> 밖의 HTML 태그 — 굵게만 허용')
                if not _cs:
                    out.append(f'{w}: report.conclusion.school(학교는 요지) 없음')
                if re.search(r'<(?!\/?strong>)[a-zA-Z][^>]*>', _cs):
                    out.append(f'{w}: report.conclusion.school에 <strong> 밖의 HTML 태그 — 굵게만 허용')
                plain = re.sub(r'</?strong>', '', (_cn + ' ' + _cs).strip())
                look(w + ' 판단', plain); private(w + ' 판단', plain); weekday_check(w + ' 판단', plain); person(w + ' 판단', plain)
                if len(plain) > 130:
                    out.append(f'{w}: report.conclusion(앞으로·학교는) {len(plain)}자(130자 이내 — 390px 첫 화면, 인원 비율 포함)')
            for key, lab in SPR_LABELS:
                v = R.get(key)
                if not isinstance(v, dict) or not str(v.get('text') or '').strip():
                    out.append(f'{w}: report.{key}({lab} 줄) 없음')
                    continue
                tx = str(v.get('text')).strip()
                look(f'{w} {lab}', tx); private(f'{w} {lab}', tx); weekday_check(f'{w} {lab}', tx); person(f'{w} {lab}', tx)
                if len(tx) > 85:
                    out.append(f'{w}: report.{key} {len(tx)}자(85자 이내 — 390px 첫 화면, 인원 비율 포함)')
                src = v.get('src')
                if not isinstance(src, list) or not src or any(x not in SPR_SRC_OK for x in src):
                    out.append(f'{w}: report.{key}.src 출처 딱지 없음/오류 — 자치 소식·언론·업무 참고·규정·스토리')
            D = R.get('deadlines')
            if not isinstance(D, list) or not (1 <= len(D) <= 3):
                out.append(f'{w}: report.deadlines(다음 고비)는 1~3개')
            else:
                for x in D:
                    if not isinstance(x, dict):
                        out.append(f'{w}: report.deadlines 항목은 객체'); continue
                    ds = str(x.get('date') or '')
                    try:
                        dd_ = datetime.date.fromisoformat(ds[:10])
                    except ValueError:
                        out.append(f'{w}: 다음 고비 날짜 형식 오류 "{ds}"'); continue
                    if dd_ < REFD:
                        out.append(f'{w}: 다음 고비 {ds}가 기준일 {REF}보다 지남 — 지난 일정을 "다음 고비"로 두지 말 것')
                    tm = str(x.get('time') or '')
                    if tm and not re.match(r'^([01]?\d|2[0-3]):[0-5]\d$', tm):
                        out.append(f'{w}: 다음 고비 시각 형식 오류 "{tm}"')
                    ev = str(x.get('event') or '').strip()
                    if not ev:
                        out.append(f'{w}: 다음 고비 {ds} 무슨 일(event) 없음')
                    else:
                        if re.search(r'정기\s*갱신', ev):
                            out.append(f'{w}: 다음 고비에 "정기 갱신"이 들어감 — 마감·개최·게시 종료 같은 실제 일정만 남길 것 ("{ev}")')
                        look(w + ' 다음 고비', ev); private(w + ' 다음 고비', ev); person(w + ' 다음 고비', ev)
            A = R.get('todos')
            if not isinstance(A, list) or not (2 <= len(A) <= 3):
                out.append(f'{w}: report.todos(학교가 할 일)는 2~3개')
            else:
                for x in A:
                    look(w + ' 학교가 할 일', str(x)); private(w + ' 학교가 할 일', str(x)); person(w + ' 학교가 할 일', str(x))
                    if len(str(x)) > 70:
                        out.append(f'{w}: report.todos 항목 {len(str(x))}자(70자 이내)')
        check_report_detail(t, w)
    deep_check(t, w)
    dup_sentences(t, w)
    dup_links(t, w)
    locs = loc_groups(t)
    fk_check(t, w, locs)
    metric_check(t, w, locs)
    topic_like_check(t, w, locs)
    dup_clauses(t, w, locs)
    # 앞뒤가 어긋나는 문장: 이 사안에 붙인 언론 보도를 근거로 쓰지 않겠다고 밝힌 경우
    allb = ' '.join([str(x) for k in locs for x in locs[k]])
    if re.search(r'(?:기사|보도)(?:로|에서)?\s*인용(?:한|된)?\s*(?:내용|부분|문구|사실)?[은는이가]?\s*확인(?:되지|하지 못)', unq(allb)) and pr_hit(t):
        out.append(f'{w}: "기사 인용은 확인되지 않음"과 연결된 언론 보도 {len(pr_hit(t))}건이 서로 어긋남 — 문장 삭제 또는 근거 정리')
    # 지난 일정인데 "예정·진행 중"으로 쓴 문장
    bodies = [t.get(k, '') for k in ('gist', 'spread', 'impact')] + \
             [x for _, x in deep_texts(t)[1]] + list(t.get('brief') or [])
    for b in bodies:
        for x in sents(b):
            if not FUTW.search(x):
                continue
            ds = text_dates(x)
            if ds and all(d < REF for d in ds):
                out.append(f'{w}: 지난 일정({min(ds)})인데 "예정·진행 중" 시제 — "{x[:24]}…"')
    # 발표 건수·채널 수 교차 검증
    alltext = ' '.join(bodies)
    for m in re.finditer(r'학생자치기구\s*(\d+)곳', alltext):
        if t.get('posts') and int(m.group(1)) != len(t['posts']):
            out.append(f'{w}: "학생자치기구 {m.group(1)}곳"인데 연결 게시물 {len(t["posts"])}건')
    for i in (t.get('posts') or []):
        if i not in ids:
            out.append(f'{w}: 없는 게시물 {i}')
    titles = list(PRESS)
    for k in (t.get('press') or []):
        if k not in titles:
            out.append(f'{w}: 없는 보도 제목 "{k}"')

# @@SEG 6

term_hit = []
for t in topics:
    w = '특별보고 ' + (t.get('title') or '')[:20]
    st = t.get('status_change')
    if st and st not in STATUSES:
        out.append(f'{w}: status_change "{st}" 값 오류')
    if st in ('신규', '추가 동향'):
        cd = str(t.get('change_detail') or '').strip()
        if len(cd) < 15:
            out.append(f'{w}: {st}인데 change_detail이 없거나 짧음 — 무엇이 달라졌는지 구체적으로')
    if st and not t.get('prev_report'):
        out.append(f'{w}: prev_report(비교한 직전 보고 기준시각) 없음')

# @@SEG 7


# ── 2026-12-20 #11865 특별 보고·카카오톡 출처 표시 실명화 검사 ────────────────
SRC_LABEL_GUIDE_RULES = (
    '특별 보고 화면과 카카오톡 보고 문안(`spKakao`·`spText`·`spTextOne`)의 출처 표시는 탭 이름이 아니라 **실제 출처 이름**을 쓴다.',
    '| `자치 소식` | `인스타그램` |',
    '| `업무 참고` | `에브리타임` |',
    '| `스토리` | `인스타그램 스토리` |',
    '| `언론` | `언론` |',
    '| `규정` | `규정` |',
    '메뉴와 다른 탭 이름(`자치 소식`, `업무 참고`)은 바꾸지 않는다.',
)


def check_special_source_labels():
    """특별 보고·카카오톡 출처 표시 실명화(#11865) — 오류(errs)·옛 이름 잔존 경고(warns)."""
    errs, warns = [], []
    app = globals().get('_app', '') or open(os.path.join(HERE, 'app.js'), encoding='utf8').read()
    idx = open(os.path.join(HERE, 'index.html'), encoding='utf8').read() if os.path.exists(os.path.join(HERE, 'index.html')) else ''
    for need, why in (
        ("const SRC_LABEL={'자치 소식':'인스타그램','업무 참고':'에브리타임','스토리':'인스타그램 스토리'};", '실제 출처 이름 표시 매핑(SRC_LABEL)'),
        ("const srcLabel=s=>{const t=String(s??'');return SRC_LABEL[t]||t};", '출처 표시 변환 함수(srcLabel)'),
        ("const SPR_SRC={'자치 소식':'feed','언론':'press','업무 참고':'et','규정':'rule','스토리':'story'};", '자료 호환용 내부 매핑(SPR_SRC) 유지'),
        ("special:'학생자치 주요 사안을 인스타그램·언론·에브리타임·규정과 함께 정리한 보고'", '특별 보고 탭 설명 줄(TDESC.special 실명화)'),
        ("const sprTags=v=>{const L=(v.src||[]).filter(sprSrcVis);return L.length?sprTag(L.map(srcLabel).join('·')):''};", '상황·여론·규정·통합 경과·경우별 대응 출처 글자에 srcLabel 적용(sprTags)'),
        ("${sprTag(srcLabel(k))}<span class=\"spref-x\">", '참고 자료 근거·출처 목록 출처 표시에 srcLabel 적용(sprRefRow)'),
        ("const stRefTxt=s=>`${srcLabel('스토리')} · 게시 ${stWhen(s)} 확인 · 원문 보기`;", '스토리 출처 줄 실명화(stRefTxt: 인스타그램 스토리 · 게시 …)'),
        ("sg=v=>((v&&v.src)||[]).map(x=>`[${rpt(srcLabel(x))}]`).join(' ');", '카카오톡 보고 출처 [ ] 표기에 srcLabel 적용(spKakao sg)'),
        ("${srcLabel('자치 소식')} ${c.feed}·특별 보고 ${c.sp}, 중복 ${c.ov}", '보고 문안 규정 확인 블록 출처별 건수 실명화(ruleFooter)'),
        ("['에브리타임',M.updated_et]", '상세 보고 자료 기준 줄 실명화(srcTimes: 에브리타임)'),
        ("const sprSrcVis=s=>s!=='업무 참고'||sprUnlocked();", '업무 참고 줄 잠금 판정은 원래 자료 값(업무 참고)으로 유지(sprSrcVis)'),
    ):
        if need not in app:
            errs.append(f'app.js: {why} 없음 — {need[:76]}')
    # spText·spTextOne 모두 같은 규칙(srcTimes·ruleFooter·spBody)을 쓰는지
    for _fn, _rx in (('spText', r'const spText=\(\)=>\{(.*?)\n\};'), ('spTextOne', r'const spTextOne=t=>\{(.*?)\n\};')):
        _m = re.search(_rx, app, re.S)
        _seg = _m.group(1) if _m else ''
        if 'srcTimes()' not in _seg or 'ruleFooter(' not in _seg or 'spBody(' not in _seg:
            errs.append(f'app.js: {_fn} 문안이 srcTimes·ruleFooter·spBody를 모두 쓰지 않음 — 출처 표시 규칙 누락')
    # 다른 탭 이름(메뉴)은 그대로
    if '<span class="ntx">자치 소식</span>' not in idx:
        errs.append('index.html: 메뉴 탭 이름 "자치 소식"이 바뀜 — 메뉴·다른 탭 이름은 그대로 둘 것')
    if '<span class="ntx">업무 참고</span>' not in idx:
        errs.append('index.html: 메뉴 탭 이름 "업무 참고"가 바뀜 — 메뉴·다른 탭 이름은 그대로 둘 것')
    # 공개 이용 안내(잠긴 상태)에 에브리타임이 나오지 않아야 함
    _ab_a = idx.find('<dialog id="about"'); _ab_b = idx.find('</dialog>', _ab_a) if _ab_a >= 0 else -1
    if _ab_a >= 0 and _ab_b > _ab_a and '에브리타임' in idx[_ab_a:_ab_b]:
        errs.append('index.html: 이용 안내 공개판에 "에브리타임"이 들어 있음 — 잠긴 상태에서는 실제 출처 이름을 드러내지 말 것')
    # 옛 이름이 특별 보고 출처 표시 위치에 남으면 경고(WARNING)
    for _pat, _why in (
        ("sprTag(L.join('·'))", "특별 보고 출처 글자(sprTags)에 옛 이름을 그대로 출력"),
        ("`스토리 · 게시 ", "스토리 출처 줄(stRefTxt)에 옛 '스토리 · 게시 …' 표시"),
        ("${sprTag(k)}<span class=\"spref-x\">", "참고 자료 근거·출처 목록(sprRefRow)에 옛 이름을 그대로 출력"),
        ("map(x=>`[${rpt(x)}]`)", "카카오톡 보고 출처 [ ] 표기에 옛 이름을 그대로 출력"),
        ("(자치 소식 ${c.feed}·특별 보고 ${c.sp}", "보고 문안 규정 확인 블록(ruleFooter)에 옛 '자치 소식' 표기"),
        ("['내부 참고',M.updated_et]", "상세 보고 자료 기준 줄(srcTimes)에 옛 '내부 참고' 표기"),
        ("'학생자치 주요 사안을 자치 소식·언론·업무 참고·규정과 함께 정리한 보고'", "특별 보고 탭 설명 줄(TDESC.special)에 옛 이름"),
        ("const SPR_LEG=['자치 소식'", "출처 범례 상수(SPR_LEG)에 옛 이름"),
    ):
        if _pat in app:
            warns.append(f'특별 보고·카카오톡 출처 표시에 옛 이름이 남음 — {_why} ({_pat[:56]})')
    gd = _guide_text()
    for _gs in SRC_LABEL_GUIDE_RULES:
        if _gs not in gd:
            errs.append(f'WRITING-GUIDE.md: 특별 보고·카카오톡 출처 실명화 규칙 없음 — "{_gs}"')
    if '28-4. 출처 표시 실명화' not in gd:
        errs.append('WRITING-GUIDE.md: 28-4 출처 표시 실명화 절 없음')
    return errs, warns
