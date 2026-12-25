# -*- coding: utf-8 -*-
"""19장 조문 인용·원문 링크·회칙 준수 표시 — 장별 검사 파일(2026-12-25 4차 최적화).

common.py 의 이름 공간에서 실행됩니다(공통 함수·자료 읽기는 common.py).
구획(# @@SEG)은 원래 실행 순서를 지키기 위한 것이며 common.SEGMENT_ORDER 가 차례로 실행합니다.
실행 입구: check_data.py(자료 검사) · check_full.py(자료+화면·코드).
"""

# @@SEG 1

# ── 상세 보고 재현: 같은 주소는 한 번만 ─────────────────
posts_by_id = {p['id']: p for p in o['posts']}

def detail_urls(t, used, L=None, PL=None):
    urls = []
    for s in ((t.get('deep') or {}).get('sec') or []):
        for l in (s.get('link') or []):
            u = str(l[1]) if isinstance(l, (list, tuple)) and len(l) > 1 else ''
            if u and u not in used:
                used.add(u)
                urls.append(u)
    for p in (L or []):
        u = 'https://www.instagram.com/p/' + p['id'] + '/'
        if u not in used:
            used.add(u)
            urls.append(u)
    for x in (PL or []):
        for l in (x.get('links') or []):
            u = str(l.get('url') or '')
            if u and u not in used:
                used.add(u)
                urls.append(u)
    return urls

def raw_urls(t):
    """복사문에 들어갈 수 있는 주소 전부(중복 제거 전)."""
    L = [posts_by_id[i] for i in (t.get('posts') or []) if i in posts_by_id]
    urls = []
    for s in ((t.get('deep') or {}).get('sec') or []):
        urls += [str(l[1]) for l in (s.get('link') or []) if isinstance(l, (list, tuple)) and len(l) > 1]
    urls += ['https://www.instagram.com/p/' + p['id'] + '/' for p in L]
    for x in pr_hit(t):
        urls += [str(l.get('url') or '') for l in (x.get('links') or []) if l.get('url')]
    return urls

def dup_links(t, w):
    L = [posts_by_id[i] for i in (t.get('posts') or []) if i in posts_by_id]
    used = set()
    d1 = detail_urls(t, used, L, pr_hit(t))
    if len(d1) != len(set(d1)):
        out.append(f'{w}: 이 사안 복사문에 중복 링크')
    # 화면의 중복 제거로도 걸리지 않는(표기만 다른) 같은 주소
    seen = {}
    for u in raw_urls(t):
        k = re.sub(r'^http://', 'https://', u).replace('https://www.', 'https://').rstrip('/')
        if k in seen and seen[k] != u:
            out.append(f'{w}: 표기만 다른 같은 링크 — {u}')
        seen[k] = u

# ── 사실표(facts_key) 교차 검증 ──────────────────────────
def loc_groups(t):
    """요약·심층·카카오톡·언론보도(meta.press)와 보고자료(report) 글을 모은다."""
    L = {'요약': [t.get(k, '') for k in ('gist', 'spread', 'impact')],
         '심층': [x for _, x in deep_texts(t)[1]],
         '카카오톡': [str(x) for x in (t.get('brief') or [])],
         '보고자료': report_strings(t),
         '언론보도': []}
    for x in pr_hit(t):
        L['언론보도'] += [str(x.get('title') or ''), str(x.get('summary') or '')]
        L['언론보도'] += [str(p) for p in (x.get('points') or [])]
    return L

def yt_links(t):
    """사안에서 실제 확인한 유튜브 주소(언론 보도 링크 + 심층 분석 출처)."""
    s = set()
    for x in pr_hit(t):
        for l in (x.get('links') or []):
            if 'youtube.com' in str(l.get('url') or '') or 'youtu.be' in str(l.get('url') or ''):
                s.add(str(l['url']))
    for sec in ((t.get('deep') or {}).get('sec') or []):
        for l in (sec.get('link') or []):
            if len(l) > 1 and ('youtube.com' in str(l[1]) or 'youtu.be' in str(l[1])):
                s.add(str(l[1]))
    return s

# @@SEG 2

for x in o['meta'].get('press', {}).get('items', []):
    w = '언론 보도 ' + (x.get('title') or '')[:24]
    for s in [x.get('title', ''), x.get('summary', '')] + (x.get('points') or []):
        look(w, s)
        private(w, s)
        weekday_check(w, s)
    for l in (x.get('links') or []):
        if not re.match(r'^https?://\S+$', str(l.get('url') or '')):
            out.append(f'{w}: 링크 주소 형식 오류')

# @@SEG 3

# ── 조문 인용·원문 링크·회칙 준수 표시 점검 (2026-12-18 추가) ──
ART_RE = re.compile(r'제\s*(\d+)\s*조')
DISTINCT = ('구분', '별개', '아님', '다름', '다르')
# 대학 규정 이름 → 현행 원문 URL의 seq·historySeq (work/dku/rules/INDEX.md 2026-12-18 확인분과 같은 값)
UNI_RULE_LINKS = [
    ('학칙 시행세칙', 'seq=8&historySeq=3573', r'학칙\s*시행세칙'),
    ('학칙', 'seq=7&historySeq=3599', r'(?<!시행\s)학칙(?!\s*시행세칙)'),
    ('학생생활 규정', 'seq=92&historySeq=400', r'학생생활\s*규정'),
    ('학생자치단체운영 규정', 'seq=93&historySeq=2621', r'학생자치단체운영\s*규정'),
    ('학생상벌 규정', 'seq=94&historySeq=3521', r'학생상벌\s*규정'),
    ('장학금 지급 규정', 'seq=96&historySeq=3551', r'장학금\s*지급\s*규정'),
    ('계약학과 운영에 관한 규정', 'seq=119&historySeq=3406', r'계약학과\s*운영에\s*관한\s*규정'),
    ('인권센터 운영규정', 'seq=336&historySeq=3441', r'인권센터\s*운영\s*규정'),
    ('학생지도위원회 규정', 'seq=211&historySeq=423', r'학생지도위원회\s*규정'),
    ('학생지원총괄위원회 규정', 'seq=482&historySeq=3572', r'학생지원총괄위원회\s*규정'),
    ('장학위원회 규정', 'seq=214&historySeq=2533', r'장학위원회\s*규정'),
    ('등록금심의위원회 규정', 'seq=241&historySeq=2229', r'등록금심의위원회\s*규정'),
    ('위원회 설치규정', 'seq=208&historySeq=3480', r'위원회\s*설치\s*규정'),
]

for t in topics:
    short = (t.get('title') or '')[:18]
    blob = ' '.join(str(t.get(k, '')) for k in ('gist', 'spread', 'impact')) + ' ' + \
           ' '.join(x for _, x in deep_texts(t)[1]) + ' ' + ' '.join(str(x) for x in (t.get('brief') or []))
    seen_distinction = False
    distinct_uses = 0
    for s in sents(blob):
        has_hak, has_council = '학칙' in s, '학생회칙' in s
        if has_hak and has_council and any(k in s for k in DISTINCT):
            seen_distinction = True
            if re.search(r'학생회칙[^.]{0,12}?(?:별개|구분|다른)[^.]{0,12}?학칙', s):
                distinct_uses += 1
        # 학칙/학생회칙 구분은 사안당 처음 한 번만 쓰고, 이후에는 '학칙 제○조'로 축약해 통과시킨다.
        if has_hak and not has_council and not any(k in s for k in DISTINCT):
            if not (seen_distinction and ART_RE.search(s)):
                out.append(f'특별보고 {short}: "학칙"과 "학생회칙" 혼동 — {s[:30]}…')
        if '부결' in s and any(k in s for k in ('총회', '안건', '정족수')):
            out.append(f'특별보고 {short}: "부결" 대신 "미의결"(정족수 미달) 확인 — {s[:30]}…')
        if '투표율' in s and '찬성률' in s:
            out.append(f'특별보고 {short}: 투표율·찬성률 혼용 — {s[:30]}…')
    if distinct_uses > 1:
        out.append(f'특별보고 {short}: "학생회칙과 별개인 학칙" 구분 표현 {distinct_uses}회 — 사안당 처음 한 번만 쓰고 이후에는 "학칙 제○조"로 축약')
    # 징계 조항(학생상벌 규정)은 실제 징계 검토 사안일 때만 — 시국선언 사안에는 넣지 않는다.
    if t.get('kind') in ('시국선언', '학생총회') and ('학생상벌' in blob or '징계' in blob):
        out.append(f'특별보고 {short}: 시국선언·학생총회 사안에 학생상벌 규정·징계 조항 인용 — 실제 징계 검토 사안일 때만 쓸 것')
    # 관심·평시 사안은 인용 조문을 2개 이하로 핵심만 남긴다.
    if t.get('level') in ('관심', '평시'):
        arts = sorted(set(ART_RE.findall(blob)), key=lambda x: int(x))
        if len(arts) > 2:
            out.append(f'특별보고 {short}: 관심 등급인데 조문 {len(arts)}개 인용({", ".join("제" + a + "조" for a in arts)}) — 2개 이하로 줄일 것')
    # 인용한 대학 규정마다 '근거·출처'에 rule.dankook.ac.kr 현행 원문 링크를 붙인다.
    link_urls = ' '.join(str(l[1]) for sec in ((t.get('deep') or {}).get('sec') or [])
                         for l in (sec.get('link') or []) if isinstance(l, (list, tuple)) and len(l) > 1)
    for name, token, pat in UNI_RULE_LINKS:
        if re.search(pat, blob) and token not in link_urls:
            out.append(f'특별보고 {short}: "{name}"을 인용했는데 근거·출처에 원문 링크 없음 — {token}')
    # 회칙은 확인 범위 밖이라는 note 금지(회칙 조문을 확인해 절차 요건을 적는다)
    note = (t.get('deep') or {}).get('note') or ''
    if '확인 범위 밖' in note and ('회칙' in note or '회의록' in note):
        out.append(f'특별보고 {short}: deep.note에 "회칙은 확인 범위 밖" 문구 — 회칙 조문으로 절차 요건을 확인해 기재할 것')
    _has_cnu = any('학생회칙' in str(a) for d in (t.get('rule_detail') or []) if isinstance(d, dict) for a in (d.get('articles') or []))
    if t.get('kind') in ('시국선언', '학생총회') and '학생회칙' not in blob and not _has_cnu:
        out.append(f'특별보고 {short}: 시국선언·학생총회 사안에 학생회칙상 절차 요건(연합 발의·결의, 회의록 공시 등) 기재 없음')

# @@SEG 4

# 게시물 회칙 준수 표시: 회계·결산·의결·선거·회의록 게시물에만, 판정 라벨·확인처·요약 끝 한 줄 형식.
# 같은 사안의 게시물이 여러 개면 공식 공고 등 대표 게시물 하나에만 판정을 붙이고, 나머지 게시물은 rule_dup_of에 대표 게시물 ID를 적는다(2026-12-18).
RULE_EVIDENCE = re.compile(r'회계|결산|의결|선거|회의록|당선|투표')

def rule_row(p):
    for f in (p.get('facts') or []):
        if isinstance(f, (list, tuple)) and len(f) > 1 and str(f[0]) == '회칙 준수':
            return f
    return None

posts_by_id = {str(p.get('id')): p for p in o.get('posts', [])}
for p in o.get('posts', []):
    pid = p.get('id')
    title = str(p.get('title') or '')
    cat = p.get('cat')
    has_row = rule_row(p) is not None
    dup_of = str(p.get('rule_dup_of') or '').strip()
    dark_zone = '인사' in title and not RULE_EVIDENCE.search(title + ' ' + str(p.get('sum') or ''))
    eligible = (cat in ('회계·의결', '선거') and not dark_zone) or (cat not in ('행사', '공간·생활', '모집', '학사', '시국선언') and bool(RULE_EVIDENCE.search(title)))
    if dup_of:
        target = posts_by_id.get(dup_of)
        if target is None or dup_of == str(pid):
            out.append(f"게시물 {pid} {title[:18]}: rule_dup_of({dup_of})가 가리키는 대표 게시물이 없음")
        elif rule_row(target) is None:
            out.append(f"게시물 {pid} {title[:18]}: 같은 사안 대표 게시물 {dup_of}에 '회칙 준수' 판정이 없음")
        elif str(target.get('rule_dup_of') or '').strip():
            out.append(f"게시물 {pid} {title[:18]}: rule_dup_of가 다른 중복 게시물 {dup_of}를 가리킴 — 대표 게시물을 지정할 것")
        if has_row:
            out.append(f"게시물 {pid} {title[:18]}: 같은 사안 대표 게시물({dup_of})이 있는데 중복 게시물에도 '회칙 준수' 판정이 있음 — 대표 게시물 하나에만")
    if has_row and not eligible:
        out.append(f"게시물 {pid} {title[:18]}: 회계·결산·의결·선거·회의록 게시물이 아닌데 '회칙 준수' 표시가 있음")
    if cat in ('회계·의결', '선거') and not dark_zone and not has_row and not dup_of:
        out.append(f"게시물 {pid} {title[:18]}: '{cat}' 게시물인데 회칙상 공시 기한·절차 준수 여부(사실표 '회칙 준수') 표시 없음")
    if has_row:
        row = rule_row(p)
        w2 = f'게시물 {pid} {title[:18]}/회칙 준수'
        label = judge_check(w2, row[1])
        deadline_check(w2, row[1], label, p)
        ss = jsents(p.get('sum') or '')
        last = ss[-1] if ss else ''
        m2 = JUDGE_RE.match(last.strip())
        if not m2:
            out.append(f'{w2}: 요약 끝 한 줄이 판정 라벨로 시작하지 않음 — "{last[:30]}…"')
        elif label and m2.group(1) != label:
            out.append(f'{w2}: 사실표 판정 "{label}"과 요약 끝 한 줄 판정 "{m2.group(1)}"이 다름')
        elif m2:
            deadline_check(w2 + ' 요약', last, m2.group(1), p)

# @@SEG 5

# 언론 보도: 같은 주소를 두 항목에 중복 등록하지 않는다.
u_owner = {}
for x in o.get('meta', {}).get('press', {}).get('items', []):
    for l in (x.get('links') or []):
        u = str(l.get('url') or '')
        if not u:
            continue
        if u in u_owner and u_owner[u] != x.get('title'):
            out.append(f'언론 보도: 같은 링크를 두 항목에 중복 등록 — {u}')
        u_owner[u] = x.get('title')
