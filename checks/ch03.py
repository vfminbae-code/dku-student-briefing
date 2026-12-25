# -*- coding: utf-8 -*-
"""3장 정확성 — 사실표·수치·날짜·경과일·시제 — 장별 검사 파일(2026-12-25 4차 최적화).

common.py 의 이름 공간에서 실행됩니다(공통 함수·자료 읽기는 common.py).
구획(# @@SEG)은 원래 실행 순서를 지키기 위한 것이며 common.SEGMENT_ORDER 가 차례로 실행합니다.
실행 입구: check_data.py(자료 검사) · check_full.py(자료+화면·코드).
"""

# @@SEG 1

def fk_check(t, w, locs):
    fk = t.get('facts_key')
    if not isinstance(fk, dict) or not fk:
        out.append(f'{w}: facts_key(사실표) 없음 — 발언자별 발언·요구 대상·채널 수·건수·기준일을 저장할 것')
        return
    for k in ('asof', 'counts', 'channel', 'targets', 'speakers'):
        if k not in fk:
            out.append(f'{w}: facts_key.{k} 없음')
    # 1) 기준일
    asof = str(fk.get('asof') or '')[:10]
    try:
        ad = datetime.date.fromisoformat(asof)
    except ValueError:
        ad = None
        out.append(f'{w}: facts_key.asof 형식 오류 "{asof}"')
    if ad:
        for ln, items in locs.items():
            for s in items:
                for m in re.finditer(r'(?:20\d{2}[.\s]*)?(\d{1,2})\.\s*(\d{1,2})\.\s*기준', str(s)):
                    if (int(m.group(1)), int(m.group(2))) != (ad.month, ad.day):
                        out.append(f'{w}/{ln}: 기준일 "{m.group(0)}" 불일치 — 사실표 {ad.isoformat()}')
    # 2) 건수
    for c in (fk.get('counts') or []):
        unit = str(c.get('unit') or '건')
        val = c.get('value')
        near = c.get('near') or []
        exc = c.get('except') or []
        for ln, items in locs.items():
            for s in items:
                for x in sents(s):
                    if not any(n in x for n in near) or any(e in x for e in exc):
                        continue
                    for m in re.finditer(r'(\d[\d,]*)\s*' + re.escape(unit), x):
                        n = int(m.group(1).replace(',', ''))
                        if n != val:
                            out.append(f'{w}/{ln}: {c.get("name") or "건수"} "{m.group(0)}" — 사실표 {val}{unit}')
    # 3) 채널 수(「이상」 포함) — meta.press 제목·요약도 함께 본다
    fk_yt = (fk.get('channel') or {}).get('youtube')
    ytn = len(yt_links(t))
    for ln, items in locs.items():
        for s in items:
            for m in re.finditer(r'(?:유튜브\s*(\d+)\s*개|(\d+)\s*개\s*유튜브)\s*채널(?:\s*(?:이상|이상에서))?', str(s)):
                n = int(m.group(1) or m.group(2))
                if isinstance(fk_yt, int) and n != fk_yt:
                    out.append(f'{w}/{ln}: "유튜브 {n}개 채널" — 사실표 {fk_yt}개')
                if n > ytn:
                    out.append(f'{w}/{ln}: "유튜브 {n}개 채널"인데 확인한 유튜브 링크 {ytn}건')
    # 4) 요구 대상
    tg = fk.get('targets') or {}
    tl = [str(x) for x in (tg.get('list') or []) if str(x).strip()]
    if tl:
        for ln in (tg.get('where') or ['요약', '심층', '카카오톡']):
            blob = ' '.join(str(x) for x in locs.get(ln, []))
            miss = [x for x in tl if not re.search(re.escape(x) + r'(?!장)', blob)]
            if miss:
                out.append(f'{w}/{ln}: 요구 대상 누락({", ".join(miss)}) — 사실표 {"/".join(tl)}')
        for ln, items in locs.items():
            for s in items:
                for m in re.finditer(r'(\d+)\s*곳', str(s)):
                    a, b = max(0, m.start() - 25), min(len(str(s)), m.end() + 25)
                    ctx = str(s)[a:b]
                    if any(k in ctx for k in ('요구', '대상', '기관', '소명', '헌법재판소', '정치권')):
                        if int(m.group(1)) != len(tl):
                            out.append(f'{w}/{ln}: "요구 대상 {m.group(1)}곳" — 사실표 대상 {len(tl)}개({"/".join(tl)})')
    # 5) 발언자별 발언
    for sp in (fk.get('speakers') or []):
        owner = str(sp.get('name') or '')
        owns = [str(x) for x in (sp.get('owns') or []) if str(x).strip()]
        mis = [str(x) for x in (sp.get('misattribute') or []) if str(x).strip()]
        for ln, items in locs.items():
            blob = ' '.join(str(x) for x in items)
            for kw in owns:
                if kw not in blob:
                    continue
                if owner and owner not in blob:
                    out.append(f'{w}/{ln}: "{kw}" 발언에 발언자 "{owner}" 표기 없음')
                for bad in mis:
                    for m in re.finditer(re.escape(bad) + r'[^.]{0,30}' + re.escape(kw), blob):
                        tail = blob[m.end():m.end() + 30]
                        if re.search(r'발언|취지|말했|주장|발언함|이야기', tail):
                            out.append(f'{w}/{ln}: "{kw}" 발언을 "{bad}"으로 잘못 붙임 — 사실표 발언자는 {owner}')
    # 6) 한 번만 쓸 문구
    for ph in (fk.get('phrases_once') or []):
        pats = [str(p) for p in (ph.get('patterns') or [])]
        if not pats and ph.get('phrase'):
            pats = [re.escape(str(ph['phrase']))]
        mx = int(ph.get('max') or 1)
        blob = ' '.join(str(x) for k in ('요약', '심층', '카카오톡') for x in locs.get(k, []))
        hits = sum(len(re.findall(p, blob)) for p in pats)
        if hits > mx:
            out.append(f'{w}: "{ph.get("name") or pats[0]}" 내용 {hits}회 반복(최대 {mx}회) — 요약 한 곳에만 남길 것')

# ── 조회수·찬성률 교차 검증(facts_key.views·rates) ────────
def metric_check(t, w, locs):
    """글에 적은 조회수·찬성률·찬성·반대 표가 사실표와 다르면 실패(2026-12-18 추가)."""
    fk = t.get('facts_key') or {}
    views = [v for v in (fk.get('views') or []) if isinstance(v, dict) and v.get('name')]
    rates = [r for r in (fk.get('rates') or []) if isinstance(r, dict) and r.get('rate') is not None]
    if not views and not rates:
        for ln, items in locs.items():
            for s in items:
                if re.search(r'조회수[^0-9]{0,6}[\d,]+', str(s)):
                    out.append(f'{w}/{ln}: 조회수 수치를 썼는데 facts_key.views(기준값) 없음 — 사실표 없이 쓴 수치는 검증할 수 없음')
                    break
        return
    for ln, items in locs.items():
        for s in items:
            for x in sents(s):
                if views:
                    at = sorted((x.find(v['name']), i) for i, v in enumerate(views) if v['name'] in x)
                    for k, (pos, i) in enumerate(at):
                        v = views[i]
                        end = at[k + 1][0] if k + 1 < len(at) else len(x)
                        seg = x[pos + len(v['name']):end]
                        val = int(v['value'])
                        tol = max(50, val * 0.05) if v.get('approx') else 0
                        for m in re.finditer(r'(?:약\s*)?([\d,]+)\s*회', seg):
                            n = int(m.group(1).replace(',', ''))
                            if abs(n - val) > tol:
                                out.append(f'{w}/{ln}: {v["name"]} 조회수 "{m.group(0)}" — 사실표 {val}회')
                    if '최대' in x and '회' in x and not at:
                        mxv = max(views, key=lambda v: int(v['value']))
                        mx = int(mxv['value'])
                        tol = max(50, mx * 0.05) if mxv.get('approx') else 0
                        for m in re.finditer(r'최대\s*(?:약\s*)?([\d,]+)\s*회', x):
                            n = int(m.group(1).replace(',', ''))
                            if abs(n - mx) > tol:
                                out.append(f'{w}/{ln}: 최대 조회수 "{m.group(0)}" — 사실표 최대 {mx}회')
                if rates:
                    rs = [float(r['rate']) for r in rates]
                    for m in re.finditer(r'찬성률[은는]?\s*(\d+(?:\.\d+)?)\s*~\s*(\d+(?:\.\d+)?)\s*%', x):
                        lo, hi = float(m.group(1)), float(m.group(2))
                        if abs(lo - min(rs)) > 0.005 or abs(hi - max(rs)) > 0.005:
                            out.append(f'{w}/{ln}: 찬성률 범위 "{m.group(0)}" — 사실표 {min(rs)}~{max(rs)}%')
                    for m in re.finditer(r'찬성률[은는]?\s*(\d+(?:\.\d+)?)\s*%', x):
                        val = float(m.group(1))
                        hit = [r for r in rates if abs(float(r['rate']) - val) < 0.005]
                        if not hit:
                            out.append(f'{w}/{ln}: 찬성률 "{m.group(0)}" — 사실표 {"/".join(str(r["rate"]) for r in rates)}%')
                            continue
                        r = hit[0]
                        for m2 in re.finditer(r'찬성\s*(\d[\d,]*)\s*표', x):
                            if int(m2.group(1).replace(',', '')) != int(r['yes']):
                                out.append(f'{w}/{ln}: "{m2.group(0)}" — 사실표 {r.get("name") or "안건"} 찬성 {r["yes"]}표')
                    for m2 in re.finditer(r'반대\s*(\d[\d,]*)\s*표', x):
                            if int(m2.group(1).replace(',', '')) != int(r['no']):
                                out.append(f'{w}/{ln}: "{m2.group(0)}" — 사실표 {r.get("name") or "안건"} 반대 {r["no"]}표')
    if views:
        mxv = max(views, key=lambda v: int(v['value']))
        mx = int(mxv['value'])
        tol = max(50, mx * 0.05) if mxv.get('approx') else 0
        for m in re.finditer(r'최대\s*(?:약\s*)?([\d,]+)\s*회', str(t.get('change_detail') or '')):
            n = int(m.group(1).replace(',', ''))
            if abs(n - mx) > tol:
                out.append(f'{w}/변동 문구: 최대 조회수 "{m.group(0)}" — 사실표 최대 {mx}회')

def topic_strings(x):
    """특별보고 사안에 담긴 모든 글(facts_key 제외)."""
    if isinstance(x, dict):
        for k, v in x.items():
            if k == 'facts_key':
                continue
            yield from topic_strings(v)
    elif isinstance(x, list):
        for v in x:
            yield from topic_strings(v)
    elif isinstance(x, str):
        yield x

def topic_like_check(t, w, locs):
    """특별보고 본문의 좋아요 수(합계·기구별·단독 문구)를 연결 게시물 likes와 대조한다(2026-12-18 보강)."""
    ids = [str(i) for i in (t.get('posts') or []) if str(i) in posts_by_id]
    if not ids:
        return
    plist = [posts_by_id[i] for i in ids]
    likes = [int(p.get('likes') or 0) for p in plist]
    actual = sum(likes)
    if actual <= 0:
        return
    # 게시물별 기구 별칭: 계정 표시명 전체와 낱말(예: '총학생회 LOU:D' → 총학생회·LOU:D)
    alias = []
    for p in plist:
        al = set()
        for h in (p.get('acc') or []):
            nm = NAMES.get(h) or ''
            if nm:
                al.add(nm)
                al |= {x for x in re.split(r'\s+', nm) if len(x) >= 2}
        if al:
            alias.append((p, al))
    def approx_tol(ref):
        return max(50, ref * 0.01)
    def _sent_spans(s):
        masked = re.sub(r'(\d{1,4}\.\d{1,2}\.)(?=\s|$)', lambda mm: mm.group(1).replace('.', '\ue000'), str(s))
        spans, st = [], 0
        for mm in re.finditer(r'(?<=[.!?])\s+', masked):
            spans.append((st, mm.start()))
            st = mm.end()
        spans.append((st, len(str(s))))
        return [(a, b) for a, b in spans if str(s)[a:b].strip()]
    for s in topic_strings(t):
        s = str(s)
        for sm in re.finditer(r'좋아요', s):
            sa, sb = 0, len(s)
            for a, b in _sent_spans(s):
                if a <= sm.start() < b:
                    sa, sb = a, b
                    break
            sent = s[sa:sb]
            nxt_off = sent.find('좋아요', sm.start() - sa + 1)
            clause = sent[sm.start() - sa: nxt_off if nxt_off > 0 else len(sent)][:180]
            for nm in re.finditer(r'(?:약\s*)?([\d,]+)\s*(?:건|개)', clause):
                seg_start = max(0, clause.rfind(',', 0, nm.start()) + 1)
                seg = clause[seg_start:nm.start()]
                if any(k in seg for k in ('댓글', '조회', '참여', '신청', '인원', '표 ', '곳')):
                    continue
                val = int(nm.group(1).replace(',', ''))
                phrase = (seg.strip() + ' ' + nm.group(0)).strip()
                full_pre = clause[:nm.start()]
                is_total = '합계' in full_pre
                approx = '약' in nm.group(0) or '약' in seg
                hit = None
                if not is_total:
                    for p, al in alias:
                        for a in al:
                            k = seg.rfind(a)
                            if k >= 0 and (hit is None or k > hit[0]):
                                hit = (k, p)
                    if hit is None:
                        ctx_before = s[max(0, sm.start() - 80):sm.start()]
                        for p, al in alias:
                            for a in al:
                                k = ctx_before.rfind(a)
                                if k >= 0 and (hit is None or k > hit[0]):
                                    hit = (k, p)
                if hit:
                    p = hit[1]
                    ref = int(p.get('likes') or 0)
                    tol = approx_tol(ref) if approx else 0
                    if abs(val - ref) > tol:
                        org = NAMES.get((p.get('acc') or [''])[0], p['id'])
                        out.append(f'{w}: 좋아요 수 "{phrase}" — {org} 게시물({p["id"]}) likes {ref}건과 불일치')
                    continue
                if is_total:
                    tol = approx_tol(actual)
                    if abs(val - actual) > tol:
                        out.append(f'{w}: 좋아요 합계 "{phrase}" — 연결 게시물 likes 합계 {actual}건과 불일치')
                    continue
                # 기구명 없는 단독 문구: 합계 또는 개별 게시물 likes 어느 쪽과도 맞지 않으면 실패
                tol = approx_tol(actual) if approx else 0
                if abs(val - actual) <= tol or val in likes:
                    continue
                out.append(f'{w}: 좋아요 수 "{phrase}" — 연결 게시물 likes 합계 {actual}건'
                           f'(개별 {"/".join(str(x) for x in likes)}건)과 불일치')

# ── 기간 지난 게시물 요약의 현재형 금지 (2026-12-19) ──
# 마감·기간이 지난 게시물 요약에 '접수 중·배부 중·모집 중·진행 중·개방 중' 같은 현재형이 남으면 실패.
_CUR_TENSE = re.compile(r'(접수|배부|모집|진행|개방|운영|신청|판매)\s*중')
_MD_FULL = re.compile(r'(?:(20\d{2})\.\s*)?(\d{1,2})\s*\.\s*(\d{1,2})\s*\.?|(\d{1,2})\s*월\s*(\d{1,2})\s*일|~\s*(\d{1,2})\s*\.')
def _post_dates(txt, y0=REFD.year):
    outd, last_m = [], None
    for m in _MD_FULL.finditer(str(txt or '')):
        try:
            if m.group(6):
                if last_m is None: continue
                outd.append(datetime.date(y0, last_m, int(m.group(6)))); continue
            y = int(m.group(1) or y0)
            mo = int(m.group(2) or m.group(4)); dd = int(m.group(3) or m.group(5))
            outd.append(datetime.date(y, mo, dd)); last_m = mo
        except ValueError:
            pass
    return outd
for _p in o.get('posts', []):
    _mm = _CUR_TENSE.search(str(_p.get('sum') or ''))
    if not _mm:
        continue
    _all = _post_dates(_p.get('sum'))
    for _f in (_p.get('facts') or []):
        if isinstance(_f, (list, tuple)) and len(_f) > 1:
            _all += _post_dates(_f[1])
    for _e in (_p.get('ev') or []):
        for _k in ('s', 'e'):
            try:
                _all.append(datetime.date.fromisoformat(str(_e.get(_k))[:10]))
            except (ValueError, TypeError):
                pass
    if not _all:
        continue
    _expired = max(_all) < REFD
    if not _expired and _mm.group(1) in ('접수', '모집', '신청'):
        _dl = []
        for _f in (_p.get('facts') or []):
            if isinstance(_f, (list, tuple)) and len(_f) > 1 and re.search(r'기간|신청|접수|모집|서류|마감|수령|납부', str(_f[0])):
                _dl += _post_dates(_f[1])
        if _dl and max(_dl) < REFD:
            _expired = True
    if _expired:
        out.append(f"게시물 '{str(_p.get('title') or '')[:20]}'(기준일 {REF}): 기간이 지난 게시물 요약에 현재형 '{_mm.group(0)}' — '~함·~했음' 등 지난 사실로 정리할 것")

# @@SEG 2

# ── 경과일·회의ㆍ행사 날짜 사실표 교차 검증 (2026-12-18 저녁 추가) ──
_DATE_TOK = re.compile(r'(?:20(?P<y>\d{2})[.\s]*)?(?P<m>\d{1,2})\.\s*(?P<d>\d{1,2})\.|(?P<m2>\d{1,2})\s*월\s*(?P<d2>\d{1,2})\s*일')

def date_spans(s):
    """날짜 토큰 (시작, 끝, date) 목록. '12.8.'과 '12월 8일'을 모두 읽는다."""
    raw = str(s or '')
    res = []
    for m in _DATE_TOK.finditer(raw):
        if m.group('m'):
            mo, da = int(m.group('m')), int(m.group('d'))
            yy = 2000 + int(m.group('y')) if m.group('y') else RY + (1 if mo < RM - 6 else 0)
        else:
            mo, da = int(m.group('m2')), int(m.group('d2'))
            yy = RY + (1 if mo < RM - 6 else 0)
        if not (1 <= mo <= 12 and 1 <= da <= 31):
            continue
        try:
            res.append((m.start(), m.end(), datetime.date(yy, mo, da)))
        except ValueError:
            pass
    res.sort()
    return res

def expand_dates(s):
    """날짜와 기간 표기(12.7.~21. 등)를 모두 날짜 집합으로 편다."""
    raw = str(s or '')
    ds = {d for _, _, d in date_spans(raw)}
    def fill(d1, d2):
        if d1 and d2 and d1 <= d2 and (d2 - d1).days <= 62:
            d = d1
            while d <= d2:
                ds.add(d)
                d += datetime.timedelta(days=1)
    for m in re.finditer(r'(?:20\d{2}\.\s*)?(\d{1,2})\.\s*(\d{1,2})\.\s*(?:\([월화수목금토]\))?\s*~\s*(\d{1,2})\.\s*(\d{1,2})\.', raw):
        mo1, da1, mo2, da2 = map(int, m.groups())
        if not (1 <= mo1 <= 12 and 1 <= da1 <= 31 and 1 <= mo2 <= 12 and 1 <= da2 <= 31):
            continue
        y1 = RY + (1 if mo1 < RM - 6 else 0)
        try:
            d1 = datetime.date(y1, mo1, da1)
        except ValueError:
            continue
        y2 = y1 + (1 if (mo2, da2) < (mo1, da1) else 0)
        try:
            fill(d1, datetime.date(y2, mo2, da2))
        except ValueError:
            pass
    for m in re.finditer(r'(?:20\d{2}\.\s*)?(\d{1,2})\.\s*(\d{1,2})\.\s*(?:\([월화수목금토]\))?\s*~\s*(\d{1,2})\.(?!\d)', raw):
        mo1, da1, da2 = map(int, m.groups())
        if not (1 <= mo1 <= 12 and 1 <= da1 <= 31 and 1 <= da2 <= 31) or da2 < da1:
            continue
        y1 = RY + (1 if mo1 < RM - 6 else 0)
        try:
            fill(datetime.date(y1, mo1, da1), datetime.date(y1, mo1, da2))
        except ValueError:
            pass
    return ds

def post_date_ctx(p):
    """게시물의 기준일(사실표·일정)과 게시일(at·게시 사실) 집합."""
    basis, pub = set(), set()
    for f in (p.get('facts') or []):
        if not (isinstance(f, (list, tuple)) and len(f) > 1):
            continue
        k, v = str(f[0]), str(f[1])
        ds = expand_dates(v)
        if not ds:
            continue
        if '게시' in k:
            pub |= ds
        else:
            basis |= ds
    for e in (p.get('ev') or []):
        for k in ('s', 'e'):
            v = str(e.get(k) or '')[:10]
            if re.match(r'^\d{4}-\d{2}-\d{2}$', v):
                try:
                    basis.add(datetime.date.fromisoformat(v))
                except ValueError:
                    pass
    try:
        pub.add(datetime.date.fromisoformat(str(p.get('at') or '')[:10]))
    except ValueError:
        pass
    return basis, pub

def label_dates(posts, label):
    """라벨(총회일·투표일·게시일 등)에 해당하는 사실표 날짜 집합."""
    keys = {
        '총회일': ('총회일', '총회', '일시'),
        '회의일': ('회의일', '회의', '일시'),
        '개최일': ('개최일', '일시', '기간'),
        '행사일': ('행사일', '일시', '기간'),
        '투표일': ('투표', '선거'),
        '선거일': ('선거', '투표'),
        '게시일': ('게시',),
    }.get(label, (label,))
    ds = set()
    for p in posts:
        got = set()
        for f in (p.get('facts') or []):
            if isinstance(f, (list, tuple)) and len(f) > 1 and any(k in str(f[0]) for k in keys):
                got |= expand_dates(f[1])
        if not got and label in ('총회일', '회의일'):
            for f in (p.get('facts') or []):
                if isinstance(f, (list, tuple)) and len(f) > 1 and any(k in str(f[0]) for k in ('투표', '선거')):
                    got |= expand_dates(f[1])
        if not got and label in ('총회일', '회의일', '개최일', '행사일'):
            for e in (p.get('ev') or []):
                for k in ('s', 'e'):
                    v = str(e.get(k) or '')[:10]
                    if re.match(r'^\d{4}-\d{2}-\d{2}$', v):
                        try:
                            got.add(datetime.date.fromisoformat(v))
                        except ValueError:
                            pass
            for f in (p.get('facts') or []):
                if isinstance(f, (list, tuple)) and len(f) > 1:
                    got |= expand_dates(f[1])
        if label == '게시일':
            try:
                got.add(datetime.date.fromisoformat(str(p.get('at') or '')[:10]))
            except ValueError:
                pass
        ds |= got
    return ds

_ELAPSED_RE = re.compile(r'(?:약\s*)?(\d+)\s*(일|주)\s*(?:뒤|후|만에|만)')
_LABEL_DATE_RE = re.compile(r'(총회일|회의일|개최일|행사일|투표일|선거일|게시일)\s*(?:은|는|이|가|:)?\s*\(?\s*(' + MD_TOKEN_S + r')')
_EVENT_DATE_RE = re.compile(
    r'(' + MD_TOKEN_S + r')\s*(?:\([월화수목금토]\))?\s*'
    r'(?:\d{1,2}:\d{2}(?:~\d{1,2}:\d{2})?\s*)?'
    r'(?:에\s*|에서\s*|에는\s*)?'
    r'(?:개최된\s*|개최\s*|열린\s*|열림\s*|진행된\s*|진행\s*|치러진\s*|치러\s*|실시된\s*|실시\s*|거행\s*|예정인\s*|예정\s*)?'
    r'(전체학생총회|전체대의원총회|학생총회|총회|회의|행사|투표|선거)')
_PUB_DATE_RE = re.compile(
    r'(' + MD_TOKEN_S + r')\s*(?:\([월화수목금토]\))?\s*'
    r'(?:\d{1,2}:\d{2}\s*)?(?:에|\.)?\s*'
    r'(?:게시(?:됨|돼|일|한|하|물)?|공개(?:됨|돼|된|한)?|발표(?:됨|돼|된|함|한)?)')
_PUB_POST_RE = re.compile(
    r'(' + MD_TOKEN_S + r')\s*(?:\([월화수목금토]\))?\s*(?:결과\s*보고\s*)?게시물')
_EVENT_LABEL = {'전체학생총회': '총회일', '전체대의원총회': '총회일', '학생총회': '총회일',
                '총회': '총회일', '회의': '회의일', '행사': '행사일', '투표': '투표일', '선거': '투표일'}

def _first_md(s):
    ds = md_dates(s)
    return ds[0] if ds else None

def _strings_of(x, skip_keys=()):
    if isinstance(x, dict):
        for k, v in x.items():
            if k in skip_keys:
                continue
            yield from _strings_of(v, skip_keys)
    elif isinstance(x, list):
        for v in x:
            yield from _strings_of(v, skip_keys)
    elif isinstance(x, str):
        yield x

def date_fact_check(where, text, posts):
    """본문·사실표의 라벨 날짜(총회일·투표일·게시일)와 회의·행사 날짜를 사실표·일정과 대조한다."""
    t = str(text or '')
    for m in _LABEL_DATE_RE.finditer(t):
        label, tok = m.group(1), m.group(2)
        d = _first_md(tok)
        exp = label_dates(posts, label)
        if d and exp and d not in exp:
            out.append(f'{where}: "{label} {tok.strip()}" 날짜 불일치 — 사실표 {"/".join(sorted(x.isoformat() for x in exp))}')
    for m in _EVENT_DATE_RE.finditer(t):
        tok, target = m.group(1), m.group(2)
        d = _first_md(tok)
        exp = label_dates(posts, _EVENT_LABEL.get(target, '총회일'))
        if d and exp and d not in exp:
            out.append(f'{where}: "{m.group(0)[:30]}" {target} 날짜 불일치 — 사실표 {"/".join(sorted(x.isoformat() for x in exp))}')
    exp_pub = label_dates(posts, '게시일')
    if exp_pub:
        for rx in (_PUB_DATE_RE, _PUB_POST_RE):
            for m in rx.finditer(t):
                d = _first_md(m.group(1))
                if d and d not in exp_pub:
                    out.append(f'{where}: 게시일 불일치 — "{m.group(0)[:30]}"인데 게시 시각·사실표 {"/".join(sorted(x.isoformat() for x in exp_pub))}')

def elapsed_check(where, text, basis, pub):
    """"N일 뒤/후/만에"를 기준일·게시일로 계산해 다르면 실패."""
    raw = str(text or '')
    for m in _ELAPSED_RE.finditer(raw):
        n = int(m.group(1)) * (7 if m.group(2) == '주' else 1)
        phrase = m.group(0)
        sa, sb = 0, len(raw)
        for a, b in rule_sent_spans(raw):
            if a <= m.start() < b:
                sa, sb = a, b
                break
        sent = raw[sa:sb]
        ls, le = m.start() - sa, m.end() - sa
        toks = date_spans(sent)
        start = None
        prev = [x for x in toks if x[1] <= ls]
        if prev:
            t0 = prev[-1]
            gap = sent[t0[1]:ls]
            pre = sent[max(0, t0[0] - 12):t0[0]]
            if re.search(r'부터|에서|에|기준|의|후', gap) or re.search(r'총회일|회의일|개최일|행사일|투표일|선거일|게시일|기준일|일시', pre):
                start = t0[2]
        ends = []
        if start:
            for t0 in toks:
                if t0[0] >= le and t0[2] > start and len(sent[le:t0[0]]) <= 20:
                    ends.append(t0[2])
            if not ends:
                for t0 in toks:
                    if t0[2] > start and t0[2] not in ends:
                        pre = sent[max(0, t0[0] - 16):t0[0]]
                        if re.search(r'게시일|게시|공개|발표|보고', pre):
                            ends.append(t0[2])
            if not ends:
                ends = sorted({p for p in pub if p > start})
        if start and ends:
            if any((e - start).days == n for e in ends):
                continue
            e0 = ends[0]
            d = (e0 - start).days
            out.append(f'{where}: 경과일 계산 불일치 — {start.isoformat()} → {e0.isoformat()}는 {d}일인데 "{phrase}"로 적음')
            continue
        pairs = [(b, p) for b in basis for p in pub if p > b]
        if pairs:
            if any((p - b).days == n for b, p in pairs):
                continue
            b0, p0 = max(pairs, key=lambda x: (x[1] - x[0]).days)
            d = (p0 - b0).days
            out.append(f'{where}: 경과일 계산 불일치 — {b0.isoformat()} → {p0.isoformat()}는 {d}일인데 "{phrase}"로 적음')

_GENERIC_SCHED = ('일시', '기간', '기간·장소', '총회일', '회의일', '개최일', '행사일', '투표', '선거일',
                  '점검 기간', '점검·게시', '수령', '배부', '발송', '대회', '면접', '서류', '발표',
                  '최종 발표', '신청')
for p in o.get('posts', []):
    ev = p.get('ev') or []
    if not ev:
        continue
    gl = [f for f in (p.get('facts') or [])
          if isinstance(f, (list, tuple)) and len(f) > 1 and str(f[0]) in _GENERIC_SCHED]
    if not gl:
        continue
    fd = set()
    for f in gl:
        fd |= expand_dates(f[1])
    for e in ev:
        for k in ('s', 'e'):
            v = str(e.get(k) or '')[:10]
            if not re.match(r'^\d{4}-\d{2}-\d{2}$', v):
                continue
            try:
                d = datetime.date.fromisoformat(v)
            except ValueError:
                continue
            if d not in fd:
                out.append(f"게시물 {p['id']} {str(p.get('title') or '')[:18]}: 일정(ev) 날짜 {v}가 사실표 일정 날짜와 불일치 — \"{e.get('t')}\"")

for p in o.get('posts', []):
    w = f"게시물 {p['id']} {str(p.get('title') or '')[:20]}"
    basis, pub = post_date_ctx(p)
    for s in _strings_of(p, skip_keys=('et_enc',)):
        date_fact_check(w, s, [p])
        elapsed_check(w, s, basis, pub)

for t in topics:
    w = '특별보고 ' + str(t.get('title') or '')[:24]
    tposts = [posts_by_id[str(i)] for i in (t.get('posts') or []) if str(i) in posts_by_id]
    basis, pub = set(), set()
    for p in tposts:
        b, pu = post_date_ctx(p)
        basis |= b
        pub |= pu
    for s in _strings_of(t, skip_keys=('facts_key',)):
        elapsed_check(w, s, basis, pub)
        if tposts:
            date_fact_check(w, s, tposts)
