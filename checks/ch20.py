# -*- coding: utf-8 -*-
"""20장 조문표(rule_facts.json)와 기한 자동 계산 — 장별 검사 파일(2026-12-25 4차 최적화).

common.py 의 이름 공간에서 실행됩니다(공통 함수·자료 읽기는 common.py).
구획(# @@SEG)은 원래 실행 순서를 지키기 위한 것이며 common.SEGMENT_ORDER 가 차례로 실행합니다.
실행 입구: check_data.py(자료 검사) · check_full.py(자료+화면·코드).
"""

# @@SEG 1

# ── 조문표(rule_facts.json) 교차 검증·기한 자동 계산 (2026-12-18 저녁 추가) ──
RF_PATH = os.path.join(HERE, 'rule_facts.json')
RULE_FACTS = {'rules': [], 'entries': []}
if not os.path.exists(RF_PATH):
    out.append('rule_facts.json 없음 — data.js가 인용한 조문과 핵심 수치를 대조할 조문표가 필요하다')
else:
    try:
        RULE_FACTS = json.load(open(RF_PATH, encoding='utf8'))
    except Exception as e:
        out.append(f'rule_facts.json 형식 오류 — {e}')
RF_ENTRIES = [e for e in (RULE_FACTS.get('entries') or []) if isinstance(e, dict)]

RULE_NAME_PATTERNS = [
    ('학생자치단체운영 규정', re.compile(r'학생자치단체운영\s*규정')),
    ('학생생활 규정', re.compile(r'학생생활\s*규정')),
    ('학생상벌 규정', re.compile(r'학생상벌\s*규정')),
    ('장학금 지급 규정', re.compile(r'장학금\s*지급\s*규정')),
    ('계약학과 운영에 관한 규정', re.compile(r'계약학과\s*운영에\s*관한\s*규정')),
    ('인권센터 운영규정', re.compile(r'인권센터\s*운영\s*규정')),
    ('학생지도위원회 규정', re.compile(r'학생지도위원회\s*규정')),
    ('학생지원총괄위원회 규정', re.compile(r'학생지원총괄위원회\s*규정')),
    ('학칙', re.compile(r'(?<!시행\s)학칙(?!\s*시행세칙)')),
    ('학생회칙', re.compile(r'(?<!총)학생회칙|(?<!학생)(?<!총)회칙')),
]
CIRCLED = '①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳'
ART_REF_RE = re.compile(r'제\s*(\d+)\s*조(?:\s*(?:제\s*)?(\d+)\s*호|\s*([' + CIRCLED + r'])|\s*제\s*(\d+)\s*항)?')

def iter_data_strings(x, path=''):
    """data.js의 모든 글(암호문 et_enc 제외)을 경로와 함께 돌려준다."""
    if isinstance(x, dict):
        for k, v in x.items():
            if k in ('et_enc', 'staff_enc'):
                continue
            yield from iter_data_strings(v, f'{path}.{k}' if path else f'.{k}')
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from iter_data_strings(v, f'{path}[{i}]')
    elif isinstance(x, str):
        yield path or '.', x

def rule_sent_spans(s):
    """날짜(12.8.) 뒤 공백은 문장 경계로 보지 않고 문장 구간을 돌려준다."""
    raw = str(s or '')
    masked = re.sub(r'(\d{1,4}\.\d{1,2}\.)(?=\s|$)', lambda m: m.group(1).replace('.', '\ue000'), raw)
    spans, st = [], 0
    for m in re.finditer(r'(?<=[.!?])\s+', masked):
        spans.append((st, m.start()))
        st = m.end()
    spans.append((st, len(raw)))
    return [(a, b) for a, b in spans if raw[a:b].strip()]

def norm_num(s):
    return re.sub(r'[^\d./]', '', str(s or ''))

def check_rule_refs():
    """인용 조문 번호가 조문표에 있는지, 같은 문장의 핵심 수치가 조문표와 같은지 본다."""
    if not RF_ENTRIES:
        return
    for path, s in iter_data_strings(o):
        for a, b in rule_sent_spans(s):
            sent = s[a:b]
            for m in ART_REF_RE.finditer(sent):
                no = int(m.group(1))
                sub = None
                if m.group(2):
                    sub = f'{m.group(2)}호'
                elif m.group(3):
                    sub = m.group(3)
                elif m.group(4):
                    n = int(m.group(4))
                    sub = CIRCLED[n - 1] if 1 <= n <= 20 else f'제{n}항'
                cited = re.sub(r'\s+', '', m.group(0))
                prefix = s[:a] + sent[:m.start()]
                best = None
                for name, pat in RULE_NAME_PATTERNS:
                    for mm in pat.finditer(prefix):
                        if best is None or mm.end() > best[0]:
                            best = (mm.end(), name)
                rule = best[1] if best else None

                def _match(e):
                    return e.get('article_no') == no and (sub is None or sub in (e.get('subs') or []))

                cands = [e for e in RF_ENTRIES if _match(e) and (rule is None or e.get('rule') == rule)]
                if not cands and rule is None:
                    cands = [e for e in RF_ENTRIES if _match(e)]
                if not cands:
                    if rule:
                        out.append(f'data.js {path}: 조문표(rule_facts.json)에 없는 조문 — {rule} {cited} (원문 확인 후 조문표에 등록할 것)')
                    else:
                        out.append(f'data.js {path}: 조문표(rule_facts.json)에 없는 조문 — {cited} (규정명을 함께 적거나 조문표에 등록할 것)')
                    continue
                names = sorted({str(e.get('rule')) for e in cands})
                if len(names) > 1:
                    out.append(f'data.js {path}: 조문의 규정명을 가릴 수 없음 — {cited} ({"/".join(names)})')
                for e in cands:
                    for nc in (e.get('numeric_checks') or []):
                        pat, expect = nc.get('pattern'), nc.get('expect')
                        if not pat or expect is None:
                            continue
                        try:
                            for mm in re.finditer(pat, sent):
                                got = next((g for g in mm.groups() if g is not None), None)
                                if got is None:
                                    continue
                                if norm_num(got) != norm_num(expect):
                                    msg = (f'data.js {path}: 조문 핵심 수치 불일치 — {e.get("rule")} {e.get("article")} '
                                           f'{nc.get("label") or "핵심 수치"}: "{mm.group(0)}"인데 조문표는 {expect}')
                                    if msg not in out:
                                        out.append(msg)
                        except re.error:
                            out.append(f'rule_facts.json: 정규식 오류 — {pat}')

check_rule_refs()

# 기한 판정 자동 계산: 회의일·게시일(제7조② 회의록 7일 이내 공시), 투표일(제105조 선거시기 11월)
MD_TOKEN_S = r'(?:20\d{2}\.\s*)?\d{1,2}\.\s*\d{1,2}\.|\d{1,2}\s*월\s*\d{1,2}\s*일'

def md_dates(s):
    """'11.11.'과 '11월 11일' 표기를 기준일과 같은 해 기준 날짜로 뽑는다."""
    res = set()
    raw = str(s or '')
    for m in re.finditer(r'(?:20(\d{2})[.\s]*)?(\d{1,2})\.\s*(\d{1,2})\.', raw):
        mo, da = int(m.group(2)), int(m.group(3))
        if not (1 <= mo <= 12 and 1 <= da <= 31):
            continue
        yy = 2000 + int(m.group(1)) if m.group(1) else RY + (1 if mo < RM - 6 else 0)
        try:
            res.add(datetime.date(yy, mo, da))
        except ValueError:
            pass
    for m in re.finditer(r'(\d{1,2})\s*월\s*(\d{1,2})\s*일', raw):
        mo, da = int(m.group(1)), int(m.group(2))
        if not (1 <= mo <= 12 and 1 <= da <= 31):
            continue
        yy = RY + (1 if mo < RM - 6 else 0)
        try:
            res.add(datetime.date(yy, mo, da))
        except ValueError:
            pass
    return sorted(res)

def deadline_check(where, text, label, post=None):
    """판정 라벨과 날짜 계산이 어긋나면 실패. 기준 날짜를 찾을 수 없으면 판단하지 않는다."""
    if not label:
        return
    text = str(text or '')
    # 1) 학생회칙 제7조② 회의록 7일 이내 공시
    if re.search(r'제\s*7\s*조\s*②', text) or ('회의록' in text and '7일' in text and '이내' in text):
        meet, pub = [], []
        for m in re.finditer(r'(?:총회일|회의일|총회\s*개최일|개최일)\s*\(?\s*(?:은|는|이|:)?\s*(' + MD_TOKEN_S + r')', text):
            meet += md_dates(m.group(1))
        for pat in (r'게시일\s*\(?\s*(?:은|는|이|:)?\s*(' + MD_TOKEN_S + r')',
                    r'(' + MD_TOKEN_S + r')\s*(?:에|\.)?\s*(?:게시|공개)',
                    r'(' + MD_TOKEN_S + r')\s*(?:이|가)?\s*게시(?:돼|됨|일|한|하)?'):
            for m in re.finditer(pat, text):
                pub += md_dates(m.group(1))
        if post is not None:
            for f in (post.get('facts') or []):
                if not (isinstance(f, (list, tuple)) and len(f) > 1):
                    continue
                k = str(f[0])
                if any(x in k for x in ('총회일', '회의일', '개최일')):
                    meet += md_dates(f[1])
                if '게시' in k:
                    pub += md_dates(f[1])
            if not pub:
                try:
                    pub = [datetime.date.fromisoformat(str(post.get('at') or '')[:10])]
                except ValueError:
                    pass
        meet, pub = sorted(set(meet)), sorted(set(pub))
        if meet and pub:
            overdue, ontime = [], []
            for md in meet:
                for pd in pub:
                    d = (pd - md).days
                    (overdue if d > 7 else ontime).append((md, pd, d))
            if label == '기한 초과 의심' and ontime:
                md, pd, d = ontime[0]
                msg = (f'{where}: 기한 자동 계산 — 회의일 {md.isoformat()} → 게시일 {pd.isoformat()} ({d}일, 7일 이내)인데 '
                       f'판정이 [기한 초과 의심] — [기한 초과 의심]이 아니어야 함')
                if msg not in out:
                    out.append(msg)
            elif label != '기한 초과 의심' and overdue:
                md, pd, d = overdue[0]
                msg = (f'{where}: 기한 자동 계산 — 회의일 {md.isoformat()} → 게시일 {pd.isoformat()} ({d}일, 7일 초과)인데 '
                       f'판정이 [{label}] — [기한 초과 의심]이어야 함')
                if msg not in out:
                    out.append(msg)
    # 2) 학생회칙 제105조 선거시기(임기년도 전년 11월 중)
    if re.search(r'제\s*105\s*조', text) or '선거시기' in text:
        ed = []
        for pat in (r'(' + MD_TOKEN_S + r')\s*(?:\([월화수목금토]\))?\s*(?:에|\.)?\s*(?:치러|실시|거행|투표)',
                    r'(?:선거|투표)[^.\n]{0,20}?(?:실시|치러|거행)[^.\n]{0,10}?(' + MD_TOKEN_S + r')',
                    r'(?:선거일|투표일)\s*\(?\s*(' + MD_TOKEN_S + r')'):
            for m in re.finditer(pat, text):
                ed += md_dates(m.group(1))
        terms = [int(x) for x in re.findall(r'(20\d{2})\s*학년도', text)]
        if post is not None:
            for f in (post.get('facts') or []):
                if not (isinstance(f, (list, tuple)) and len(f) > 1):
                    continue
                k = str(f[0])
                if any(x in k for x in ('투표', '선거일', '선거')):
                    ed += md_dates(f[1])
                terms += [int(x) for x in re.findall(r'(20\d{2})\s*학년도', str(f[1]))]
        ed = sorted(set(ed))
        if ed:
            term = max(terms) if terms else max(ed).year + (1 if max(ed).month >= 7 else 0)
            limit = datetime.date(term - 1, 11, 30)
            late = [d for d in ed if d > limit]
            ontime = [d for d in ed if d <= limit]
            if label == '기한 초과 의심' and ontime:
                d = ontime[-1]
                msg = (f'{where}: 선거시기 자동 계산 — {term}학년도 선거 기준 {term - 1}년 11월, 실제 투표일 {d.isoformat()}은 '
                       f'시기 안인데 판정이 [기한 초과 의심] — [기한 초과 의심]이 아니어야 함')
                if msg not in out:
                    out.append(msg)
            elif label != '기한 초과 의심' and late:
                d = late[0]
                msg = (f'{where}: 선거시기 자동 계산 — {term}학년도 선거 기준 {term - 1}년 11월을 넘긴 실제 투표일 {d.isoformat()}인데 '
                       f'판정이 [{label}] — [기한 초과 의심]이어야 함')
                if msg not in out:
                    out.append(msg)

# 특별보고 3건: 규정 적용 항목은 판정 라벨로 시작하고, 라벨 항목은 모두 형식·2문장 이내를 지킨다.
# 보고자료 형식 사안은 판정 라벨을 규정 쟁점 표(judge)와 규정 상세(rule_detail.judge)에만 두고, deep.sec에는 옛 규정 판정 절을 두지 않는다(#10581).
for t in topics:
    short = (t.get('title') or '')[:18]
    secs, _ = deep_texts(t)
    _R0 = t.get('report') if isinstance(t.get('report'), dict) else {}
    _D0 = _R0.get('detail') if isinstance(_R0.get('detail'), dict) else {}
    if isinstance(_D0.get('ruleTable'), list) and _D0.get('ruleTable'):
        _left = 0
        for s in secs:
            for x in (s.get('p') or []) + (s.get('li') or []):
                if JUDGE_RE.match(str(x or '').strip()):
                    _left += 1
            for r in (s.get('tl') or []):
                if isinstance(r, (list, tuple)) and len(r) == 2 and JUDGE_RE.match(str(r[1] or '').strip()):
                    _left += 1
        if _left or any((s.get('t') or '') == '규정 판정' for s in secs):
            out.append(f'특별보고 {short}: deep.sec에 옛 규정 판정 절/판정 라벨 항목이 남아 있음 — 규정 상세(rule_detail)로 옮기고 지울 것')
        continue
    items = []
    for s in secs:
        for x in (s.get('p') or []) + (s.get('li') or []):
            items.append((s.get('t'), str(x)))
        for r in (s.get('tl') or []):
            if isinstance(r, (list, tuple)) and len(r) == 2:
                items.append((s.get('t'), str(r[1])))
    n_label = 0
    has_apply = False
    for sname, x in items:
        xt = x.strip()
        if JUDGE_RE.match(xt):
            n_label += 1
            lb = judge_check(f'특별보고 {short}/{sname}', xt)
            deadline_check(f'특별보고 {short}/{sname}', xt, lb)
            if '규정 적용' in xt:
                has_apply = True
        elif '규정 적용' in xt:
            out.append(f'특별보고 {short}/{sname}: 규정 적용 항목이 판정 라벨로 시작하지 않음 — "{xt[:30]}…"')
    if not has_apply:
        out.append(f'특별보고 {short}: 판정 라벨이 붙은 "규정 적용" 항목 없음')
    if n_label == 0:
        out.append(f'특별보고 {short}: 규정 판정 라벨([이상 없음]·[확인 필요]·[기한 초과 의심]) 항목 없음')
