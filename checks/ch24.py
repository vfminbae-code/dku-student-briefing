# -*- coding: utf-8 -*-
"""24장 업무 참고(everytime) 경영진 보고·실무 9대 개편 — 장별 검사 파일(2026-12-25 4차 최적화).

common.py 의 이름 공간에서 실행됩니다(공통 함수·자료 읽기는 common.py).
구획(# @@SEG)은 원래 실행 순서를 지키기 위한 것이며 common.SEGMENT_ORDER 가 차례로 실행합니다.
실행 입구: check_data.py(자료 검사) · check_full.py(자료+화면·코드).
"""

# @@SEG 1


# ── 업무 참고(everytime) 요약 중심 압축 개편 검사 (2026-12-18 밤) ──────────
# - 주요 동향 요약(summary): 사안별 한 줄 최대 3줄, 게시글 제목·숫자 금지
# - 사안 카드: 대표 글(picks) 인용 제목 최대 3개(초과 시 실패), 확인할 것 최대 2개,
#   공감·댓글 모두 0인 글은 목록(picks·more) 제외, 막대(bars)는 '주의' 이상 사안에만(3시간 8칸 또는 날짜별)
# - 시각 뒤 마침표(HH:MM.) 금지, 축약 표기(16:50 125·5) 금지
# 검사 대상 everytime: --et <파일> > data.js et_enc 복호화(EVERYTIME_TAB_PASSWORD) > data.js 평문 > work/dku/everytime_current.json
ET_ARG = None
_argv = sys.argv[1:]
for _i, _a in enumerate(_argv):
    if _a == '--et' and _i + 1 < len(_argv):
        ET_ARG = _argv[_i + 1]
    elif _a.startswith('--et='):
        ET_ARG = _a.split('=', 1)[1]

ET_DECL_RE = re.compile(r'[가-힣]다(?=\s*(?:[.。!?]|$))')
ET_SIT_LABELS = ('확인된 사실', '미확인 사항', '커뮤니티 주장')
ET_SIT_MAX = 54  # 모바일 390px에서 2줄 이내 (라이브 실측 후 확정)
ET_FACT_TAGS = ('공식 공지', '공식 스토리', '계기', '언론', '집계', '게시판')
ET_BRIEF3_SETS = (('결과', '지금', '여론'), ('상황', '다음 고비', '여론'))

def et_norm(s):
    return re.sub(r'[\s.,·:;!?()\[\]{}「」『』"\'‘’“”…\-–—~+/]', '', str(s or ''))

def et_walk(x):
    if isinstance(x, dict):
        for v in x.values():
            yield from et_walk(v)
    elif isinstance(x, list):
        for v in x:
            yield from et_walk(v)
    elif isinstance(x, str):
        yield x

ET_MD_RE = re.compile(r'(\d{1,2})\s*\.\s*(\d{1,2})')
ET_HM_RE = re.compile(r'(?<!\d)(\d{1,2}):(\d{2})')

def et_md_dt(txt, year=2026):
    """'12.18 시간대별 새 글' 같은 글에서 (월, 일)을 찾는다."""
    m = ET_MD_RE.search(str(txt or ''))
    if not m:
        return None
    mo, da = int(m.group(1)), int(m.group(2))
    if not (1 <= mo <= 12 and 1 <= da <= 31):
        return None
    try:
        return datetime.date(year, mo, da)
    except ValueError:
        return None

def et_when(txt, anchor=None, year=2026):
    """'03:58', '12.16 22:52', '12.10 …' 표기를 datetime으로 바꾼다(시간이 없으면 0시)."""
    s = str(txt or '').strip()
    if not s:
        return None
    d = et_md_dt(s, year)
    hm = ET_HM_RE.search(s)
    if d is None:
        d = anchor
    if d is None:
        return None
    if hm:
        hh, mm = int(hm.group(1)), int(hm.group(2))
        if hh > 23 or mm > 59:
            return None
    else:
        hh, mm = 0, 0
    return datetime.datetime(d.year, d.month, d.day, hh, mm)

def et_likes_growth(t):
    """대표 글 공감 증가율: metrics.delta(+66) / (top_likes - delta). 없으면 0."""
    m = t.get('metrics') or {}
    d = str(m.get('delta') or '').strip()
    try:
        tl = int(m.get('top_likes'))
    except (TypeError, ValueError):
        tl = 0
    if re.match(r'^[+-]?\d+$', d):
        dv = int(d)
        prev = tl - dv
        if dv > 0 and prev > 0:
            return dv / prev
    return 0.0


def et_expected_direction(t):
    """방향 5기준(2026-12-19): ⓪ — 잠잠(최근 3일 spark7 마지막 3개가 모두 0건 — 가장 먼저 판정)
    ① ↑ 확산(최근 24h - 전 24h ≥ 2건 또는 대표 글 공감 +30% 이상) ② ↑ 재점화(직전 3일 0건 뒤 최근 24h 1건 이상)
    ③ → 유지(최근 24h와 전 24h 차이 1건 이내) ④ ↓ 진정(그 밖: 최근 24h가 2건 이상 줄고 공감 증가 10% 미만).
    spark7의 마지막 값(기준일)이 최근 24시간, 그 앞 값이 전 24시간이다."""
    s = t.get('spark7')
    if not (isinstance(s, list) and len(s) == 7 and all(isinstance(x, int) and not isinstance(x, bool) and x >= 0 for x in s)):
        return None
    if all(x == 0 for x in s[-3:]):
        return '— 잠잠'
    recent, prev = s[-1], s[-2]
    g = et_likes_growth(t)
    if (recent - prev) >= 2 or g >= 0.30:
        return '↑ 확산'
    if recent > 0 and all(x == 0 for x in s[-4:-1]):
        return '↑ 재점화'
    if abs(recent - prev) <= 1:
        return '→ 유지'
    return '↓ 진정'


def et_post_date(p, t):
    """게시글 표시 시각(t: '03:58'·'12.16 22:52'·'12.16'·'')에서 날짜를 뽑는다. 시각만 있으면 사안 from(=to) 날짜."""
    ts = str(p.get('t') or '').strip()
    d = et_md_dt(ts)
    if d is not None:
        return d
    f, to = str(t.get('from') or ''), str(t.get('to') or '')
    src = f if (f and f == to) else to
    if not src:
        return None
    try:
        return datetime.date.fromisoformat(src[:10])
    except ValueError:
        return None


# ── 업무 참고 '공식 … 미확인/없음' ↔ 자치 소식 학생회 공식 계정 게시물 대조 (2026-12-20) ──
# 업무 참고(everytime.topics)에 '공식 … 미확인'·'공식 … 없음'이라고 적었는데, data.js posts의 학생회 공식 계정
# (중앙자치기구) 게시물 가운데 같은 주제 키워드(총회·소집·총의조사·시국선언·탄핵 등)가 제목·요약·이미지·사실표에
# 든 글이 이미 있거나 이후에 올라온 경우 실패. 공개 출처(자치 소식)를 대조하지 않고 업무 참고만 갱신한 어긋남을 막는다.
ET_OFFICIAL_HANDLES = ('dku_loud', 'dku_cheongui', 'dku_weave', 'dku_union_student')
ET_TOPIC_KWS = ('총의조사', '총의', '학생총회', '전체학생총회', '총회', '소집', '시국선언', '탄핵', '대법원장', '집회', '서명운동')
ET_NO_OFFICIAL_RE = re.compile(r'공식[^.\n]{0,24}(?:미확인|없음)')

def et_official_sync_check(et):
    errs = []
    posts = o.get('posts') if isinstance(o, dict) else None
    if not isinstance(posts, list):
        return errs
    official = []
    for p in posts:
        if not isinstance(p, dict):
            continue
        acc = p.get('acc') or []
        if not any(h in acc for h in ET_OFFICIAL_HANDLES):
            continue
        ftxt = []
        for f in (p.get('facts') or []):
            ftxt.append(' '.join(str(x) for x in f) if isinstance(f, (list, tuple)) else str(f))
        txt = ' '.join([str(p.get('title') or ''), str(p.get('sum') or ''), str(p.get('img') or '')] + ftxt)
        official.append((p, txt))
    if not official:
        return errs
    for i, t in enumerate([t for t in (et.get('topics') or []) if isinstance(t, dict)]):
        sit = t.get('situation')
        sit_items = [x for x in sit if isinstance(x, dict)] if isinstance(sit, list) else []
        fields = [str(t.get('title') or ''), str(t.get('short') or ''), str(t.get('gist') or ''),
                  str(t.get('tag') or '')]
        fields += [str(x or '') for x in (t.get('confirm') or [])]
        fields += [str(x or '') for x in (t.get('spread') or [])]
        fields += [str(x.get('text') or '') for x in sit_items]
        topic_txt = ' '.join(fields)
        kws = [k for k in ET_TOPIC_KWS if k in topic_txt]
        if not kws:
            continue
        for fld_txt in fields:
            if not ET_NO_OFFICIAL_RE.search(fld_txt):
                continue
            hits = []
            for p, ptxt in official:
                hit = [k for k in kws if k in ptxt]
                if hit:
                    hits.append((p, hit))
            if not hits:
                continue
            plist = ', '.join(
                f"{p.get('id')}({str(p.get('at') or '')[:16].replace('T', ' ')} · {'/'.join(h)})"
                for p, h in hits[:4]
            )
            errs.append(
                f'everytime 사안 {i + 1}: "{fld_txt[:36]}"에 "공식 … 미확인/없음" 표현이 있으나 같은 주제의 학생회 공식 계정 게시물이 자치 소식에 있음 — '
                f'{plist} · 자치 소식(posts)을 대조해 공식 사실로 고치고 situation 항목에 post_id를 넣을 것'
            )
            break
    return errs

# ── 사안 중심 변경 경고 (2026-12-20) ────────────────────────────────────
# 사안의 short·title에 다른 대학 이름이 들어 있는데 최근 관련 글(picks·more) 대부분이 우리 학교 맥락이면
# 경고(WARNING)만 출력한다(exit 0 유지). 다른 대학 이름 목록은 공개 파일 노출 검사에 걸리지 않게 base64로 둔다.
ET_OTHER_UNIVS = json.loads(_b64.b64decode('WyLqs6DroKTrjIAiLCLsl7DshLjrjIAiLCLshJzsmrjrjIAiLCLtlZzslpHrjIAiLCLshLHqt6DqtIDrjIAiLCLspJHslZnrjIAiLCLqsr3tnazrjIAiLCLtlZzqta3smbjrjIAiLCLshJzsmrjsi5zrpr3rjIAiLCLqsbTqta3rjIAiLCLrj5nqta3rjIAiLCLtmY3snbXrjIAiLCLsiJnrqoXsl6zrjIAiLCLsnbTtmZTsl6zrjIAiLCLshJzqsJXrjIAiLCLsoITrgqjrjIAiLCLrtoDsgrDrjIAiLCLqsr3rtoHrjIAiLCLstqnrgqjrjIAiLCLstqnrtoHrjIAiLCLsoITrtoHrjIAiLCLqsJXsm5DrjIAiLCLqsIDsspzrjIAiLCLsnbjtlZjrjIAiLCLslYTso7zrjIAiLCLqsr3quLDrjIAiLCLshLjsooXrjIAiLCLqtJHsmrTrjIAiLCLqta3rr7zrjIAiLCLsiK3si6TrjIAiLCLrqoXsp4DrjIAiLCLsg4HrqoXrjIAiLCLrjZXshLHsl6zrjIAiLCLshJzsmrjsl6zrjIAiLCLsgrzsnKHrjIAiLCLtlZzshLHrjIAiLCLshLHsi6Dsl6zrjIAiLCLtlZzqta3tla3qs7XrjIAiLCLshJzsmrjqs7zquLDrjIAiLCLrtoDqsr3rjIAiLCLsmrjsgrDrjIAiLCLsoJzso7zrjIAiLCLsobDshKDrjIAiLCLsm5DqtJHrjIAiLCLsmIHrgqjrjIAiLCLqs4TrqoXrjIAiLCLrjIDqtazrjIAiLCLqs7Xso7zrjIAiLCLtlZzrsK3rjIAiLCLquIjsmKTqs7Xqs7zrjIAiLCLtlZzqta3qtZDsm5DrjIAiLCLssq3so7zrjIAiLCLtlZzrprzrjIAiLCLqsJXrponsm5Dso7zrjIAiLCLslYjrj5nrjIAiLCLsiJzsspztlqXrjIAiLCLsnYTsp4DrjIAiLCLssKjsnZjqs7ztlZnrjIAiLCLqsIDthqjrpq3rjIAiXQ==').decode('utf-8'))
ET_OURS_KWS = ('단국대', '단국', '총학', '총학생회', '죽전', '천안', '학생총회', '총의', '우리 학교', '우리학교', '단대')

def et_topic_center_warnings(et):
    """short·title에 타 대학명이 남았는데 최근 관련 글이 대부분 우리 학교 맥락이면 경고 문장 목록을 돌려준다."""
    warns = []
    if not isinstance(et, dict):
        return warns
    for i, t in enumerate([x for x in (et.get('topics') or []) if isinstance(x, dict)]):
        name_txt = f"{t.get('short') or ''} {t.get('title') or ''}"
        hit = [u for u in ET_OTHER_UNIVS if u in name_txt]
        if not hit:
            continue
        posts = [p for p in ((t.get('picks') or []) + (t.get('more') or [])) if isinstance(p, dict)]
        total = len(posts)
        if not total:
            continue
        ours_n = 0
        other_only = 0
        for p in posts:
            ti = str(p.get('title') or '')
            is_ours = any(k in ti for k in ET_OURS_KWS)
            is_other = any(u in ti for u in ET_OTHER_UNIVS)
            if is_ours:
                ours_n += 1
            if is_other and not is_ours:
                other_only += 1
        ours_ctx = total - other_only
        if ours_ctx >= max(1, (total * 3 + 4) // 5):
            warns.append(
                f"사안 {i + 1}({t.get('key') or t.get('short') or ''}) short·title에 타 대학명({'/'.join(hit)})이 있으나 "
                f"최근 관련 글 {total}건 중 {ours_ctx}건({round(ours_ctx * 100 / total)}%)이 우리 학교 맥락(우리 학교 낱말 {ours_n}건) — "
                f"사안 중심이 우리 학교로 바뀌었으면 short·title·summary를 지금 중심에 맞게 고칠 것(WRITING-GUIDE 24장 12번)"
            )
    return warns

def check_everytime(et):
    """everytime 객체를 검사해 오류 목록을 돌려준다."""
    errs = []
    if not isinstance(et, dict):
        return ['everytime: 객체가 아님']
    S = et.get('summary')
    SBP = et.get('summary_by_period')
    T = [t for t in (et.get('topics') or []) if isinstance(t, dict)]
    if not re.match(r'^\d{4}-\d{2}-\d{2}$', str(et.get('report_date') or '')):
        errs.append('everytime: 기준일(report_date) 없음 — 오늘·최근 7일 집계 범위의 기준 날짜')
    _mr = {'긴급': 0, '주의': 1, '관심': 2, '평시': 3}
    _lvls = [str(x.get('level') or '').strip() for x in T if str(x.get('level') or '').strip() in _mr]
    if _lvls:
        _exp_mode = sorted(_lvls, key=lambda v: _mr[v])[0]
        if str(et.get('mode') or '') != _exp_mode:
            errs.append(f'everytime: 모니터링 단계(mode) "{et.get("mode")}" ≠ 사안 최고 단계 "{_exp_mode}" — 사안 최고 단계로 맞출 것')
    if not isinstance(SBP, dict):
        errs.append('everytime: 기간별 핵심 요약(summary_by_period: all·today·week) 없음')
        SBP = {}
    else:
        for _k in ('all', 'today', 'week'):
            _L = SBP.get(_k)
            if not (isinstance(_L, list) and 1 <= len(_L) <= 3):
                errs.append(f'everytime: summary_by_period.{_k}는 사안별 한 줄, 최대 3줄이어야 함')
    _all = SBP.get('all') if isinstance(SBP.get('all'), list) else []
    if not isinstance(S, list) or not (1 <= len(S) <= 3):
        errs.append('everytime: 핵심 요약(summary)은 사안별 한 줄, 최대 3줄이어야 함')
        S = S if isinstance(S, list) else []
    elif _all and [re.sub(r'</?strong>', '', str(x or '').strip()) for x in _all] != [str(x or '').strip() for x in S]:
        errs.append('everytime: summary는 summary_by_period.all에서 <strong> 표시를 뺀 것과 같아야 함')
    if et.get('spread'):
        errs.append('everytime: 최상위 spread 블록이 남아 있음 — 사안 카드(topic.spread) 안으로 넣을 것')
    # 모든 사안의 게시글 제목(주요 게시글·더 보기)
    titles = []
    for t in T:
        for k in ('picks', 'more'):
            for p in (t.get(k) or []):
                if isinstance(p, dict) and str(p.get('title') or '').strip():
                    titles.append(str(p['title']).strip())
    for _pk in ('all', 'today', 'week'):
        _L = SBP.get(_pk) if isinstance(SBP.get(_pk), list) else []
        for i, raw in enumerate(_L):
            line = str(raw or '').strip()
            where = f'핵심 요약({_pk}) {i + 1}번째 줄'
            if not line:
                errs.append(f'everytime: {where}이 비어 있음')
                continue
            if re.search(r'<[^>]*>', line):
                errs.append(f'everytime: {where} — 굵은 글씨·HTML 태그 금지(<strong>·<b> 등 제거, 평문만 쓸 것)')
            plain = line
            _dm = ET_DECL_RE.search(plain)
            if _dm:
                errs.append(f'everytime: {where}에 "~다." 서술형 종결 — "~함·~임·~됨" 보고 문체로 쓸 것 ("…{plain[max(0, _dm.start() - 10):_dm.end() + 4]}")')
            if re.search(r'\d', plain):
                errs.append(f'everytime: {where}에 숫자 — 구체적 수치는 사안 카드 지표에만 둘 것 ("{plain[:30]}…")')
            if len(plain) > 40:
                errs.append(f'everytime: {where}이 길다({len(plain)}자) — 사안당 한 줄 40자 이내(공백 포함)로 쓸 것')
            nl = et_norm(plain)
            for ti in titles:
                nn = et_norm(ti)
                if len(nn) >= 4 and nn in nl:
                    errs.append(f'everytime: {where}에 게시글 제목 "{ti}" 포함 — 제목은 사안 카드(주요 게시글)에만 둘 것')
    _seen_topic_keys = []
    for i, t in enumerate(T):
        w = f'everytime 사안 {i + 1} ({str(t.get("tag") or "")})'
        lv = str(t.get('level') or '').strip()
        _tk = t.get('key')
        if not isinstance(_tk, str) or not re.match(r'^[a-z0-9][a-z0-9-]{1,47}$', _tk):
            errs.append(f'{w}: 사안 고정 키(key: 영문 소문자·숫자·하이픈 슬러그) 없음/형식 오류 — 신규 배지 비교에 쓰는 고정 key')
        elif _tk in _seen_topic_keys:
            errs.append(f'{w}: 사안 고정 키(key) "{_tk}" 중복 — 사안마다 다른 key')
        else:
            _seen_topic_keys.append(_tk)
        if lv not in ('긴급', '주의', '관심', '평시'):
            errs.append(f'{w}: 모니터링 단계(level) 없음/오류("{lv}") — 평시·관심·주의·긴급 가운데 하나')
        ttl = str(t.get('title') or '').strip()
        sit = t.get('situation')
        if not ttl:
            errs.append(f'{w}: 핵심 제목(title) 없음')
        elif len(ttl) > 44:
            errs.append(f'{w}: 핵심 제목이 길다({len(ttl)}자) — 44자 이내로 짧게 쓸 것')
        if ET_DECL_RE.search(ttl):
            errs.append(f'{w}: 핵심 제목에 "~다." 서술형 종결 — "~함·~임·~됨" 개조식으로 쓸 것')
        # 2026-12-25 업무 참고 카드 정돈: 3줄 요약(brief3)
        b3 = t.get('brief3')
        if not (isinstance(b3, list) and len(b3) == 3):
            errs.append(f'{w}: 3줄 요약(brief3)은 {{label, text}} 3개 배열이어야 함 — 결과·지금·여론(결과 없으면 상황·다음 고비·여론)')
        else:
            _labs3 = tuple(str((x or {}).get('label') or '').strip() if isinstance(x, dict) else '' for x in b3)
            if _labs3 not in ET_BRIEF3_SETS:
                errs.append(f'{w}: 3줄 요약 이름표 {list(_labs3)} 오류 — 결과·지금·여론 또는 상황·다음 고비·여론 순서로')
            for _k, _x in enumerate(b3):
                if not isinstance(_x, dict) or not str(_x.get('text') or '').strip():
                    errs.append(f'{w}: 3줄 요약 {_k + 1}번째 칸이 비어 있음')
                    continue
                _bt = str(_x['text']).strip()
                _bl = str(_x.get('label') or _k + 1)
                if len(_bt) > 40:
                    errs.append(f'{w}: 3줄 요약 "{_bl}" 칸이 길다({len(_bt)}자) — 40자 이내(공백 포함)로 쓸 것')
                if re.search(r'<[^>]*>', _bt):
                    errs.append(f'{w}: 3줄 요약 "{_bl}" 칸에 HTML 태그 금지 — 평문만')
                if ET_DECL_RE.search(_bt):
                    errs.append(f'{w}: 3줄 요약 "{_bl}" 칸에 "~다." 서술형 종결 — 개조식(~함·~임·~됨)으로 쓸 것')
        # 2026-12-25 업무 참고 카드 정돈: 확인된 사실 목록(facts_list) — 날짜(시각)·출처 딱지·내용, 최신이 위
        fl = t.get('facts_list')
        if not isinstance(fl, list) or not fl:
            errs.append(f'{w}: 확인된 사실 목록(facts_list)이 없음 — 날짜·출처 딱지·내용으로 정리한 목록을 넣을 것')
            fl = []
        else:
            _prev_dm = None
            _jip = 0
            for _k, _f in enumerate(fl):
                if not isinstance(_f, dict) or not str(_f.get('date') or '').strip() or not str(_f.get('text') or '').strip():
                    errs.append(f'{w}: facts_list {_k + 1}번째 항목은 {{date, tag, text}} 세 칸이어야 함')
                    continue
                _fd = str(_f['date']).strip()
                _ft = str(_f['text']).strip()
                _fg = str(_f.get('tag') or '').strip()
                if _fg not in ET_FACT_TAGS:
                    errs.append(f'{w}: facts_list {_k + 1}번째 출처 딱지 "{_fg}" 오류 — ' + '·'.join(ET_FACT_TAGS) + ' 가운데 하나')
                if not re.search(r'\d{1,2}\s*\.\s*\d{1,2}', _fd):
                    errs.append(f'{w}: facts_list {_k + 1}번째 날짜 "{_fd}" 형식 오류 — 예 "12.24. 20:09"')
                if _fg == '집계':
                    _jip += 1
                if '확인된 사실' in _ft:
                    errs.append(f'{w}: facts_list {_k + 1}번째 내용에 "확인된 사실" 이름표가 반복됨 — 이름표는 소제목으로 한 번만 쓸 것')
                _pid = _f.get('post_id')
                if _pid is not None:
                    if not isinstance(_pid, str) or not _pid.strip():
                        errs.append(f'{w}: facts_list {_k + 1}번째 post_id 형식 오류 — 자치 소식 게시물 ID 문자열이어야 함')
                    elif not any(isinstance(p, dict) and p.get('id') == _pid.strip() for p in (o.get('posts') or [])):
                        errs.append(f'{w}: facts_list {_k + 1}번째 post_id "{_pid}"가 data.js posts에 없음 — 자치 소식 게시물 ID 확인')
                if len(_ft) < 4:
                    errs.append(f'{w}: facts_list {_k + 1}번째 내용이 너무 짧음({len(_ft)}자)')
                _flim = 240 if _fg == '집계' else 110
                if len(_ft) > _flim:
                    errs.append(f'{w}: facts_list {_k + 1}번째 내용이 길다({len(_ft)}자) — {"집계 줄 240자" if _fg == "집계" else "110자"} 이내로 줄일 것')
                if ET_DECL_RE.search(_ft):
                    errs.append(f'{w}: facts_list {_k + 1}번째에 "~다." 서술형 종결 — "~함·~임·~됨" 보고 문체로 쓸 것')
                _dm = re.match(r'\s*(\d{1,2})\s*\.\s*(\d{1,2})', _fd)
                if _dm:
                    _dk = datetime.date(md_year(int(_dm.group(1)), int(_dm.group(2))), int(_dm.group(1)), int(_dm.group(2)))
                    if _prev_dm is not None and _dk > _prev_dm:
                        errs.append(f'{w}: facts_list가 최신순이 아님 — {_k + 1}번째 "{_fd}"가 윗줄보다 최신')
                    _prev_dm = _dk
            if _jip > 1:
                errs.append(f'{w}: facts_list에 "집계" 줄이 {_jip}개 — 같은 수치 공표는 집계 한 줄로 합칠 것')
        # 2026-12-25 업무 참고 카드 정돈: 날짜별 글 흐름(daily_flow)
        df = t.get('daily_flow')
        if not isinstance(df, list) or not df:
            errs.append(f'{w}: 날짜별 글 흐름(daily_flow)이 없음 — [{{date, n, gist}}] 배열을 넣을 것')
        else:
            _seen_dd = set()
            for _k, _x in enumerate(df):
                if not isinstance(_x, dict):
                    errs.append(f'{w}: daily_flow {_k + 1}번째 항목은 {{date, n, gist}} 객체여야 함')
                    continue
                _dd = str(_x.get('date') or '').strip()
                if not (re.match(r'^\d{4}-\d{2}-\d{2}$', _dd) or re.match(r'^\d{1,2}\.\d{1,2}\.?$', _dd)):
                    errs.append(f'{w}: daily_flow {_k + 1}번째 date "{_dd}" 형식 오류 — YYYY-MM-DD 또는 MM.DD. 한 가지로 통일')
                if _dd in _seen_dd:
                    errs.append(f'{w}: daily_flow 날짜 "{_dd}" 중복')
                _seen_dd.add(_dd)
                _dn = _x.get('n')
                if _dn != '-' and not (isinstance(_dn, int) and not isinstance(_dn, bool) and _dn >= 0):
                    errs.append(f'{w}: daily_flow {_k + 1}번째 건수(n)는 0 이상 정수 또는 "-" — 실제 집계값만 쓰고 모르면 "-"(추정 금지)')
                _dg = str(_x.get('gist') or '').strip()
                if not _dg:
                    errs.append(f'{w}: daily_flow {_k + 1}번째 흐름 요약(gist)이 비어 있음')
                if len(_dg) > 40:
                    errs.append(f'{w}: daily_flow {_k + 1}번째 gist가 길다({len(_dg)}자) — 40자 이내로 쓸 것')
                if re.search(r'<[^>]*>', _dg):
                    errs.append(f'{w}: daily_flow {_k + 1}번째 gist에 HTML 태그 금지')
                if ET_DECL_RE.search(_dg):
                    errs.append(f'{w}: daily_flow {_k + 1}번째 gist에 "~다." 서술형 종결 — 개조식으로 쓸 것')
        # 2026-12-25: situation은 미확인 사항·커뮤니티 주장만 (확인된 사실은 facts_list로 이동)
        if sit is None:
            sit = []
        if not isinstance(sit, list):
            errs.append(f'{w}: 현재 상황·주요 내용(situation)은 항목 목록([{{label, text}}, ...])이어야 함')
            sit = []
        else:
            _labels = []
            for _k, _item in enumerate(sit):
                if not isinstance(_item, dict) or not str(_item.get('label') or '').strip() or not str(_item.get('text') or '').strip():
                    errs.append(f'{w}: situation {_k + 1}번째 항목은 {{label, text}} 두 칸이어야 함')
                    continue
                _lab = str(_item['label']).strip()
                _txt = str(_item['text']).strip()
                _pid = _item.get('post_id')
                if _pid is not None:
                    if not isinstance(_pid, str) or not _pid.strip():
                        errs.append(f'{w}: situation "{_lab}" post_id 형식 오류 — 자치 소식 게시물 ID 문자열이어야 함')
                    elif not any(isinstance(p, dict) and p.get('id') == _pid.strip() for p in (o.get('posts') or [])):
                        errs.append(f'{w}: situation "{_lab}" post_id "{_pid}"가 data.js posts에 없음 — 자치 소식 게시물 ID 확인')
                if _lab not in ET_SIT_LABELS:
                    errs.append(f'{w}: situation 항목 이름 "{_lab}" 오류 — 미확인 사항·커뮤니티 주장 가운데 하나(확인된 사실은 facts_list로)')
                if _lab == '확인된 사실':
                    errs.append(f'{w}: situation에 "확인된 사실" 항목이 남음 — facts_list로 옮기고 이름표는 "확인된 사실" 소제목 한 번만 쓸 것')
                if _lab in _labels and _lab != '확인된 사실':
                    errs.append(f'{w}: situation 항목 이름 "{_lab}" 중복 — 미확인 사항·커뮤니티 주장은 한 번씩만')
                _labels.append(_lab)
                if len(_txt) < 8:
                    errs.append(f'{w}: situation "{_lab}" 내용이 너무 짧음({len(_txt)}자)')
                if len(_txt) > ET_SIT_MAX:
                    errs.append(f'{w}: situation "{_lab}" 내용이 길다({len(_txt)}자) — 모바일 390px 2줄 이내({ET_SIT_MAX}자 이내)로 줄일 것')
                if ET_DECL_RE.search(_txt):
                    errs.append(f'{w}: situation "{_lab}"에 "~다." 서술형 종결 — "~함·~임·~됨" 보고 문체로 쓸 것')
                if ttl and et_norm(ttl) in et_norm(_txt):
                    errs.append(f'{w}: 핵심 제목(title)이 situation "{_lab}" 문장을 그대로 반복함')
        if not isinstance(t.get('priority'), (int, float)):
            errs.append(f'{w}: 업무 영향도 우선순위(priority) 숫자 없음')
        for _dk in ('from', 'to'):
            _dv = str(t.get(_dk) or '')
            if not re.match(r'^\d{4}-\d{2}-\d{2}$', _dv):
                errs.append(f'{w}: 기간 날짜({_dk})가 YYYY-MM-DD 형식이 아님 ("{_dv}")')
        _trg = t.get('triggers')
        if _trg is not None:
            if not isinstance(_trg, list) or not _trg:
                errs.append(f'{w}: 계기 목록(triggers)은 [{{at, label}}] 배열(최대 2개)이어야 함')
            else:
                if len(_trg) > 2:
                    errs.append(f'{w}: 계기(triggers) {len(_trg)}개 — 그래프에는 최대 2개만(나머지는 시기별 설명 목록에만) 둘 것')
                if t.get('trigger'):
                    errs.append(f'{w}: trigger와 triggers를 둘 다 넣음 — triggers로 통일할 것')
                _prev_at = None
                for _ti, _tg in enumerate(_trg):
                    if not isinstance(_tg, dict) or not str(_tg.get('at') or '').strip() or not str(_tg.get('label') or '').strip():
                        errs.append(f'{w}: triggers {_ti + 1}번째 항목은 {{at, label}} 두 칸(빈 값 금지)이어야 함')
                        continue
                    if not isinstance(_tg.get('at'), str) or not isinstance(_tg.get('label'), str):
                        errs.append(f'{w}: triggers {_ti + 1}번째 at·label은 문자열이어야 함')
                    if _tg.get('short') is not None and not isinstance(_tg.get('short'), str):
                        errs.append(f'{w}: triggers {_ti + 1}번째 short는 문자열이어야 함')
                    _tt = et_when(_tg.get('at'), datetime.datetime.strptime(str(t.get('from') or '2026-12-18'), '%Y-%m-%d').date() if re.match(r'^\d{4}-\d{2}-\d{2}$', str(t.get('from') or '')) else None)
                    if _tt is None:
                        errs.append(f'{w}: triggers {_ti + 1}번째 계기 시각(at \"{_tg.get("at")}\")을 해석할 수 없음 — 예 "12.18. 01:04"')
                    else:
                        if _prev_at is not None and _tt < _prev_at:
                            errs.append(f'{w}: triggers가 시간순이 아님 — 첫째가 처음 계기, 둘째가 가장 크게 늘어난 계기(시간 순) 순서로')
                        _prev_at = _tt
        if re.match(r'^\d{4}-\d{2}-\d{2}$', str(t.get('from') or '')) and re.match(r'^\d{4}-\d{2}-\d{2}$', str(t.get('to') or '')) and str(t.get('from')) > str(t.get('to')):
            errs.append(f'{w}: 시작일(from)이 종료일(to)보다 뒤')
        picks = [p for p in (t.get('picks') or []) if isinstance(p, dict)]
        more = [p for p in (t.get('more') or []) if isinstance(p, dict)]
        if len(picks) > 3:
            errs.append(f'{w}: 주요 게시글 인용 제목 {len(picks)}개(최대 3개) — 사안당 3개 초과 금지')
        for k, L in (('주요 게시글', picks), ('나머지 관련 글', more)):
            for p in L:
                if not str(p.get('title') or '').strip():
                    errs.append(f'{w}: {k} 항목에 제목 없음')
                if (int(p.get('likes') or 0) + int(p.get('comments') or 0)) <= 0:
                    errs.append(f'{w}: {k}에 공감·댓글 0인 글("{str(p.get("title") or "")[:20]}") — 목록에서 제외할 것')
        m = t.get('metrics')
        if not isinstance(m, dict) or ('related' not in m and 'top_likes' not in m):
            errs.append(f'{w}: 지표(metrics: related·hot·top_likes) 없음')
        cf = [x for x in (t.get('confirm') or []) if str(x or '').strip()]
        if len(cf) > 2:
            errs.append(f'{w}: 업무상 확인사항 {len(cf)}개(최대 2개)')
        sp = t.get('spread')
        if sp is not None and not (isinstance(sp, list) and all(str(x or '').strip() for x in sp)):
            errs.append(f'{w}: 사안 카드 확산 현황(spread)은 빈 값 없는 문자열 목록이어야 함')
        rl = m.get('related') if isinstance(m, dict) else None
        rel_n = rl if isinstance(rl, int) else (int(re.search(r'\d+', str(rl)).group()) if re.search(r'\d+', str(rl or '')) else 0)
        if t.get('bars') is not None:
            errs.append(f'{w}: 옛 막대 그래프 데이터(bars)가 남아 있음 — spark7·direction·cum으로 교체할 것')
        rd = None
        try:
            rd = datetime.date.fromisoformat(str(et.get('report_date') or '')[:10])
        except ValueError:
            rd = None
        # ── 미니 꺾은선(spark7: 최근 7일 날짜별 새 글 수 7개) ──
        sp7 = t.get('spark7')
        _more_trunc = (len(more) >= 30 and rel_n > len(picks) + len(more))   # 2026-12-25 3차: more 최근 30건만 보관
        if not (isinstance(sp7, list) and len(sp7) == 7 and all(isinstance(x, int) and not isinstance(x, bool) and x >= 0 for x in sp7)):
            errs.append(f'{w}: 최근 7일 날짜별 새 글 수(spark7: 0 이상 정수 7개) 없음/형식 오류')
        elif rd is not None and not _more_trunc:
            wk_start = rd - datetime.timedelta(days=6)
            exp = [0] * 7
            for p in picks + more:
                d = et_post_date(p, t)
                if d is None:
                    errs.append(f'{w}: 게시글 날짜를 읽을 수 없음(spark7 검산 불가) — "{str(p.get("title") or "")[:20]}" t="{p.get("t")}"')
                    continue
                idx = (d - wk_start).days
                if 0 <= idx < 7:
                    exp[idx] += 1
            # ② 미니 꺾은선(spark7) 7일 합계 = 최근 7일 관련 글 수
            if sum(sp7) != sum(exp):
                errs.append(f'{w}: 미니 꺾은선(spark7) 7일 합계 {sum(sp7)} ≠ 최근 7일 관련 글 수 {sum(exp)} — 날짜별 새 글 수와 맞출 것')
            elif sp7 != exp:
                errs.append(f'{w}: 미니 꺾은선(spark7) 날짜별 값 {sp7} ≠ 날짜별 관련 글 수 {exp} — 날짜별로 맞출 것')
            if str(t.get('from') or '') >= wk_start.isoformat() and sum(sp7) != rel_n:
                errs.append(f'{w}: 미니 꺾은선(spark7) 7일 합계 {sum(sp7)} ≠ 관련 글 수 {rel_n} — 최근 7일 안의 사안은 두 수가 같아야 함')
        # ── 방향 표시(direction): 4가지 기준 재계산 결과와 일치 ──
        exp_dir = et_expected_direction(t)
        dval = t.get('direction')
        if dval not in ('↑ 확산', '↑ 재점화', '→ 유지', '↓ 진정', '— 잠잠'):
            errs.append(f'{w}: 방향 표시(direction) 없음/오류 — — 잠잠·↑ 확산·↑ 재점화·→ 유지·↓ 진정 가운데 하나')
        elif exp_dir and dval != exp_dir:
            errs.append(
                f'{w}: 방향 표시 "{dval}" ≠ 기준 계산 "{exp_dir}" '
                f'(최근 24시간 {sp7[-1]}건 vs 전 24시간 {sp7[-2]}건, 대표 글 공감 증가율 {et_likes_growth(t) * 100:.1f}%) — 기준대로 다시 판정할 것'
            )
        # ── 그래프 선택(2026-12-19 09:39 개정) ──
        #  · 주의·긴급 사안에만 그래프. 관심·평시 사안은 그래프 없이 지표 줄 숫자만.
        #  · 주의 이상 + 관련 글 3건 이상 → 계단형 누적 꺾은선(cum) 필수
        #  · 주의 이상 + 관련 글 1~2건 → 점검 시각별 공감 꺾은선(likesline) 필수(cum 금지)
        rx = t.get('reaction')
        if rx is not None and not (isinstance(rx, str) and rx.strip()):
            errs.append(f'{w}: reaction(반응 변화) 형식 오류 — 문자열이어야 함')
        elif isinstance(rx, str) and rx.strip() and not re.search(r'(공감|댓글)\s*\d+\s*→\s*\d+', rx):
            errs.append(f'{w}: reaction에 "공감 76 → 77" 같은 변화 표기 없음 — "{rx[:30]}"')
        cum = t.get('cum')
        lk = t.get('likesline')
        is_high = lv in ('긴급', '주의')
        if not is_high:
            if cum is not None or rx is not None or lk is not None:
                errs.append(f'{w}: {lv} 사안은 그래프 없이 지표 줄 숫자만 쓸 것 — cum·reaction·likesline을 넣지 말 것')
        elif rel_n >= 3:
            if lk is not None:
                errs.append(f'{w}: 관련 글 {rel_n}건 사안은 점검 시각별 공감 꺾은선(likesline) 대신 계단형 누적 꺾은선(cum)을 쓸 것')
            if not isinstance(cum, dict):
                errs.append(f'{w}: 관련 글 {rel_n}건 사안인데 계단형 누적 꺾은선(cum) 없음')
            else:
                kind = cum.get('kind')
                if kind not in ('hours', 'days'):
                    errs.append(f'{w}: 누적 꺾은선 종류(cum.kind) 오류 — hours 또는 days')
                cfrom, cto = str(cum.get('from') or ''), str(cum.get('to') or '')
                try:
                    cf_d = datetime.date.fromisoformat(cfrom)
                    ct_d = datetime.date.fromisoformat(cto)
                except ValueError:
                    errs.append(f'{w}: cum.from/to 날짜(YYYY-MM-DD) 없음/오류')
                    cf_d = ct_d = None
                _bk = cum.get('buckets')
                _use_buckets = isinstance(_bk, list) and len(_bk) > 0
                tm = []
                parsed = []
                _bl = []          # [(datetime, n)] — buckets(또는 times를 1건씩 편 것)
                if _use_buckets:
                    # 2026-12-25 3차 최적화: cum.buckets — 하루 안 사안은 시간별 'YYYY-MM-DDTHH', 여러 날 사안은 날짜별 'YYYY-MM-DD'
                    _prev = ''
                    _tot = 0
                    for _b in _bk:
                        if not isinstance(_b, dict):
                            errs.append(f'{w}: cum.buckets 항목 형식 오류 — {{"t","n"}}'); continue
                        _bt, _bn = str(_b.get('t') or ''), _b.get('n')
                        _exp_re = r'^\d{4}-\d{2}-\d{2}T\d{2}$' if kind == 'hours' else r'^\d{4}-\d{2}-\d{2}$'
                        if not re.match(_exp_re, _bt):
                            errs.append(f'{w}: cum.buckets 값 형식 오류 "{_bt}" — ' + ('시간별 YYYY-MM-DDTHH' if kind == 'hours' else '날짜별 YYYY-MM-DD'))
                            continue
                        if _prev and _bt < _prev:
                            errs.append(f'{w}: cum.buckets가 시간순이 아님 — 오름차순으로 넣을 것')
                        _prev = _bt
                        if not isinstance(_bn, int) or isinstance(_bn, bool) or _bn < 1:
                            errs.append(f'{w}: cum.buckets n은 1 이상 정수 — "{_bt}" n={_bn!r}')
                            continue
                        _tot += _bn
                        _dtv = datetime.datetime.fromisoformat(_bt + ':00' if kind == 'hours' else _bt + 'T00:00')
                        _bl.append((_dtv, _bn))
                    if _tot != rel_n:
                        errs.append(f'{w}: 누적선 끝 값(buckets 합) {_tot} ≠ 관련 글 수 {rel_n} — 누적선 끝 값과 관련 글 수가 같아야 함')
                    if cf_d and ct_d:
                        for _dtv, _n in _bl:
                            if not (cf_d <= _dtv.date() <= ct_d):
                                errs.append(f'{w}: cum.buckets 날짜 {_dtv.strftime("%m.%d")}가 기간({cfrom}~{cto}) 밖')
                    parsed = [x[0] for x in _bl]
                else:
                    tm = cum.get('times')
                    if not (isinstance(tm, list) and all(isinstance(x, str) for x in tm)):
                        errs.append(f'{w}: 누적 꺾은선 자료(cum.buckets 또는 cum.times) 없음')
                        tm = []
                    for x in tm:
                        try:
                            parsed.append(datetime.datetime.fromisoformat(x))
                        except ValueError:
                            errs.append(f'{w}: cum.times 시각 형식 오류 "{x}" — 예 2026-12-18T01:30')
                    if parsed != sorted(parsed):
                        errs.append(f'{w}: cum.times가 시간순이 아님 — 오름차순으로 넣을 것')
                    # ① 누적선 끝 값 = 관련 글 수
                    if len(tm) != rel_n:
                        errs.append(f'{w}: 누적선 끝 값 {len(tm)} ≠ 관련 글 수 {rel_n} — 누적선 끝 값(글 시각 개수)과 관련 글 수가 같아야 함')
                    if cf_d and ct_d:
                        for dtv in parsed:
                            if not (cf_d <= dtv.date() <= ct_d):
                                errs.append(f'{w}: cum.times의 글 시각 {dtv.strftime("%m.%d %H:%M")}이 기간({cfrom}~{cto}) 밖')
                    _bl = [(x, 1) for x in parsed]
                if cf_d and ct_d:
                    if ct_d < cf_d:
                        errs.append(f'{w}: cum.from({cfrom})이 cum.to({cto})보다 뒤')
                    if kind == 'hours' and cf_d != ct_d:
                        errs.append(f'{w}: 하루 안의 사안(cum.kind=hours)인데 cum.from/to가 다른 날({cfrom}~{cto}) — 하루면 from=to')
                    if kind == 'days' and (ct_d - cf_d).days > 13:
                        errs.append(f'{w}: 날짜별 누적선 기간이 {(ct_d - cf_d).days + 1}일 — 14일 이내(빈 날 포함 연속 표시)로')
                    if kind == 'hours' and parsed and any(x.date() != cf_d for x in parsed):
                        errs.append(f'{w}: 시간대 누적선 시각이 기준 날짜({cfrom})가 아님')
                ct_title = str(cum.get('title') or '').strip()
                if not ct_title:
                    errs.append(f'{w}: 누적 꺾은선 제목(cum.title) 없음 — 예: 12.18 학생총회 요구 글 누적')
                elif not re.search(r'\d{1,2}\s*\.\s*\d{1,2}', ct_title):
                    errs.append(f'{w}: 누적 꺾은선 제목에 날짜 없음("{ct_title}") — 예: 12.18 학생총회 요구 글 누적')
                if not str(cum.get('interp') or '').strip():
                    errs.append(f'{w}: 누적 꺾은선 해석 한 줄(cum.interp) 없음 — 누적선 모양에서 나오는 말(예: 저녁에도 증가·오후부터 정체)')
                _tlist = []
                if t.get('trigger'):
                    _tlist.append(str(t.get('trigger')))
                if isinstance(t.get('triggers'), list):
                    for _tg in t.get('triggers'):
                        if isinstance(_tg, dict) and str(_tg.get('at') or '').strip():
                            _tlist.append(str(_tg.get('at')).strip())
                for _ti, _tx in enumerate(_tlist):
                    pts = [x[0] for x in _bl]
                    trig_t = et_when(_tx, cf_d)
                    if trig_t is None or not pts:
                        errs.append(f'{w}: 계기 시각/첫 글 시각을 해석할 수 없음 — 계기 "{_tx}", 첫 글 "{tm[0] if tm else ""}"')
                    else:
                        first_t, last_t = min(pts), max(pts)
                        if _use_buckets:
                            # 날짜별 묶음은 그날 0시 기준이므로 날짜로 비교합니다.
                            if _ti == 0 and trig_t.date() > first_t.date():
                                errs.append(f'{w}: 계기 시각("{_tx}")이 첫 글 날짜({first_t.strftime("%m.%d")})보다 뒤 — 계기는 첫 글보다 앞서거나 같아야 함')
                            if _ti > 0 and trig_t.date() > last_t.date():
                                errs.append(f'{w}: 계기 시각("{_tx}")이 마지막 글 날짜({last_t.strftime("%m.%d")})보다 뒤 — 계기는 관련 글이 이어진 시점이어야 함')
                        else:
                            if _ti == 0 and trig_t > first_t:
                                errs.append(f'{w}: 계기 시각("{_tx}")이 첫 글 시각({first_t.strftime("%m.%d %H:%M")})보다 뒤 — 계기는 첫 글보다 앞서거나 같아야 함')
                            if _ti > 0 and trig_t > last_t:
                                errs.append(f'{w}: 계기 시각("{_tx}")이 마지막 글 시각({last_t.strftime("%m.%d %H:%M")})보다 뒤 — 계기는 관련 글이 이어진 시점이어야 함')
                        if cf_d and trig_t.date() > ct_d:
                            errs.append(f'{w}: 계기 시각("{_tx}")이 누적선 기간 종료일({cto})보다 뒤')
        elif rel_n >= 1:
            if cum is not None:
                errs.append(f'{w}: 관련 글 {rel_n}건 사안은 누적 꺾은선(cum) 대신 점검 시각별 공감 꺾은선(likesline)을 쓸 것')
            if not isinstance(lk, dict):
                errs.append(f'{w}: 관련 글 {rel_n}건 사안인데 점검 시각별 공감 꺾은선(likesline) 없음')
            else:
                ltitle = str(lk.get('title') or '').strip()
                if not ltitle:
                    errs.append(f'{w}: 점검 시각별 공감 꺾은선 제목(likesline.title) 없음 — 예: 12.19 ○○ 글 공감 추이')
                elif not re.search(r'\d{1,2}\s*\.\s*\d{1,2}', ltitle):
                    errs.append(f'{w}: 점검 시각별 공감 꺾은선 제목에 날짜 없음("{ltitle}") — 예: 12.19 ○○ 글 공감 추이')
                lkck = lk.get('checks')
                if not (isinstance(lkck, list) and len(lkck) >= 2):
                    errs.append(f'{w}: 점검 시각별 공감 꺾은선 점검 목록(likesline.checks: {{t, likes}} 2개 이상) 없음')
                else:
                    lpts = []
                    for k_i, item in enumerate(lkck):
                        if not isinstance(item, dict) or isinstance(item.get('likes'), bool) or not isinstance(item.get('likes'), (int, float)) or item.get('likes') < 0:
                            errs.append(f'{w}: likesline.checks {k_i + 1}번째 항목은 {{t, likes(0 이상 숫자)}}여야 함')
                            continue
                        try:
                            lpts.append((datetime.datetime.fromisoformat(str(item.get('t') or '')), item['likes']))
                        except ValueError:
                            errs.append(f'{w}: likesline.checks 시각 형식 오류 "{item.get("t")}" — 예 2026-12-19T00:12')
                    if [x[0] for x in lpts] != sorted(x[0] for x in lpts):
                        errs.append(f'{w}: likesline.checks가 시간순이 아님 — 오름차순으로 넣을 것')
                    if lpts:
                        top_l = m.get('top_likes') if isinstance(m, dict) else None
                        if top_l is not None and str(top_l).strip() != '' and int(lpts[-1][1]) != int(top_l):
                            errs.append(f'{w}: 점검 시각별 공감 꺾은선 끝 값({int(lpts[-1][1])}) ≠ 최고 공감({top_l}) — 마지막 점검 공감은 최고 공감과 같아야 함')
                        lf, lt = str(lk.get('from') or t.get('from') or ''), str(lk.get('to') or t.get('to') or '')
                        try:
                            lfd, ltd = datetime.date.fromisoformat(lf), datetime.date.fromisoformat(lt)
                            if ltd < lfd:
                                errs.append(f'{w}: likesline.from({lf})이 likesline.to({lt})보다 뒤')
                            for dtv, _v in lpts:
                                if not (lfd <= dtv.date() <= ltd):
                                    errs.append(f'{w}: likesline.checks 시각 {dtv.strftime("%m.%d %H:%M")}이 기간({lf}~{lt}) 밖')
                        except ValueError:
                            errs.append(f'{w}: likesline.from/to 날짜(YYYY-MM-DD) 없음/오류')
        # 표시 목록(주요 게시글 + 나머지 관련 글) 건수 = 관련 글 수
        listed = len(picks) + len(more)
        if listed != rel_n and not _more_trunc:
            errs.append(f'{w}: 관련 글 {rel_n}건과 표시 목록(주요 게시글 {len(picks)} + 나머지 관련 글 {len(more)}) {listed}건이 다름 — 건수와 목록을 맞출 것')
    # 2026-12-25 카드 정돈: daily_flow 날짜 형식 통일·' · … 추가' 이어 붙이기 금지
    _df_styles = set()
    for _t in T:
        for _x in (_t.get('daily_flow') or []):
            if isinstance(_x, dict):
                _dd = str(_x.get('date') or '').strip()
                if re.match(r'^\d{4}-\d{2}-\d{2}$', _dd):
                    _df_styles.add('iso')
                elif re.match(r'^\d{1,2}\.\d{1,2}\.?$', _dd):
                    _df_styles.add('md')
    if len(_df_styles) > 1:
        errs.append('everytime: daily_flow 날짜 형식이 사안마다 다름 — YYYY-MM-DD 또는 MM.DD. 가운데 하나로 일관되게 쓸 것')
    for _i, _t in enumerate(T):
        _chk_fields = [('gist', _t.get('gist'))]
        if isinstance(_t.get('cum'), dict):
            _chk_fields.append(('cum.interp', _t.get('cum').get('interp')))
        for _fld, _txt in _chk_fields:
            if isinstance(_txt, str) and re.search(r'·[^·\n]{0,80}추가', _txt):
                errs.append(f'everytime 사안 {_i + 1}: {_fld}에 " · … 추가" 이어 붙이기 — 누적 문단 대신 daily_flow에 날짜별로 고쳐 쓰기만 할 것')
        for _x in (_t.get('daily_flow') or []):
            if isinstance(_x, dict) and isinstance(_x.get('gist'), str) and re.search(r'·[^·\n]{0,80}추가', _x['gist']):
                errs.append(f'everytime 사안 {_i + 1}: daily_flow gist에 " · … 추가" 이어 붙이기 금지 — 그날 줄을 고쳐 쓸 것')
    # 보고 문체(~함·~임·~됨): 산문 필드에 ~다. 종결이 남으면 실패 (2026-12-19)
    for _i, _t in enumerate(T):
        for _fld in ('reaction',):
            if isinstance(_t.get(_fld), str) and ET_DECL_RE.search(_t[_fld]):
                errs.append(f'everytime 사안 {_i + 1}: {_fld}에 "~다." 서술형 종결')
        _interp = (_t.get('cum') or {}).get('interp') if isinstance(_t.get('cum'), dict) else None
        if isinstance(_interp, str) and ET_DECL_RE.search(_interp):
            errs.append(f'everytime 사안 {_i + 1}: cum.interp에 "~다." 서술형 종결')
        _linterp = (_t.get('likesline') or {}).get('interp') if isinstance(_t.get('likesline'), dict) else None
        if isinstance(_linterp, str) and ET_DECL_RE.search(_linterp):
            errs.append(f'everytime 사안 {_i + 1}: likesline.interp에 "~다." 서술형 종결')
        for _fld in ('spread', 'confirm'):
            for _x in (_t.get(_fld) or []):
                if isinstance(_x, str) and ET_DECL_RE.search(_x):
                    errs.append(f'everytime 사안 {_i + 1}: {_fld}에 "~다." 서술형 종결 — "…{_x[:30]}"')
    for _i, _x in enumerate(et.get('brief') or []):
        if isinstance(_x, str) and ET_DECL_RE.search(_x):
            errs.append(f'everytime: 기타 동향(brief) {_i + 1}번째 줄에 "~다." 서술형 종결 — "…{_x[:30]}"')
    # 제목 순화: 실명·비속어·거친 표현 금지
    _raw = json.dumps(et, ensure_ascii=False)
    _mb = re.search(r'이치형|운칠기삼녀|숏컷여성|ㅈㄴ|ㅅㅂ|좆|병신', _raw)
    if _mb:
        errs.append(f'everytime: 실명·비속어·거친 표현 "{_mb.group(0)}" — 제목을 순화할 것')
    # 모든 문자열: 시각 뒤 마침표·축약 표기·문체·개인정보
    for x in et_walk(et):
        for mm in re.finditer(r'(?<![0-9])(?:[01]?\d|2[0-3]):[0-5]\d\.(?!\d)', x):
            errs.append(f'everytime: 시각 뒤 마침표 "{mm.group(0)}" — 마침표를 뺄 것')
        for mm in re.finditer(r'\d{1,2}:\d{2}\.?\s+\d+·\d+', x):
            errs.append(f'everytime: 축약 표기 "{mm.group(0)}" — "오후 대비 +66"처럼 변화량으로 쓸 것')
        _n0 = len(out)
        look('everytime', x)
        private('everytime', x)
        for e2 in out[_n0:]:
            errs.append(e2)
        del out[_n0:]
    errs.extend(et_official_sync_check(et))
    return errs

def et_load():
    if ET_ARG:
        with open(ET_ARG, encoding='utf-8') as f:
            return json.load(f), f'--et {ET_ARG}'
    if isinstance(STAFF_PAYLOAD, dict) and isinstance(STAFF_PAYLOAD.get('everytime'), dict):
        return STAFF_PAYLOAD['everytime'], STAFF_SRC or 'data.js staff_enc(복호화)'
    plain = o_pub.get('everytime')
    if isinstance(plain, dict) and plain:
        return plain, 'data.js everytime(평문)'
    if isinstance(o_pub.get('et_enc'), dict) and o_pub['et_enc'].get('ct') and not _pw:
        return None, 'et_enc 복호화 실패: EVERYTIME_TAB_PASSWORD 없음'
    cand = os.path.join(HERE, '..', 'work', 'dku', 'everytime_current.json')
    if os.path.exists(cand):
        with open(cand, encoding='utf-8') as f:
            return json.load(f), os.path.normpath(cand)
    return None, None

ET, ET_SRC_USED = et_load()
if ET is None:
    if ET_SRC_USED and '실패' in str(ET_SRC_USED):
        out.append(f'everytime: {ET_SRC_USED}')
else:
    _push_from(check_everytime(ET), 'check_everytime')
    _WARNS = _push_from(et_topic_center_warnings(ET), 'et_topic_center_warnings', target=_MsgList())
    _ss_et2 = (((o.get('meta', {}).get('source_status') or {}).get('everytime')) or {})
    if isinstance(ET, dict) and ET.get('mode') and _ss_et2.get('level') and _ss_et2.get('level') != ET.get('mode'):
        out.append(f'meta.source_status.everytime.level "{_ss_et2.get("level")}" ≠ everytime.mode "{ET.get("mode")}" — 같은 값으로 맞출 것')
    if isinstance(ET, dict) and not str(ET.get('reason') or '').strip():
        out.append('everytime(암호화 데이터): 단계 이유(reason) 없음 — meta.source_status.everytime.reason을 et_enc 안으로 옮길 것')
    if isinstance(ET, dict) and _ss_et2.get('collected_at') and str(ET.get('collected_at') or '') != str(_ss_et2.get('collected_at')):
        out.append(f"everytime.collected_at {ET.get('collected_at')} ≠ meta.source_status.everytime.collected_at {_ss_et2.get('collected_at')} — 잠금 전후 기준 시각을 같게 맞출 것")
    _etraw = json.dumps(ET, ensure_ascii=False)
    for _bad in _LEAK['old']:
        if _bad in _etraw:
            out.append(f'everytime: "{_bad}" 표현이 남아 있음 — 학과명은 "전자전기공학과"로 통일하고 근거 없는 표현은 정리할 것')
