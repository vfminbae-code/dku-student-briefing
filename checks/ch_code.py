# -*- coding: utf-8 -*-
"""화면·코드 검사(full 전용) — 시나리오·잠금 UI·WebAuthn·글꼴·배지·특별 보고 UI — 장별 검사 파일(2026-12-25 4차 최적화).

common.py 의 이름 공간에서 실행됩니다(공통 함수·자료 읽기는 common.py).
구획(# @@SEG)은 원래 실행 순서를 지키기 위한 것이며 common.SEGMENT_ORDER 가 차례로 실행합니다.
실행 입구: check_data.py(자료 검사) · check_full.py(자료+화면·코드).
"""

# @@SEG 1


# ── 신규 배지 키 기준 자동 검증 (2026-12-19) ─────────────────────────────────
# 실제 app.js를 Playwright로 구동해, 지금 data.js(+업무 참고 평문)를 '이미 본' 기준으로 두고
# 새 id·새 URL·새 key·새 관련 글·단계 상승 없는 세 가지 변경(점검 시각·조회수/문구·제목 표현) 뒤에
# 신규 배지가 1건이라도 뜨면 실패한다. 양성 대조로 실제 새 항목은 배지가 뜨는지도 함께 본다.
def check_badge_redesign():
    errs = []
    if not isinstance(o, dict) or not isinstance(ET, dict):
        return ['배지 자동 검증: data.js·업무 참고 자료를 읽지 못해 실행할 수 없음']
    import copy as _copy
    try:
        from playwright.sync_api import sync_playwright
    except Exception as exc:  # noqa: BLE001
        return [f'배지 자동 검증: Playwright를 불러오지 못해 실행할 수 없음 — {exc}']
    _here = os.path.abspath(HERE)
    _anc = []
    _c = _here
    while True:
        _anc.append(_c)
        _p = os.path.dirname(_c)
        if _p == _c:
            break
        _c = _p
    _chrome = None; _libdir = None
    for _r in _anc:
        _pb = os.path.join(_r, '.pw-browsers')
        if _chrome is None and os.path.isdir(_pb):
            for _d in sorted(os.listdir(_pb)):
                for _rel in ('chrome-linux64/chrome', 'chrome-headless-shell-linux64/chrome-headless-shell'):
                    _pth = os.path.join(_pb, _d, _rel)
                    if os.path.exists(_pth):
                        _chrome = _pth
                        break
                if _chrome:
                    break
        _ld = os.path.join(_r, 'deps', 'root', 'usr', 'lib', 'x86_64-linux-gnu')
        if _libdir is None and os.path.isdir(_ld):
            _libdir = _ld
    _env = dict(os.environ)
    if _libdir:
        _env['LD_LIBRARY_PATH'] = _libdir + (':' + _env['LD_LIBRARY_PATH'] if _env.get('LD_LIBRARY_PATH') else '')

    import functools as _ft, http.server as _hs, socketserver as _ss, threading as _th

    class _Handler(_hs.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass

    class _Server(_ss.TCPServer):
        allow_reuse_address = True

    try:
        _srv = _Server(('127.0.0.1', 0), _ft.partial(_Handler, directory=HERE))
    except Exception as exc:  # noqa: BLE001
        return [f'배지 자동 검증: 로컬 검증 서버를 열지 못함 — {exc}']
    _port = _srv.server_address[1]
    _th.Thread(target=_srv.serve_forever, daemon=True).start()
    _url = f'http://127.0.0.1:{_port}/index.html'

    _base = _copy.deepcopy({k: v for k, v in o.items() if k not in ('et_enc', 'staff_enc')})
    _base['everytime'] = _copy.deepcopy(ET)

    def _js(d):
        return 'window.BRIEFING_DATA = ' + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + ';'

    _base_js = _js(_base)
    _kst = datetime.timezone(datetime.timedelta(hours=9))
    _td = datetime.datetime.now(_kst).date()
    _today = _td.isoformat()
    _day = lambda n: (_td + datetime.timedelta(days=n)).isoformat()

    _status_js = """() => {
      const nb = {};
      document.querySelectorAll('nav button[data-tab]').forEach(b=>{const s=b.querySelector('.nb'); nb[b.dataset.tab]=s?s.textContent.trim():null});
      const newb = {}; ['feed','schedule','special','press','everytime'].forEach(t=>{const v=document.getElementById('v-'+t); newb[t]=v?v.querySelectorAll('.newb:not(.chgb)').length:0});
      const chg = document.querySelectorAll('#v-schedule .newb.chgb').length;
      return {nb, newb, chg};
    }"""

    def _run(browser, mut):
        ctx = browser.new_context(viewport={'width': 1280, 'height': 900})
        pg = ctx.new_page()
        perr = []
        pg.on('pageerror', lambda e: perr.append(str(e)))
        holder = {'body': _base_js}

        def _route(r):
            r.fulfill(status=200, content_type='application/javascript; charset=utf-8',
                      body=holder['body'], headers={'Cache-Control': 'no-store'})

        pg.route('**/data-jukjeon.js*', _route)
        pg.route('**/assets/**', lambda r: r.abort())
        st = {'nb': {}, 'newb': {}, 'chg': 0, 'errs': perr}
        try:
            pg.goto(_url + '?base=1', wait_until='domcontentloaded', timeout=20000)
            pg.wait_for_function("document.querySelector('nav button[data-tab] .nb')!==null", timeout=15000)
            holder['body'] = _js(mut)
            pg.goto(_url + '?r=1', wait_until='domcontentloaded', timeout=20000)
            pg.wait_for_function("document.querySelector('nav button[data-tab] .nb')!==null", timeout=15000)
            pg.wait_for_timeout(150)
            st = pg.evaluate(_status_js)
            st['errs'] = perr
        except Exception as exc:  # noqa: BLE001
            st['errs'] = perr + [f'실행 오류: {exc}']
        finally:
            ctx.close()
        return st

    def _cnt(st, tab):
        try:
            return int(str(st.get('nb', {}).get(tab)).strip())
        except Exception:  # noqa: BLE001
            return -999

    def _zero(st):
        return (not st.get('errs')) and all(_cnt(st, t) == 0 for t in ('feed', 'schedule', 'special', 'press', 'everytime')) \
            and all(int(v or 0) == 0 for v in st.get('newb', {}).values()) and int(st.get('chg') or 0) == 0

    _old_time = str((_base.get('meta') or {}).get('updated_et') or '2026-12-19T00:00')
    _new_time = '2026-12-31T23:55' if _old_time != '2026-12-31T23:55' else '2026-12-31T23:50'
    _sp_topics = [t for t in (((_base.get('meta') or {}).get('special') or {}).get('topics') or []) if isinstance(t, dict)]

    try:
        with sync_playwright() as p:
            launch_kw = {}
            if _chrome:
                launch_kw['executable_path'] = _chrome
            if _env.get('LD_LIBRARY_PATH'):
                launch_kw['env'] = _env
            try:
                br = p.chromium.launch(**launch_kw)
            except Exception as exc:  # noqa: BLE001
                return [f'배지 자동 검증: 브라우저를 실행하지 못함 — {str(exc)[:160]}']

            # ① 점검 시각만 변경
            m = _copy.deepcopy(_base)
            m['meta']['updated_et'] = _new_time
            m['meta']['updated'] = _new_time
            ss = (m['meta'].get('source_status') or {}).get('everytime')
            if isinstance(ss, dict):
                ss['last_check'] = _new_time
                ss['last_check_note'] = '변동 없음'
            if isinstance(m.get('everytime'), dict):
                for _k in ('updated', 'collected_at', 'analyzed_at'):
                    m['everytime'][_k] = _new_time
            st = _run(br, m)
            if not _zero(st):
                errs.append(f"배지 자동 검증 실패 ①: 점검 시각만 바꿨는데 신규 배지 {st.get('nb')} newb={st.get('newb')} chg={st.get('chg')} errs={st.get('errs')}")

            # ② 조회수·숫자·문구(change_detail)만 변경
            m = _copy.deepcopy(_base)
            for po in (m.get('posts') or []):
                if isinstance(po, dict):
                    po['likes'] = (po.get('likes') or 0) + 3
                    po['comments'] = (po.get('comments') or 0) + 1
            for t in ((((m.get('meta') or {}).get('special') or {}).get('topics')) or []):
                if isinstance(t, dict):
                    t['change_detail'] = str(t.get('change_detail') or '') + ' (조회수 9,999회·재확인)'
                    t['status_asof'] = _today + 'T12:00'
            for t in ((m.get('everytime') or {}).get('topics') or []):
                if not isinstance(t, dict):
                    continue
                if 'gist' in t:
                    t['gist'] = str(t.get('gist') or '') + ' (조회수 증가)'
                for _k in ('picks', 'more'):
                    for x in (t.get(_k) or []):
                        if isinstance(x, dict):
                            x['likes'] = (x.get('likes') or 0) + 5
                            x['comments'] = (x.get('comments') or 0) + 2
                mt = t.get('metrics')
                if isinstance(mt, dict):
                    if isinstance(mt.get('top_likes'), (int, float)) and not isinstance(mt.get('top_likes'), bool):
                        mt['top_likes'] = mt['top_likes'] + 5
                    if isinstance(mt.get('related'), int) and not isinstance(mt.get('related'), bool):
                        mt['related'] = mt['related'] + 1
                if isinstance(t.get('reaction'), str) and t.get('reaction'):
                    t['reaction'] = '공감 101 → 106 · 댓글 20 → 22'
                if isinstance(t.get('spread'), list):
                    t['spread'] = [str(x) + ' (조회수 증가)' for x in t['spread']]
            st = _run(br, m)
            if not _zero(st):
                errs.append(f"배지 자동 검증 실패 ②: 조회수·숫자·문구(change_detail)만 바꿨는데 신규 배지 {st.get('nb')} newb={st.get('newb')} errs={st.get('errs')}")

            # ③ 제목 표현만 수정
            m = _copy.deepcopy(_base)
            for po in (m.get('posts') or []):
                if isinstance(po, dict):
                    if isinstance(po.get('title'), str):
                        po['title'] = po['title'] + ' (문구 정리)'
                    for e in (po.get('ev') or []):
                        if isinstance(e, dict) and isinstance(e.get('t'), str):
                            e['t'] = e['t'] + ' (안내 문구)'
            for t in ((((m.get('meta') or {}).get('special') or {}).get('topics')) or []):
                if isinstance(t, dict):
                    for _k in ('title', 'short'):
                        if isinstance(t.get(_k), str):
                            t[_k] = t[_k] + ' (표현 정리)'
            for x in (((_base.get('meta') or {}).get('press') or {}).get('items') or []):
                if not isinstance(x, dict):
                    continue
                if isinstance(x.get('title'), str):
                    x['title'] = x['title'] + ' (제목 표현 수정)'
                for l in (x.get('links') or []):
                    if isinstance(l, dict) and isinstance(l.get('label'), str):
                        l['label'] = l['label'] + ' 수정'
            for t in ((m.get('everytime') or {}).get('topics') or []):
                if not isinstance(t, dict):
                    continue
                if isinstance(t.get('title'), str):
                    t['title'] = t['title'] + ' (표현 정리)'
                if isinstance(t.get('short'), str):
                    t['short'] = t['short'] + ' 정리'
                for _k in ('picks', 'more'):
                    for x in (t.get(_k) or []):
                        if isinstance(x, dict) and isinstance(x.get('title'), str):
                            x['title'] = x['title'] + ' (표현)'
            st = _run(br, m)
            if not _zero(st):
                errs.append(f"배지 자동 검증 실패 ③: 제목 표현만 바꿨는데 신규 배지 {st.get('nb')} newb={st.get('newb')} errs={st.get('errs')}")

            # 양성 대조 1: 새 게시물 id + 새 일정 → 자치 소식 1·일정 1
            m = _copy.deepcopy(_base)
            posts = m.get('posts') or []
            if posts:
                np = _copy.deepcopy(posts[0])
                np['id'] = 'SimCheckNewPost01'
                np['at'] = _today + 'T12:00'
                np['title'] = '시뮬레이션 새 게시물'
                np['ev'] = [{'t': '시뮬레이션 새 일정', 's': _day(1), 'e': _day(1), 'time': '12:00'}]
                posts.insert(0, np)
                st = _run(br, m)
                if not (_cnt(st, 'feed') == 1 and _cnt(st, 'schedule') == 1 and not st.get('errs')):
                    errs.append(f"배지 자동 검증 양성(새 게시물·새 일정): 자치 소식 {_cnt(st, 'feed')}·일정 {_cnt(st, 'schedule')} (기대 1·1) errs={st.get('errs')}")

            # 양성 대조 2: 새 언론 보도 URL → 언론 보도 1
            m = _copy.deepcopy(_base)
            items = (((m.get('meta') or {}).get('press') or {}).get('items') or [])
            if items:
                px = _copy.deepcopy(items[0])
                px['title'] = '시뮬레이션 새 보도'
                px['date'] = _today
                px['links'] = [{'label': '(시뮬레이션)', 'url': 'https://sim.invalid/check-new-press-1'}]
                items.insert(0, px)
                st = _run(br, m)
                if not (_cnt(st, 'press') == 1 and not st.get('errs')):
                    errs.append(f"배지 자동 검증 양성(새 보도 URL): 언론 보도 {_cnt(st, 'press')} (기대 1) errs={st.get('errs')}")

            # 양성 대조 3: 특별 보고 last 날짜 변경 → 특별 보고 1
            m = _copy.deepcopy(_base)
            _picked = False
            for t in ((((m.get('meta') or {}).get('special') or {}).get('topics')) or []):
                if not isinstance(t, dict) or t.get('closed') or not isinstance(t.get('last'), str):
                    continue
                if t.get('from') and not (str(t.get('from')) <= _today <= str(t.get('until') or '9999-12-31')):
                    continue
                t['last'] = _today if t['last'] != _today else _day(1)
                t['status_asof'] = _today + 'T12:00'
                _picked = True
                break
            if _picked:
                st = _run(br, m)
                if not (_cnt(st, 'special') >= 1 and not st.get('errs')):
                    errs.append(f"배지 자동 검증 양성(특별 보고 last 날짜 변경): 특별 보고 {_cnt(st, 'special')} (기대 1 이상) errs={st.get('errs')}")

            # 양성 대조 4: 업무 참고 새 관련 글 → 업무 참고 1
            m = _copy.deepcopy(_base)
            et_topics = ((m.get('everytime') or {}).get('topics') or [])
            if et_topics:
                et_topics[0].setdefault('more', []).append({'t': '2099-01-01 23:59', 'title': '시뮬레이션 새 관련 글', 'likes': 1, 'comments': 1})
                st = _run(br, m)
                if not (_cnt(st, 'everytime') >= 1 and not st.get('errs')):
                    errs.append(f"배지 자동 검증 양성(업무 참고 새 관련 글): 업무 참고 {_cnt(st, 'everytime')} (기대 1 이상) errs={st.get('errs')}")

            # 양성 대조 5: 업무 참고 새 사안 key → 업무 참고 1
            m = _copy.deepcopy(_base)
            et_topics = ((m.get('everytime') or {}).get('topics') or [])
            if et_topics:
                nt = _copy.deepcopy(et_topics[0])
                nt['key'] = 'sim-check-new-case'
                nt['title'] = '시뮬레이션 새 사안'
                nt['short'] = '시뮬레이션'
                et_topics.append(nt)
                st = _run(br, m)
                if not (_cnt(st, 'everytime') >= 1 and not st.get('errs')):
                    errs.append(f"배지 자동 검증 양성(업무 참고 새 사안 key): 업무 참고 {_cnt(st, 'everytime')} (기대 1 이상) errs={st.get('errs')}")

            # 양성 대조 6: 같은 일정 날짜 변경 → 신규 0·일정 변경 표시 1
            m = _copy.deepcopy(_base)
            _chg_done = False
            for po in (m.get('posts') or []):
                if not isinstance(po, dict):
                    continue
                for e in (po.get('ev') or []):
                    if isinstance(e, dict):
                        if e.get('s') == _day(-1) and e.get('e') == _day(2):
                            continue
                        e['s'] = _day(-1)
                        e['e'] = _day(2)
                        _chg_done = True
                        break
                if _chg_done:
                    break
            if _chg_done:
                st = _run(br, m)
                if not (_cnt(st, 'schedule') == 0 and int(st.get('chg') or 0) >= 1 and not st.get('errs')):
                    errs.append(f"배지 자동 검증 양성(일정 날짜 변경): 일정 신규 {_cnt(st, 'schedule')}·일정 변경 표시 {st.get('chg')} (기대 0·1 이상) errs={st.get('errs')}")

            br.close()
    except Exception as exc:  # noqa: BLE001
        errs.append(f'배지 자동 검증 실행 중 오류: {exc}')
    finally:
        try:
            _srv.shutdown()
        except Exception:  # noqa: BLE001
            pass
    return errs


# ── 2026-12-19 15:49 특별 보고 사안 구분(C6)·따라오는 제목줄(S2) 검사 ─────
# 사안 구분선(사안 1 / 2), 왼쪽 3px 남색 막대, 제목(h2) 동그라미 번호(26px), 따라오는 제목줄(sticky, S2),
# 번호 순서(카카오톡 보고·첫 화면 목록·전일 대비 변동·특별 보고 탭) 통일을 검사한다.
# 사용자 지정 스타일(구분선 12.5px, 따라오는 제목줄 13px 등)은 7단계 변수 규칙과 별개로 이 블록에서만 확인한다.
def check_special_section_ui():
    errs = []
    css = globals().get('_css', '')
    app = globals().get('_app', '')
    if not css or not app:
        return errs
    # ── 2026-12-20 특별 보고 사안 카드 F안(남색 머리띠 + 3-5 띠는 제목만, 딱지는 아래로) ──
    for pat, why in [
        (r'\.tabh\{[^}]*margin:0 0 18px', '③ 시각 줄 아래~본문 18px 간격(.tabh margin 0 0 18px)'),
        (r'#v-special \.tabh\{[^}]*margin-bottom:18px', '특별 보고 머리말 아래 첫 사안 카드 18px 간격'),
        (r'#v-special \.tp\{[^}]*padding:0!important[^}]*background:#fff;border:1px solid #e2e4e8;border-radius:12px', '사안 흰 카드(.tp: 흰 바탕·#e2e4e8 1px 테두리·12px 모서리)'),
        (r'#v-special \.tp\+\.tp\{[^}]*margin-top:24px', '카드끼리 24px 간격(.tp+.tp margin-top:24px)'),
        (r'#v-special \.tp \.tpband\{[^}]*background:var\(--tint-4\);padding:12px 14px;border-radius:12px 12px 0 0', '옅은 남색 머리띠(.tpband: #eef2f9·안쪽 12px 14px·위 모서리 둥글게)'),
        (r'#v-special \.tp \.tpband \.tplab\{[^}]*font-size:var\(--fs-badge\)[^}]*font-weight:700[^}]*color:var\(--label-tint\)', "'사안 1' 작은 이름표(.tplab: 12px·굵게·#5d73a3)"),
        (r'#v-special \.tp \.tpband h2\{[^}]*margin:3px 0 0;color:var\(--panel-ink\)', '머리띠 제목(var(--panel)·이름표 아래 3px)'),
        (r'#v-special \.tp \.tpband \.spbg\{[^}]*color:var\(--mute\)', '머리띠 배경 한 줄(회색 var(--mute))'),
        (r'#v-special \.tp \.tpbody\{[^}]*padding:0 14px 14px', '카드 본문 좌우 14px(.tpbody padding:0 14px 14px)'),
        (r'#v-special \.tp \.tps\{[^}]*position:sticky[^}]*top:var\(--sticky-top', '따라오는 제목줄(.tps: position sticky·top var(--sticky-top))'),
        (r'#v-special \.tp \.tps-b\{[^}]*border-bottom:1px solid #d8dde6[^}]*background:var\(--tint-4\);color:var\(--panel-ink\)[^}]*font-size:13px;font-weight:600', '따라오는 제목줄(.tps-b: 옅은 남색 #eef2f9·남색 글씨 #14284f·아래 1px solid #d8dde6·13px·600)'),
        (r'#v-special \.tp \.tps-b\{[^}]*visibility:hidden', '따라오는 제목줄 기본 숨김(visibility:hidden)'),
        (r'#v-special \.tp \.tps\.on \.tps-b\{[^}]*visibility:visible', '따라오는 제목줄 표시(.tps.on .tps-b)'),
        (r'#v-special \.tp \.tps-n\{[^}]*font-size:var\(--fs-badge\)[^}]*color:var\(--label-tint\)', "따라오는 제목줄 '사안 1' 이름표(.tps-n: 12px·#5d73a3)"),
        (r'#v-special \.tp \.tps-t\{[^}]*white-space:nowrap;overflow:hidden;text-overflow:ellipsis', '따라오는 제목줄 말줄임(…)'),
        (r'main\{[^}]*overflow-x:clip', 'main overflow-x:clip(sticky 동작)'),
    ]:
        if not re.search(pat, css):
            errs.append(f'styles.css: {why} 없음')
    # 2026-12-20 특별 보고 옅은 남색 머리띠(#eef2f9): 옛 진한 남색 바탕(#14284f)·연한 글씨(#aebbe0·#c9d3ea)가 머리띠에 남아 있지 않은지
    if re.search(r'#v-special \.tp \.tpband\{[^}]*background:#14284f', css) or re.search(r'#v-special \.tp \.tps-b\{[^}]*background:#14284f', css):
        errs.append('styles.css: 특별 보고 머리띠/따라오는 제목줄에 옛 진한 남색 바탕(#14284f)이 남아 있음 — #eef2f9로 바꿀 것')
    if re.search(r'#v-special \.tp \.tpband \.tplab\{[^}]*color:#aebbe0', css) or re.search(r'#v-special \.tp \.tps-n\{[^}]*color:#aebbe0', css):
        errs.append("styles.css: 특별 보고 '사안 N' 이름표에 옅은 흰 글씨(#aebbe0)가 남아 있음 — #5d73a3로 바꿀 것")
    if re.search(r'#v-special \.tp \.tpband \.spbg\{[^}]*color:#c9d3ea', css) or re.search(r'#v-special \.tp \.tpband h2\{[^}]*color:#fff', css):
        errs.append('styles.css: 특별 보고 머리띠 제목(흰색)·배경 줄(#c9d3ea) 옛 색이 남아 있음 — 옅은 남색 바탕에 #14284f·var(--mute)')
    if not re.search(r'#v-special \.tp \.sprmeta\{[^}]*display:inline-block[^}]*max-width:100%[^}]*white-space:nowrap', css):
        errs.append('styles.css: 출처·원문 한 덩어리(.sprmeta: inline-block·max-width 100%·white-space nowrap) 없음')
    if not re.search(r'#v-special \.tp \.sprmeta \.spsrc\{[^}]*white-space:nowrap', css):
        errs.append('styles.css: 한 덩어리 안 출처 글자 줄바꿈 방지(.sprmeta .spsrc white-space:nowrap) 없음')
    # F안에서 없앤 옛 요소: 사안 구분선(.tpd)·왼쪽 세로 막대(.tpb)·동그라미 번호(.tpn)
    if re.search(r'\.tpd(?![a-z])', css):
        errs.append('styles.css: 옛 사안 구분선(.tpd) 규칙이 남아 있음 — F안에서 없앰')
    if re.search(r'\.tpb(?![a-z])', css):
        errs.append('styles.css: 옛 왼쪽 세로 막대(.tpb) 규칙이 남아 있음 — F안에서 없앰')
    if re.search(r'\.tpn(?![a-z])', css):
        errs.append('styles.css: 옛 동그라미 번호(.tpn) 규칙이 남아 있음 — F안에서 없앰')
    if 'border-left:3px solid #1e3a8a' in css:
        errs.append('styles.css: 왼쪽 3px 남색 세로선(border-left:3px solid #1e3a8a)이 남아 있음')
    if re.search(r'[^-]main\{[^}]*overflow-x:hidden', css):
        errs.append('styles.css: main overflow-x:hidden이 남아 있어 sticky가 동작하지 않음 — overflow-x:clip으로 바꿀 것')
    for need, why in [
        ('<div class="tps"><button type="button" class="tps-b"', '따라오는 제목줄 버튼(.tps > button.tps-b) 렌더링'),
        ('<span class="tps-n">사안 ${i+1}</span><span class="tps-t">${E(t.title)}</span>', "따라오는 제목줄 '사안 1' 이름표 + 제목"),
        ('<div class="tpband"><span class="tplab">사안 ${i+1}</span><h2 class="tpht">${E(t.title)}</h2>', '남색 머리띠 세 줄: 사안 이름표·제목·배경'),
        ('${band}<div class="tpbody">${badges}${ovb}${sprLines(t)}${spDetail(t)}</div></section>', '머리띠(.tpband) 아래 본문(.tpbody) 순서: 딱지 줄(.sphd) → 개요(.spov) → 판단·근거 표(sprLines) → 4개 독립 펼침(spDetail)'),
        ('const spSticky=()=>', '따라오는 제목줄 표시 판정(spSticky)'),
        ("--sticky-top", '헤더/메뉴 높이 CSS 변수(--sticky-top)'),
        ("bar.classList.toggle('on',r.bottom<=H+1&&sec.getBoundingClientRect().bottom>H)", '제목(h2)이 헤더 아래로 나갈 때만 따라오는 제목줄 표시'),
        ('const spGoTop=sec=>', '따라오는 제목줄 클릭 이동(spGoTop)'),
        ("b.onclick=()=>{const sec=b.closest('.tp');if(sec)spGoTop(sec)}", '따라오는 제목줄 클릭·키보드(button) 이동 연결'),
        ('if(!stRaf)stRaf=requestAnimationFrame(spSticky)', '헤더 접힘·펼침 시 --sticky-top 갱신'),
    ]:
        if need not in app:
            errs.append(f'app.js: {why} 없음 — {need}')
    for gone, why in [('<div class="tpd" role="separator"', '사안 구분선(.tpd) 렌더링'),
                      ('<div class="tpb">', '왼쪽 세로 막대(.tpb) 래퍼'),
                      ('<span class="tpn" aria-hidden="true">', '제목 앞 동그라미 번호(.tpn)')]:
        if gone in app:
            errs.append(f'app.js: F안에서 없앤 옛 요소가 남아 있음 — {why}')
    # 번호 순서 통일: 카카오톡(i+1.) · 첫 화면 목록(.spn, i+1.) · 전일 대비 변동(spNamed = spNo+1.)이 모두 T_ 순서를 쓴다.
    if not re.search(r'const spNo=t=>T_\.indexOf\(t\)\+1;', app) or 'const spNamed=t=>`${spNo(t)}. ${t.short||t.title}`;' not in app:
        errs.append('app.js: 사안 번호 도우미(spNo·spNamed, T_ 순서 1부터) 없음')
    if '<span class="spn">${i+1}.</span>${E(t.short||t.title)}' not in app:
        errs.append('app.js: 첫 화면 특별 보고 목록(.spl3) 사안 이름 앞 번호(.spn) 없음')
    if 'T_.slice(0,3).map((t,i)=>' not in app:
        errs.append('app.js: 첫 화면 목록 번호가 T_ 순서(i)와 다름')
    if "TT.forEach((t,i)=>{const st0=ST.find(x=>x&&spKey(x)===spKey(t))||{},R=" not in app or "out.push('',`[${i+1}. ${rpt(t.short||t.title)}] (${[tr,st].filter(Boolean).join(' · ')})`)" not in app:
        errs.append('app.js: 카카오톡 보고 사안 머리([번호. 사안명] (추이 · 공식 변동))가 T_ 순서·새 형식과 다름')
    for need, why in [
        ('const ST=(STAFF&&STAFF.special&&Array.isArray(STAFF.special.topics))?STAFF.special.topics:[];', '카카오톡 보고가 잠금 해제 페이로드(STAFF.special.topics)에서 report를 찾는 안전장치'),
        ('const TT=T_.length?T_:buildTopics();', '카카오톡 보고 사안 목록이 비었을 때 buildTopics로 채움'),
        ('(st0.report||{})', 'T_에 report가 없으면 잠금 해제 페이로드 report로 대신함'),
        ('unlocked=!LOCKED&&!!STAFF;', '카카오톡 여론 줄 잠금 해제 상태에서만 포함(!LOCKED)'),
        ("if(unlocked&&R.opinion&&R.opinion.text)out.push('- 여론: '", '카카오톡 여론 줄(잠금 해제 시만)'),
        ("const B=spBrief(tt).slice(0,3);if(B.length)B.forEach(x=>out.push('- '+rpt(x)));", 'report가 없을 때 빈 문구 대신 brief로 채우는 안전장치'),
        ("[t.gist,t.impact].map(x=>rpt(oneL(x||'',90)))", 'brief도 없을 때 gist·impact로 채우는 안전장치(제목 줄만 나오지 않게)'),
        ("const SPR_TR={up:'확산',flat:'유지',down:'진정'}", '추이 딱지 단어(확산·유지·진정)'),
        ("const sprTrend=t=>", '추이 딱지 렌더러(무엇의 추이인지: ↑ 여론 확산·→ 언론 유지)'),
        ("const sprDeadlines=t=>", '다음 고비에서 정기 갱신 제외(sprDeadlines)'),
        ("const SPSTAT_LABEL={'변동 없음':'공식 변동 없음','추가 동향':'공식 추가 동향'};", '공식 변동 딱지 문구(공식 변동 없음·공식 추가 동향)'),
        ("const spStatLabel=t=>", '공식 변동 딱지 라벨 함수(spStatLabel)'),
        ("const tr=sprTrend(tt),st=R.change_note?('공식 변동: '+rpt(R.change_note)):spStatLabel(t);", '카카오톡 사안 머리 추이·공식 변동(change_note가 있으면 공식 변동: 무엇) 라벨 조합'),
        ("sprDeadlines(tt).slice(0,3)", '카카오톡 다음 고비가 병합한 report(tt)를 읽음'),
    ]:
        if need not in app:
            errs.append(f'app.js: {why} 없음 — {need}')
    if re.search(r'out\.push\([^\n]*spStat\(t\)', app.split('const spKakao=')[1].split('const RULE_JUDGE_RE')[0] if 'const spKakao=' in app else ''):
        errs.append('app.js: 카카오톡 보고 문구에 옛 상태 라벨(spStat)이 남아 있음 — spStatLabel(공식 변동 없음·공식 추가 동향)을 쓸 것')
    # ── 2026-12-20 특별 보고 1단계 '보고자료' 형식(C-4 '판단 / 근거' 표) 첫 화면 검사 ──
    for need, why in [
        ('class="sphd"', '사안 머리(.sphd)'),
        ('배경: ${E(R.background)}', '회색 배경 한 줄("배경: …")'),
        ('전일 대비: ${E(R.change)}', '전일 대비 한 줄(R.change)'),
        ('class="sptrend ${E(R.trend||\'\')}"', '추이 딱지(↑ 여론 확산·→ 언론 유지·↓ 여론 진정)'),
        ('const sprConcl=t=>', '판단 나눔 함수(sprConcl: {next, school} 또는 옛 문장을 "→" 앞뒤로 분리)'),
        ('const sprChips=t=>', '날짜 딱지 렌더러(sprChips: report.deadlines)'),
        ('<dt>앞으로</dt>', "'판단' 앞으로 줄"),
        ('<dt>학교는</dt>', "'판단' 학교는 줄"),
        ('<p class="spgrp">판단</p>', "작은 묶음 제목 '판단'(.spgrp)"),
        ('<p class="spgrp spgrp-b">근거</p>', "작은 묶음 제목 '근거'(.spgrp.spgrp-b · 위 옅은 실선 1px)"),
        ('<div class="spc4">', "'판단 / 근거' 한 표(.spc4 · 위 옅은 점선 1px)"),
        ('${sprLines(t)}', '판단·근거 표(앞으로·학교는·상황·여론·규정) 렌더링'),
        ('${spDetail(t)}', '보고자료 상세 4개 독립 펼침(spDetail) 렌더링'),
        ('<div class="spx">${tlD}${rlD}${brD}${refD}</div>', '네 펼침 형제 묶음(.spx) — 빈 펼침은 생략'),
        ('class="dp spx-i spx-tl"', '① 경과 독립 펼침'),
        ('class="dp spx-i spx-rl"', '② 규정 독립 펼침'),
        ('class="dp spx-i spx-br"', '③ 경우별 대응 독립 펼침'),
        ('class="dp spx-i spx-ref"', '④ 참고 자료(원문·출처) 독립 펼침'),
        ('학교가 할 일은 검토 의견이며, 확인 결과에 따라 달라질 수 있음', '검토 의견 각주(12px 회색)'),
        ("row('상황',R.situation)", "'근거' 상황 줄"),
        ("row('여론',R.opinion)", "'근거' 여론 줄"),
        ("row('규정',R.rule)", "'근거' 규정 줄"),
        ('spdd">${sprDday(x.date)}', '날짜 딱지 D-day(동적 계산)'),
        ('class="spdt"', '날짜 딱지 날짜·시각 굵게'),
        ('class="spev"', '날짜 딱지 일정 이름 회색'),
        ('<ol class="spdl">', '날짜 딱지 목록(.spdl)'),
        ('<ol class="sptl">', '학교가 할 일 번호 목록(.sptl)'),
    ]:
        if need not in app:
            errs.append(f'app.js: 보고자료 형식 요소 없음 — {why} ({need})')
    # 2026-12-20 C-4: '전일 대비: …' 줄(.spchg)은 딱지 줄(.sphd) 안에 두고, 결론 상자(.spone)·다음 고비 상자(.spdue)·학교가 할 일 묶음(.sptodo)은 없앴다.
    _hi = app.find('const badges=`')
    _hln = app[_hi:app.find('\n', _hi)] if _hi >= 0 else ''
    if _hi < 0:
        errs.append('app.js: 사안 머리 딱지 줄(const badges=`…`) 없음')
    elif 'spchg' not in _hln:
        errs.append('app.js: 전일 대비 줄(.spchg)이 딱지 줄(.sphd) 안에 없음 — C-4는 딱지 줄 아래 붙여 개요·표와 분리')
    for _gone, _gw in [('class="spone"', '옛 결론 문장(.spone)'), ('sprDue(', '옛 다음 고비 상자 함수(sprDue)'),
                       ('sprTodo(', '옛 학교가 할 일 묶음 함수(sprTodo)'), ('class="spdue"', '옛 다음 고비 상자(.spdue)'),
                       ('class="sptodo"', '옛 학교가 할 일 묶음(.sptodo)')]:
        if _gone in app:
            errs.append(f'app.js: C-4에서 없앤 {_gw}가 남아 있음')
    for _n, _l in [('<p class="spgrp">판단</p><dl class="sp3">${nxt}${sch}</dl>', "'판단' 묶음(앞으로 → 학교는)"),
                   ('<p class="spgrp spgrp-b">근거</p><dl class="sp3">${ground}</dl>', "'근거' 묶음(상황·여론·규정)")]:
        if _n not in app:
            errs.append(f'app.js: {_l} 구조 없음 — {_n}')
    for _kw in ('- 앞으로:', '- 학교는:', '- 상황:', '- 여론:', '- 규정:'):
        if _kw not in app:
            errs.append(f'app.js: 카카오톡 보고 C-4 줄 없음 — {_kw}')
    _kseg = app.split('const spKakao=')[1].split('const RULE_JUDGE_RE')[0] if 'const spKakao=' in app else ''
    if _kseg:
        _kp = [_kseg.find(x) for x in ("'- 앞으로: ", "'- 학교는:'", "'- 상황: '", "'- 여론: '", "'- 규정: '")]
        if any(x < 0 for x in _kp) or _kp != sorted(_kp):
            errs.append('app.js: 카카오톡 보고 줄 순서가 개요 → 앞으로 → 학교는 → 상황 → 여론 → 규정이 아님')
        if '- 결론:' in _kseg or '- 다음 고비:' in _kseg or '- 학교가 할 일:' in _kseg:
            errs.append('app.js: 카카오톡 보고에 옛 줄(- 결론:/- 다음 고비:/- 학교가 할 일:)이 남아 있음')
        if 'out.push(`  ${k+1}) ${rpt(x)}`)' not in _kseg:
            errs.append('app.js: 카카오톡 학교는 할 일 번호 목록(두 칸 들여쓰기 1) …) 없음')
    _spa = app.find('function special(){'); _spb = app.find('\n}\n', _spa) if _spa >= 0 else -1
    _spfn = app[_spa:_spb] if _spa >= 0 and _spb > _spa else ''
    for gone, why in [('vdBlock(t)', '판단·조치·다음 확인일 표'), ('spEtBlock(t)', '학생 여론(업무 참고) 칸'),
                      ('g3(spRows(t))', '주요 내용·확산 현황·대학 영향 표'), ('spTop()', '전일 대비 변동 상자'),
                      ('class="spet"', '학생 여론 칸(.spet)')]:
        if gone in _spfn:
            errs.append(f'app.js: 특별 보고 첫 화면에 옛 중복 칸({why})이 남아 있음 — 보고자료 1~5로 합칠 것')
    for pat, why in [
        (r'#v-special \.tp \.spc4\{[^}]*border-top:1px dashed var\(--line\)', '개요와 표 사이 옅은 점선 1px 하나(.spc4 border-top:1px dashed var(--line))'),
        (r'#v-special \.tp \.spgrp\{[^}]*font-size:11\.5px;[^}]*font-weight:700;[^}]*color:#8a909b', "작은 묶음 제목 '판단'·'근거'(.spgrp: 11.5px·굵게 700·#8a909b)"),
        (r'#v-special \.tp \.spgrp-b\{[^}]*border-top:1px solid var\(--line\)', "'근거' 묶음 위 옅은 실선 1px(.spgrp-b border-top:1px solid var(--line))"),
        (r'#v-special \.tp \.sp3 \.spr\{[^}]*grid-template-columns:48px minmax\(0,1fr\);gap:0 10px', '다섯 줄 한 표(.sp3 .spr: 이름 칸 48px·칸 사이 10px)'),
        (r'#v-special \.tp \.sp3 dt\{[^}]*width:48px;[^}]*font-size:var\(--fs-meta\);font-weight:700;[^}]*color:var\(--accent-sm\)', '이름 칸(48px·12.5px·굵게·var(--accent-sm))'),
        (r'#v-special \.tp \.sp3 dd\{[^}]*font-size:var\(--fs-sub\);line-height:1\.6', '표 본문(14px·줄 간격 1.6)'),
        (r'#v-special \.tp \.sp3 dd \.spv strong\{[^}]*font-weight:600;[^}]*color:var\(--blue\)', "'앞으로'·'학교는' 날짜 강조(strong: 600·var(--blue))"),
        (r'#v-special \.tp \.sp3 dd \.sptl li\{[^}]*font-size:var\(--fs-sub\)', '학교가 할 일 목록 14px(.sp3 dd .sptl li)'),
        (r'#v-special \.tp \.spsrc\{[^}]*font-size:11\.5px;[^}]*color:#8a909b', '문장 끝 출처 회색 글자(.spsrc: 11.5px·#8a909b)'),
        (r'#v-special \.tp \.spsrc\{[^}]*border:0;', '출처 글자에 테두리 없음(.spsrc border:0)'),
        (r'#v-special \.tp \.spdl li\{[^}]*border:0;[^}]*border-radius:6px;background:var\(--soft\)', '날짜 딱지(.spdl li: 테두리 없음·옅은 회색 바탕 var(--soft))'),
        (r'#v-special \.tp \.spdd\{[^}]*color:var\(--hot\)', '날짜 딱지 D-day 빨강 굵게(.spdd --hot)'),
        (r'#v-special \.tp \.spdt\{[^}]*font-weight:700', '날짜 딱지 날짜·시각 굵게(.spdt)'),
        (r'#v-special \.tp \.spev\{[^}]*color:var\(--mute\)', '날짜 딱지 일정 이름 회색(.spev)'),
        (r'#v-special \.tp \.spfn\{[^}]*font-size:12px;[^}]*color:var\(--mute\)', '검토 의견 안내 12px 회색(.spfn)'),
        (r'#v-special \.tp \.spchg\{[^}]*font-size:var\(--fs-meta\)[^}]*color:var\(--mute\)[^}]*white-space:normal', '전일 대비 줄(끝까지 보이는 줄바꿈 허용·12.5px 회색 .spchg)'),
        (r'#v-special \.tp \.sprmore\{[^}]*font-size:11\.5px;[^}]*color:#8a909b[^}]*white-space:nowrap', '원문 ○건 접힘 버튼(.sprmore: 11.5px·#8a909b·줄바꿈 방지)'),
        (r'#v-special \.tp \.sprefs\[hidden\]\{display:none\}', '스토리 원문 목록 접힘(.sprefs[hidden])'),
        (r'#v-special \.tp \.spleg\{[^}]*display:block', '출처 안내 한 줄(.spleg)'),
    ]:
        if not re.search(pat, css):
            errs.append(f'styles.css: {why} 없음')
    # C-4에서 없앤 옛 모양(.spone·.spdue·.sptodo)이 남지 않았는지 (주석은 빼고 본다)
    _cssnc = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    for _gp, _gw in [(r'\.spone\b', '옛 한 줄 결론 문장(.spone)'), (r'\.spdue\b', '옛 다음 고비 날짜 상자(.spdue)'), (r'\.sptodo\b', '옛 학교가 할 일 묶음(.sptodo)')]:
        if re.search(_gp, _cssnc):
            errs.append(f'styles.css: C-4에서 없앤 {_gw} 규칙이 남아 있음')
    if re.search(r'#v-special \.tp \.spov\{[^}]*border', _cssnc):
        errs.append('styles.css: 개요(.spov)에 테두리가 생김 — 개요와 표 사이 옅은 점선 1px 하나만(.spc4) 두어야 함')
    if re.search(r'\.spsrc-(?:feed|press|et|rule|story)\{', css):
        errs.append('styles.css: 옛 색깔 출처 딱지(.spsrc-*) 규칙이 남아 있음 — 회색 글자(.spsrc #8a909b)로 통일')
    if re.search(r'#v-special \.tp \.spsrc\{[^}]*border-radius:999px', css) or 'border:1px solid currentColor' in css.split('#v-special .tp .spsrc{',1)[-1].split('}',1)[0]:
        errs.append('styles.css: 출처 글자(.spsrc)에 옛 알약 테두리(border-radius:999px·border:1px solid currentColor)가 남아 있음')
    if re.search(r'#v-special \.tp \.spchg\{[^}]*white-space:nowrap', css) or re.search(r'#v-special \.tp \.spchg\{[^}]*text-overflow:ellipsis', css):
        errs.append('styles.css: 전일 대비 줄(.spchg)에 말줄임(nowrap/ellipsis)이 남아 있음 — 줄바꿈 허용')
    if re.search(r'#v-special \.tp \.sp3 \.spr[^{]*\{[^}]*border-top:1px dashed', css):
        errs.append('styles.css: 판단·근거 표 줄(.sp3 .spr)에 점선 구분선이 남아 있음 — 개요와 표 사이 점선 1px 하나만 두고 줄은 여백으로만 구분')
    for need, why in [
        ('<span class="tplab">사안 ${i+1}</span>', "머리띠 '사안 1' 이름표(.tplab)"),
        ('const sprTag=x=>`<span class="spsrc">${E(x)}</span>`;', '출처 한 글자 회색 렌더러(sprTag: .spsrc 색 구분 클래스 없음)'),
        ("sprTags=v=>{const L=(v.src||[]).filter(sprSrcVis);return L.length?sprTag(L.map(srcLabel).join('·')):''}", "출처 이어 쓰기(실제 출처 이름 '인스타그램·인스타그램 스토리'처럼 ·로 이음:sprTags·srcLabel)"),
        ('const sprStoryRefs=v=>', '스토리 원문 접힘 렌더러(sprStoryRefs)'),
        ('const sprMeta=(src,srf)=>', '출처 글자 + 원문 접힘 버튼 한 덩어리 래퍼(sprMeta)'),
        ('const sprMeta=(src,srf)=>(src||srf)?` <span class="sprmeta">${[src,srf].filter(Boolean).join(\' \')}</span>`:\'\';', '출처·원문 한 덩어리(inline-block) 마크업(.sprmeta)'),
        ('${sprMeta(src,srf)}', '핵심 3줄 줄 끝 출처·원문 한 덩어리 적용(sprMeta(src,srf))'),
        ('class="sprmore" aria-expanded="false" data-n="${live.length}">· 원문 ${live.length}건 ›</button>', "'· 원문 ○건 ›' 한 줄 접힘 버튼"),
        ("if(!live.length)return '';", "모두 만료된 스토리 근거 줄은 아무것도 표시하지 않음(sprStoryRefs)"),
        ("b.onclick=()=>{const n=b.nextElementSibling;if(!n)return;const hid=n.hidden;n.hidden=!hid;b.setAttribute('aria-expanded',String(hid));b.textContent=hid?'· 원문 접기 ‹':`· 원문 ${b.dataset.n}건 ›`}", '원문 ○건 버튼 클릭 시 원문 목록 펼침/접기'),
        ('<p class="spleg">출처는 문장 끝 회색 글자</p>', '출처 안내 한 줄(.spleg)'),
    ]:
        if need not in app:
            errs.append(f'app.js: F안 요소 없음 — {why} ({need})')
    # ── 2026-12-20 특별 보고 2단계 '자세히 보기' 개편 검사 ──
    for need, why in [
        ("const sprUnlocked=()=>!LOCKED&&!!STAFF", '잠금 해제 판정(sprUnlocked: !LOCKED && STAFF)'),
        ("const sprSrcVis=s=>s!=='업무 참고'||sprUnlocked()", '업무 참고 줄 잠금 해제 상태에서만 표시(sprSrcVis)'),
        ('<ol class="sptl2">', '2단계 통합 경과 목록(ol.sptl2 — ① 경과 펼침 안)'),
        ("sptl-i${x.hot?' hot':''}", '통합 경과 항목(hot 빨간 점)'),
        ('<table class="sprt2">', '2단계 규정 쟁점 표(table.sprt2 — ② 규정 펼침 안)'),
        ('<th>쟁점</th><th>근거(조문)</th><th>현재 상태</th><th>판정</th>', '규정 쟁점 표 컬럼(쟁점·근거(조문)·현재 상태·판정)'),
        ("enrRuleRef(t)?`<p class=\"spfn\">${E(enrRuleRef(t))}</p>`", '재학생 기준 실제 수치 각주(enrRuleRef, 표 아래)'),
        ('<div class="spbr">', '2단계 경우별 대응 카드 묶음(.spbr — ③ 경우별 대응 펼침 안)'),
        ('class="spbc"', '경우별 대응 카드(.spbc)'),
        ("data-lbl=\"참고 자료(원문·출처)\" data-lbl-open=\"참고 자료(원문·출처) 접기\"", '참고 자료(원문·출처)(details) 제목'),
        ('const dpInnerRaw=t=>', '참고 자료(원문·출처) 렌더러(dpInnerRaw: 규정 판정·주요 경과 제외)'),
        ('const spRuleBoxes=t=>', '규정 상세 렌더러(spRuleBoxes)'),
        ('class="dp spx-i spx-rl"', '② 규정 독립 펼침 상자(details.dp.spx-i.spx-rl)'),
        ('class="dp spx-i spx-ref"', '④ 참고 자료(원문·출처) 독립 펼침 상자(details.dp.spx-i.spx-ref)'),
        ('<div class="spruw">${rb}</div>', '규정 상세(spRuleBoxes)를 표 바로 아래 펼친 채로 둠(이중 펼침 없음)'),
        ('data-lbl-open="경과 접기"', "① 경과 열림 문구('경과 접기')"),
        ('data-lbl-open="규정 접기"', "② 규정 열림 문구('규정 접기')"),
        ('data-lbl-open="경우별 대응 접기"', "③ 경우별 대응 열림 문구('경우별 대응 접기')"),
        ('class="spjump" data-spjump="tl"', "근거 '상황' 줄 끝 '경과 ›' 버튼"),
        ('class="spjump" data-spjump="rl"', "근거 '규정' 줄 끝 '규정 ›' 버튼"),
        ('const spReveal=(sec,sel)=>', '항목 펼침 열고 따라오는 제목줄 높이만큼 띄워 부드럽게 스크롤(spReveal)'),
        ('data-sp-rule="${E(r.key)}"', "PC 3단 요약 칸 '규정 확인 필요' 항목 버튼(data-sp-rule)"),
        ('spPrintAll', '인쇄(@media print)에서 네 펼침 모두 열기(spPrintAll)'),
        ("const tlSum=`경과${TL.length?' '+TL.length+'건':''}`,rlSum=need?`규정 · 확인 필요 ${need}건`:'규정',brSum=`경우별 대응 ${BR.length}가지`;", "①②③ 펼침 summary 문구('경과 ○건'·'규정 · 확인 필요 ○건'(0건이면 '규정')·'경우별 대응 ○가지')"),
        ('brSum=`경우별 대응 ${BR.length}가지`', "③ 경우별 대응 summary 문구('경우별 대응 ○가지')"),
    ]:
        if need not in app:
            errs.append(f'app.js: 2단계 상세 펼침 요소 없음 — {why} ({need})')
    # 2026-12-21 4개 독립 펼침(#12664): 옛 통합 펼침·옛 접힌 규정 상세/참고 자료 상자가 남지 않았는지
    for _gone, _gw in [('<details class="dp spd">', '옛 통합 펼침(details.dp.spd)'), ('details class="dp spd2"', '옛 접힌 규정 상세 상자(.spd2)'),
                       ('details class="dp spd3"', '옛 접힌 참고 자료(원문·출처) 상자(.spd3)'), ('경과·근거·규정 자세히 보기', '옛 통합 펼침 제목 문구'),
                       ('경과·근거·규정 접기', '옛 통합 펼침 접기 문구')]:
        if _gone in app:
            errs.append(f'app.js: 4개 독립 펼침 개편(#12664)에서 없앤 {_gw}가 남아 있음 — {_gone}')
    # ② 규정: 규정 상세를 따로 접지 않고 표 바로 아래 펼친 채로 둔다(이중 펼침 없음)
    if '규정 상세</summary>' in app or 'data-lbl="규정 상세"' in app:
        errs.append('app.js: 규정 상세를 따로 접는 details가 남아 있음 — 규정 쟁점 표 바로 아래 펼친 채로 둘 것(이중 펼침 없음)')
    if '원문·세부 자료' in app:
        errs.append('app.js: 옛 이름 "원문·세부 자료"가 남아 있음 — "참고 자료(원문·출처)"로 바꿀 것')
    # ── 2026-12-20 참고 자료(원문·출처) 양식 통일 검사(#10471) ──
    for need, why in [
        ('const sprRefKind=u=>', '근거·출처 딱지 구분(규정·언론·자치 소식)'),
        ('const sprRefTitle=s=>', '참고 자료 소제목 앞 번호 제거·근거·출처 이름'),
        ('const sprRefRow=l=>', '근거·출처 한 줄(딱지 + 매체 (날짜) + 제목)'),
        ('const sprRefList=L=>', '근거·출처 촘촘한 목록(sprl)'),
        ('<h4 class="spv2-h">${E(tt)}</h4>', '참고 자료 소제목 .spv2-h 렌더링'),
        ('(s.li&&s.li.length?`<ol class="sptl">', '참고 자료 글머리 목록 .sptl(위 칸 목록과 같은 모양)'),
        ("tt==='기구별 선언 요지'&&note&&!noteDone", 'deep.note(공동 명의 설명)를 기구별 선언 요지 안으로 이동'),
        ('<span class="spref-m">${E(lead)}</span>', '근거·출처 매체·날짜 회색(.spref-m)'),
        ('<span class="spref-t">${E(title)}</span>', '근거·출처 제목(.spref-t)'),
        ('<h4 class="spv2-h">${sgl} ${L.length}건</h4>', '개별 게시물 소제목 .spv2-h'),
        ('<h3>${E(p.title)}</h3><p class="sgm">${E(org(p))} · ${fd(p.at)} · 좋아요 ', '개별 게시물 제목 + 기구·날짜·좋아요 12.5px 회색 한 줄(.sgm)'),
    ]:
        if need not in app:
            errs.append(f'app.js: 참고 자료 양식 통일(#10471) 요소 없음 — {why} ({need})')
    _dpi = app.find('const dpInnerRaw=t=>')
    _dpx = app.find('const spDetail=', _dpi) if _dpi >= 0 else -1
    _dpseg = app[_dpi:_dpx] if _dpi >= 0 and _dpx > _dpi else ''
    for gone, why in [
        ('<div class="dps"><h4>${E(s.t)}</h4>', '참고 자료 옛 명조 18px 번호 소제목'),
        ('<div class="bar"><span>좋아요 ', '개별 게시물 옛 좋아요 막대 줄(.bar)'),
    ]:
        if gone in _dpseg:
            errs.append(f'app.js: 참고 자료 양식 통일(#10471) 이전 모습이 남아 있음 — {why}')
    if '<span class="m">${E(org(p))} · ${fd(p.at)}</span><h3>' in app:
        errs.append('app.js: 개별 게시물 옛 기구·날짜 한 줄(.m) + 제목 구조가 남아 있음 — .sgm 한 줄로 모을 것')
    for pat, why in [
        (r'\.dps p\{[^}]*font-size:var\(--fs-body\)[^}]*line-height:1\.55', '참고 자료 본문 15px·행간 1.55(.dps p)'),
        (r'\.dps ol\.sptl\{[^}]*margin', '참고 자료 글머리 목록(.dps ol.sptl)'),
        (r'#v-special \.tp \.spx-ref \.dps>ul\.sprl\{[^}]*display:grid', '근거·출처 촘촘한 목록(.sprl: grid, 구분선 없음)'),
        (r'#v-special \.tp \.spx-ref \.dps>ul\.sprl a\{[^}]*font-size:var\(--fs-sub\)[^}]*line-height:1\.55', '근거·출처 한 줄 14px(.sprl a)'),
        (r'#v-special \.tp \.spx-ref \.dps>ul\.sprl \.spref-m\{color:var\(--mute\)', '근거·출처 매체·날짜 회색(.spref-m)'),
        (r'#v-special \.tp \.spdlg \.sg h3\{[^}]*font-size:var\(--fs-body\)[^}]*font-weight:700', '개별 게시물 제목 고딕 15px 굵게(.spdlg .sg h3)'),
        (r'#v-special \.tp \.spdlg \.sg \.sgm\{[^}]*font-size:var\(--fs-meta\)[^}]*color:var\(--mute\)', '개별 게시물 기구·날짜·좋아요 12.5px 회색 한 줄(.sgm)'),
    ]:
        if not re.search(pat, css):
            errs.append(f'styles.css: 참고 자료 양식 통일(#10471) 스타일 없음 — {why}')
    if re.search(r'\.dps>h4\{[^}]*Noto Serif', css) or '.dps>h4::before{' in css:
        errs.append('styles.css: 참고 자료 옛 명조 18px 번호 소제목(.dps>h4) 규칙이 남아 있음')
    if re.search(r'\.sg h3\{[^}]*Noto Serif', css) or 'Noto Serif KR","Noto Serif CJK KR","Nanum Myeongjo",serif;letter-spacing:-.02em}' in css and '.sg h3,' in css:
        errs.append('styles.css: 개별 게시물 제목(.sg h3)이 아직 명조(Noto Serif KR)로 지정돼 있음')
    _gt = _guide_text()
    if REF_GUIDE_RULE not in _gt:
        errs.append(f'WRITING-GUIDE.md: 참고 자료 규칙 문장 없음 — "{REF_GUIDE_RULE}"')
    if REF_UNIFY_RULE not in _gt:
        errs.append(f'WRITING-GUIDE.md: 참고 자료 양식 통일 규칙 문장 없음 — "{REF_UNIFY_RULE}"')
    for pat, why in [
        (r'#v-special \.tp \.sptl-i\.hot::before\{[^}]*background:var\(--hot\)', '통합 경과 최근 핵심 사건 빨간 점(.sptl-i.hot::before --hot)'),
        (r'#v-special \.tp \.sptl-x \.spsrc\{', '타임라인 줄 끝 출처 딱지(.sptl-x .spsrc)'),
        (r'#v-special \.tp \.sprt2\{[^}]*table-layout:fixed', '규정 쟁점 표(.sprt2: table-layout fixed)'),
        (r'#v-special \.tp \.sprt2 th,#v-special \.tp \.sprt2 td\{[^}]*overflow-wrap:anywhere', '규정 쟁점 표 칸 글자 줄바꿈'),
        (r'#v-special \.tp \.spbr\{[^}]*grid-template-columns', '경우별 대응 카드 배치(.spbr)'),
        (r'#v-special \.tp \.spx\{[^}]*flex-direction:column;gap:6px', '네 독립 펼침 묶음(.spx: 세로 배치·줄 사이 간격 6px)'),
        (r'#v-special \.tp \.spx-i\+\.spx-i::before\{[^}]*border-top:1px solid var\(--line\)', '펼침 줄 사이 옅은 구분선(.spx-i+.spx-i::before)'),
        (r'#v-special \.tp \.spx-i>summary\{[^}]*min-height:44px', '펼침 줄 높이 44px 이상(.spx-i>summary min-height:44px)'),
        (r'#v-special \.tp \.spx-i>summary::after\{content:none\}', '펼침 줄 요약 끝 문구 없음(.spx-i>summary::after)'),
        (r'#v-special \.tp \.spjump\{[^}]*font-size:11\.5px', "근거 줄 끝 '경과 ›'·'규정 ›' 작은 글씨(.spjump 11.5px)"),
        (r'@media print\{[\s\S]*?#v-special \.tp \.spx>details>summary\{display:flex!important\}', '인쇄에서 네 펼침 모두 펼침(@media print .spx>details)'),
        (r'@media print\{[\s\S]*?#v-special \.tp \.spx details>\*:not\(summary\)\{display:block!important\}', '인쇄에서 닫힌 펼침 내용까지 표시(@media print .spx details)'),
    ]:
        if not re.search(pat, css):
            errs.append(f'styles.css: 2단계 상세 펼침 스타일 없음 — {why}')
    # ── 2026-12-20 규정 상세 1:1 개편 검사(#10581) ──
    for need, why in [
        ('const spRuleBoxes=t=>{const D=(t&&t.report&&t.report.detail)||{},RT=Array.isArray(D.ruleTable)?D.ruleTable:[],RD=Array.isArray(t.rule_detail)?t.rule_detail:[];', '규정 상세가 규정 쟁점 표(ruleTable)와 1:1로 rule_detail을 읽음'),
        ("<p class=\"spru-t\"><b class=\"spru-i\">${E(iss)}</b><span class=\"jd ${JDK[j]||'jd-warn'}\">${E(j)}</span></p>", '규정 상세 칸 맨 위 쟁점 이름 + 판정 딱지'),
        ('<p class="spru-r">${E(d.reason)}</p>', '규정 상세 판단 이유 줄(spru-r)'),
        ('<dt>조문 요지</dt>', '규정 상세 조문 요지 라벨'),
        ("<ul class=\"spru-a\">${arts.map(x=>`<li>${E(enrRuleNote(x))}</li>`).join('')}</ul>", '규정 상세 조문 요지 조문별 한 줄 목록(spru-a) — 실제 인원 덧붙임 포함'),
        ("need=j!=='이상 없음'", "검토 의견은 '확인 필요'·'기한 초과 의심' 칸에만 두고 '이상 없음' 칸은 생략"),
        ('const spRuleItems=t=>', '규정 확인 집계용 특별 보고 규정 확인 항목(spRuleItems: ruleTable 행·rule_detail 이유·권장 대응)'),
        ('const spRuleNeedN=()=>T_.filter(t=>spRuleItems(t).length>0).length;', '규정 확인 필요 사안 수를 규정 쟁점 표 기준으로 셈(spRuleNeedN)'),
    ]:
        if need not in app:
            errs.append(f'app.js: 규정 상세 1:1(#10581) 요소 없음 — {why} ({need})')
    if 'if(!RT.length)' not in app:
        errs.append('app.js: 규정 상세가 규정 쟁점 표(ruleTable) 기준 1:1 칸을 그리지 않음 — 옛 deep.sec 판정 항목 경로만 남음')
    for pat, why in [
        (r'#v-special \.tp \.spru-t\{[^}]*display:flex[^}]*font-size:var\(--fs-body\)[^}]*line-height:1\.45', '규정 상세 칸 머리(.spru-t: 쟁점 이름 + 판정 딱지·15px)'),
        (r'#v-special \.tp \.spru-r\{[^}]*font-size:var\(--fs-body\)[^}]*line-height:1\.55', '규정 상세 판단 이유(.spru-r: 15px·1.55)'),
        (r'#v-special \.tp \.spru-a li\{[^}]*font-size:var\(--fs-meta\)[^}]*line-height:1\.55', '규정 상세 조문 요지 목록(.spru-a li: 12.5px --fs-meta·1.55)'),
    ]:
        if not re.search(pat, css):
            errs.append(f'styles.css: 규정 상세 1:1(#10581) 스타일 없음 — {why}')
    _g1t = _guide_text()
    if RD_SYNC_RULE not in _g1t:
        errs.append(f'WRITING-GUIDE.md: 규정 상세 1:1 규칙 문장 없음 — "{RD_SYNC_RULE}"')
    # ── 2026-12-25 #14857 특별 보고 개요 — 신문 기사형(제목·첫 문장·본문) 검사 ──
    for pat, why in [
        (r'#v-special \.tp \.spov\{[^}]*margin:12px 0 0', '개요 상자(.spov: 머리띠 아래 흰 바탕 첫머리)'),
        (r'#v-special \.tp \.spov \.spov-k\{[^}]*font-size:12px;[^}]*font-weight:700;[^}]*color:var\(--accent-sm\)', '개요 이름표(.spov-k: 12px·굵게 700·var(--accent-sm))'),
        (r'#v-special \.tp \.spov \.spov-h\{[^}]*font-family:"Noto Serif KR"[^}]*font-size:var\(--fs-card\)[^}]*font-weight:700', '개요 제목(.spov-h: 명조 Noto Serif KR·700·var(--fs-card))'),
        (r'#v-special \.tp \.spov \.spov-l\{[^}]*font-size:var\(--fs-body\)[^}]*font-weight:400[^}]*line-height:1\.65;[^}]*color:#161a22', '개요 첫 문장(.spov-l: 400·var(--fs-body)·줄 간격 1.65·#161a22)'),
        (r'#v-special \.tp \.spov \.spov-p\{[^}]*font-size:var\(--fs-body\)[^}]*font-weight:400[^}]*line-height:1\.7;[^}]*color:#6b7280', '개요 본문(.spov-p: 400·var(--fs-body)·줄 간격 1.7·#6b7280)'),
        (r'#v-special \.tp \.spx-tl \.spovd\{[^}]*border-top:1px dashed', '이전 개요 접힌 칸(.spx-tl .spovd: details)'),
    ]:
        if not re.search(pat, css):
            errs.append(f'styles.css: 개요 신문 기사형(#14857) 스타일 없음 — {why}')
    for need, why in [
        ('const sprOvParts=t=>', '신문 기사형 개요 읽기(sprOvParts: head·lead·body / 옛 문자열은 body로)'),
        ('const sprOv=t=>', '개요 글 전체 읽기 도우미(sprOv)'),
        ('const sprPrevOv=t=>', '이전 개요 읽기 도우미(sprPrevOv: 문자열 또는 {text, updated_at})'),
        ('const sprOvSents=s=>', '개요 문장 나누기(sprOvSents: 날짜 12.10.를 문장 경계로 보지 않음)'),
        ('${ovp.head?`<p class="spov-h">${E(ovp.head)}</p>`:\'\'}', '개요 제목(.spov-h) 렌더링'),
        ('${ovp.lead?`<p class="spov-l">${E(ovp.lead)}</p>`:\'\'}', '개요 첫 문장(.spov-l) 렌더링'),
        ('${ovp.body?`<p class="spov-p">${E(ovp.body)}</p>`:\'\'}', '개요 본문(.spov-p) 렌더링'),
        ('${(!ovp&&R.background)?`<p class="spbg">배경: ${E(R.background)}</p>`:\'\'}', '개요가 있으면 머리띠 배경 줄(.spbg) 숨김'),
        ('${band}<div class="tpbody">${badges}${ovb}', '딱지 줄(.sphd) → 개요(.spov) → 판단·근거 표 순서'),
        ('details class="dp spovd"', "① 경과 펼침 안 '이전 개요' 접힌 칸(details.spovd)"),
        ('`이전 개요${pv.when?`(${pv.when})`:\'\'}`', "이전 개요 제목('이전 개요(갱신 시각)')"),
        ("if(ovp&&ovp.head&&ovp.lead)out.push('개요: '+ovp.head+' — '+ovp.lead);", '카카오톡 보고 개요 줄(제목 — 첫 문장)'),
        ("else if(ovss.length)out.push('개요: '+(ovss.length===1?ovss[0]:ovss[0]+' '+ovss[ovss.length-1]));", '예전 문자열 개요 카카오톡 줄(첫 문장 + 마지막 문장 호환)'),
    ]:
        if need not in app:
            errs.append(f'app.js: 개요 신문 기사형(#14857) 요소 없음 — {why} ({need})')
    _ovg = _guide_text()
    for _gs in OVERVIEW_GUIDE_RULES:
        if _gs not in _ovg:
            errs.append(f'WRITING-GUIDE.md: 개요 규칙 문장 없음 — "{_gs}"')
    for _gs in C4_GUIDE_RULES:
        if _gs not in _ovg:
            errs.append(f'WRITING-GUIDE.md: C-4 판단/근거 표 규칙 문장 없음 — "{_gs}"')
    return errs

# @@SEG 2


def check_staff_lock_ui():
    errs = []
    idx = open(os.path.join(HERE, 'index.html'), encoding='utf8').read() if os.path.exists(os.path.join(HERE, 'index.html')) else ''
    app = open(os.path.join(HERE, 'app.js'), encoding='utf8').read() if os.path.exists(os.path.join(HERE, 'app.js')) else ''
    css = open(os.path.join(HERE, 'styles.css'), encoding='utf8').read() if os.path.exists(os.path.join(HERE, 'styles.css')) else ''
    for need, why in [
        ('id="lock"', '머리말 업무용 잠금 버튼'),
        ('id="sh"', '머리말 공유 동그라미 버튼(#sh 복원)'),
    ]:
        if why and need not in idx:
            errs.append(f'index.html: {why} 없음 — {need}')
    for need, why in [
        ('aria-label="업무용 잠금 해제"', '업무용 잠금 버튼 초기 접근성 이름'),
        ('title="업무용"', '업무용 잠금 버튼 초기 툴팁(title="업무용")'),
        ('aria-label="공유"', '공유 버튼 접근성 이름'),
        ('title="공유"', '공유 버튼 툴팁'),
        ('data-tab="special" hidden', '특별 보고 탭 잠금 상태 기본 숨김'),
        ('data-tab="everytime" hidden', '업무 참고 탭 잠금 상태 기본 숨김'),
        ('id="lockdlg"', '업무용 비밀번호 대화상자'),
    ]:
        if need not in idx:
            errs.append(f'index.html: {why} 없음 — {need}')
    if 'id="sh" hidden' in idx or 'id="sh" aria-label="공유" hidden' in idx:
        errs.append('index.html: 공유 버튼 #sh가 hidden으로 숨겨져 있음 — hidden을 빼고 머리말에 표시할 것')
    for need, why in [
        ("b.setAttribute('aria-label',LOCKED?'업무용 잠금 해제':'잠그기')", '잠금 버튼 접근성 이름 전환(잠긴 자물쇠↔열린 자물쇠)'),
        ("b.setAttribute('title',LOCKED?'업무용':'잠그기')", '잠금 버튼 툴팁 전환(업무용↔잠그기)'),
        ("b.classList.toggle('on',!LOCKED)", '잠금 해제 상태 클래스(on) 전환'),
        ('M8 11V8a4 4 0 0 1 7.6-1.8', '잠금 해제 상태 열린 자물쇠 SVG 아이콘'),
        ('function lockDialog(', '비밀번호 입력 창 열기(lockDialog)'),
        ('function lockNow(', '즉시 잠그기(lockNow)'),
        ('const sprLines=', '보고자료 핵심 3줄(상황·여론·규정) 렌더러(sprLines)'),
        ('const spDetail=', '보고자료 상세 4개 독립 펼침 렌더러(spDetail)'),
        ('const spRuleBoxes=t=>', '규정 상세(근거·소관·검토 의견) 렌더러(spRuleBoxes)'),
        ('const dpInnerRaw=t=>', '참고 자료(원문·출처) 렌더러(dpInnerRaw)'),
        ('참고 자료(원문·출처)', '2단계 접힘 상세 참고 자료(원문·출처)'),
        ('function etRestoreSession(', '새로고침 잠금 해제 유지(etRestoreSession: sessionStorage 복원)'),
        ('const d=etSaved();if(!d)return false;', 'sessionStorage에 저장한 잠금 해제 페이로드 복원(etSaved)'),
        ('etRestoreSession(false);', '초기 로드 때 세션 복원 호출(etRestoreSession)'),
        ('etRestoreSession(true)', '잠긴 주소(#special·#everytime)로 들어올 때 세션 복원 시도'),
        ("etClear();etPwSet('');etAutoDone=true;clearStaff();", '잠그기에서 세션 저장·기억한 비밀번호·복호화 자료를 함께 지움'),
        ("ET_CAN_KEEP=location.host.endsWith('github.io')", '이 기기에서 기억하기는 github.io에서만(ET_CAN_KEEP)'),
        ('function etAuto(){', '이 기기에서 기억하기 자동 복호화(etAuto)'),
        ('if(ENC&&etPwGet()&&etCan()&&!etAutoDone)etAuto();', '초기 로드 때 기억한 비밀번호로 자동 잠금 해제(etAuto)'),
        ('출처는 문장 끝 회색 글자', '출처 안내 한 줄(.spleg) 문구'),
        ('(R.todos||[])', '보고자료 학교가 할 일(todos) 렌더링'),
        ('report.deadlines', '보고자료 다음 고비(deadlines) 렌더링'),
        ('업무 참고', '여론 줄 업무 참고 출처 딱지(잠금 해제 뒤 report.opinion.src로만 표시)'),
        ("unlock:'관계자 잠금 해제'", 'GoatCounter 관계자 잠금 해제 이벤트'),
        ('B.staff_enc', 'data.js staff_enc 통합 암호문 사용'),
        ('staff_enc_url', 'data.js의 staff_enc_url 포인터 사용(암호문 분리)'),
        ('function encLoad(c){', '잠금 해제 때 캠퍼스별 staff-{campus}.enc.json 지연 로드(encLoad)'),
        ('const r=await fetch(url);', '잠금 해제 시에만 staff-{campus}.enc.json fetch'),
        ('LOCKED=true', '잠금 상태 초기값'),
    ]:
        if need not in app:
            errs.append(f'app.js: {why} 없음 — {need}')
    if "'업무 참고 잠금 해제'" in app:
        errs.append("app.js: GoatCounter 옛 이벤트 이름 '업무 참고 잠금 해제'가 남아 있음 — '관계자 잠금 해제'로 바꿀 것")
    # 2026-12-20 #11800: 특별 보고 제목 오른쪽 카카오톡 보고 복사 — 34px 말풍선 동그라미·알림 2초·접근성
    for need, why in [
        ('id="sp-kk"', '특별 보고 카카오톡 보고 말풍선 버튼(#sp-kk)'),
        ('aria-label="카카오톡 보고 복사"', '말풍선 버튼 접근성 이름'),
        ('title="카카오톡 보고 복사"', '말풍선 버튼 툴팁'),
        ('M21 11.5a8.5 8.5 0 0 1-8.5 8.5H7l-4 3v-4.2', '일반 말풍선 선 아이콘'),
        ("copy(spKakao(),'카카오톡 보고를 복사했습니다 — 카톡 대화창에 붙여 넣으세요',2000)", '카카오톡 복사 알림 문구·2초 표시'),
        ("copy=async(t,m,ms)=>", '알림 표시 시간 인자(copy(…, ms))'),
    ]:
        if need not in app:
            errs.append(f'app.js: {why} 없음 — {need}')
    for need, why in [
        ('.sp-kk{', '말풍선 버튼 스타일(.sp-kk)'),
        ('width:34px;height:34px', '말풍선 버튼 34px 지름'),
        ('border:1px solid #c9ced8', '말풍선 버튼 테두리 1px #c9ced8'),
        ('background:#ffffff;color:var(--panel-ink)', '말풍선 버튼 흰 바탕·남색 아이콘 var(--panel-ink)'),
        ('.sp-kk::after{content:"";position:absolute;inset:-5px', '말풍선 버튼 44px 터치 영역(::after -5px)'),
        ('.sp-kk svg{display:block;width:18px;height:18px', '말풍선 아이콘 18px'),
        ('.sp-kk:focus-visible{outline:2px solid var(--blue)', '말풍선 버튼 키보드 포커스 테두리'),
    ]:
        if need not in css:
            errs.append(f'styles.css: {why} 없음 — {need}')
    if re.search(r'#fee500|#ffcd00|#ffe500|kakaotalk|카카오[^ ]*\s*로고', css + '\n' + app, re.I):
        errs.append('styles.css·app.js: 카카오톡 공식 로고·노란색(#FEE500 등)을 쓰면 안 됨 — 일반 말풍선 선 아이콘·남색 #14284f')
    for need, why in [
        ('.ha #lock,.ha #sh{', '머리말 동그라미 아이콘 버튼 2개(자물쇠·공유) 공통 스타일'),
        ('width:34px;height:34px', '머리말 동그라미 버튼 시각 지름 34px'),
        ('#cfd4dc', '머리말 동그라미 버튼 연회색 테두리(#cfd4dc)'),
        ('.ha #lock::after,.ha #sh::after{', '동그라미 버튼 44px 터치 영역(::after 히트 영역)'),
        ('.ha #lock.on{', '잠금 해제 상태 남색(--panel) 바탕 스타일'),
        ('#lockdlg{', '업무용 비밀번호 대화상자 스타일'),
        ('#v-special .tp .spc4{', "'판단 / 근거' 한 표 스타일(.spc4)"),
        ('#v-special .tp .spsrc{', '출처 딱지 스타일(.spsrc)'),
        ('#v-special .tp .spdl{', '날짜 딱지 스타일(.spdl)'),
        ('#v-special .tp .sptl{', '학교가 할 일 번호 목록 스타일(.sptl)'),
    ]:
        if need not in css:
            errs.append(f'styles.css: {why} 없음 — {need}')
    return errs

def check_staff_theme():
    """2026-12-20 업무용 모드 색(남색 머리말)·탭 순서·자치 소식 흰 틈 제거 검사(#10889)."""
    errs = []
    idx = open(os.path.join(HERE, 'index.html'), encoding='utf8').read()
    app = open(os.path.join(HERE, 'app.js'), encoding='utf8').read()
    css = open(os.path.join(HERE, 'styles.css'), encoding='utf8').read()
    m = re.search(r'<nav[^>]*>(.*?)</nav>', idx, re.S)
    order = re.findall(r'data-tab="(\w+)"', m.group(1)) if m else []
    if order != ['feed', 'schedule', 'press', 'special', 'everytime']:
        errs.append('index.html: 메뉴 탭 순서가 자치 소식·일정·언론 보도·특별 보고·업무 참고가 아님 — ' + ', '.join(order or ['없음']))
    if "const V=['feed','schedule','press','special','everytime'];" not in app:
        errs.append('app.js: 탭 순서 V가 자치 소식·일정·언론 보도·특별 보고·업무 참고가 아님')
    if "document.body.classList.toggle('unlocked',!LOCKED)" not in app:
        errs.append("app.js: 잠금 해제 상태 body.unlocked 클래스 전환 없음 — paintLockBtn에서 document.body.classList.toggle('unlocked',!LOCKED)")
    for need, why in [
        ('body.unlocked header{background:var(--panel);border-bottom-color:rgba(255,255,255,.14)}', '업무용 모드 머리말 남색(var(--panel))·옅은 흰 선(rgba(255,255,255,.14))'),
        ('body.unlocked header h1 .en,body.unlocked header h1 .ko,body.unlocked header h1 .bsep{color:#fff}', '업무용 모드 D:briefing·한글 제목·구분선 흰색'),
        ('body.unlocked header #upd{color:var(--on-2)}', '업무용 모드 기준 시각 줄 연한 남회색(var(--on-2))'),
        ('body.unlocked header .ha .abh{color:var(--on-2)}', '업무용 모드 이용 안내 연한 남회색(var(--on-2))'),
        ('body.unlocked header nav button{color:var(--on-3)}', '업무용 모드 메뉴 글자 연한 남회색(var(--on-3))'),
        ('body.unlocked header nav button[aria-current]{color:#fff;font-weight:700}', '업무용 모드 선택 메뉴 흰색 굵게'),
        ('body.unlocked .ha #lock.on{background:#fff;border-color:#fff;color:var(--panel-ink)}', '업무용 모드 자물쇠 동그라미 흰 바탕·남색 열린 자물쇠'),
        ('body.unlocked .ha #sh{background:transparent;border-color:var(--on-border);color:#fff}', '업무용 모드 공유 동그라미 투명 바탕·흰 아이콘·var(--on-border) 테두리'),
        ('body.unlocked header nav button[aria-current]::after{display:none}', '업무용 모드 데스크톱 버튼 밑줄 숨김(.ntx::after로 일원화)'),
        ('body.unlocked header nav button[aria-current] .ntx::after{content:"";position:absolute;left:0;right:0;bottom:6px;height:1.5px;background:#fff;border-radius:2px}', '업무용 모드 선택 밑줄 흰색 1.5px·2px 둥글게·메뉴 줄 맨 아래 6px 위'),
        ('body.unlocked #v-feed aside{margin-top:-14px;padding-top:26px}', '업무용 모드 자치 소식 남색 상자 위 흰 틈 제거(안쪽 여백 26px)'),
        ('#v-feed aside{padding-top:12px}body.unlocked #v-feed aside{margin-top:-14px;padding-top:26px}', '자치 소식 상자 안쪽 위 여백(잠긴 상태 12px·업무용 26px)'),
        ('body.unlocked header nav button .ntx{position:relative;display:inline-flex;align-items:center;align-self:stretch;min-height:44px}', '업무용 모드 .ntx 기준 위치(모바일·데스크톱 공통)'),
        ('header nav button[aria-current] .ntx::after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:2px;background:var(--panel)}', '잠긴 상태 모바일 선택 밑줄(남색 2px·그대로)'),
        ('nav button[aria-current]::after{content:"";position:absolute;inset:auto 14px -1px;height:2px;background:var(--panel)}', '잠긴 상태 데스크톱 선택 밑줄(남색 2px·그대로)'),
        ('header{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line)}', '잠긴 상태 흰 머리말 기본 스타일(그대로)'),
    ]:
        if need not in css:
            errs.append(f'styles.css: {why} 없음 — {need[:70]}')
    return errs

# @@SEG 3


def check_about_split():
    """2026-12-20 이용 안내(#about) 공개판·업무용 안내 분리 검사."""
    errs = []
    A = STAFF_PAYLOAD.get('about') if isinstance(STAFF_PAYLOAD, dict) else None
    if not isinstance(A, dict):
        errs.append('staff_enc: 업무용 안내 데이터(about) 없음 — 제목·본문·표·시각을 페이로드 안 STAFF_PAYLOAD[about]에 둘 것')
        return errs
    if A.get('title') != '업무용 안내':
        errs.append('staff_enc about.title이 "업무용 안내"가 아님')
    its = A.get('items') if isinstance(A.get('items'), list) else []
    items = [x for x in its if isinstance(x, dict)]
    titles = [str(x.get('title') or '') for x in items]
    for _t in ('특별 보고', '업무 참고', '단계 기준', '판정 딱지', '업무용 사용법', '자료별 최종 확인 시각'):
        if not any(_t in x for x in titles):
            errs.append(f'staff_enc about: "{_t}" 항목 없음')
    blocks = [b for x in items for b in (x.get('blocks') or []) if isinstance(b, dict)]
    txt = json.dumps(A, ensure_ascii=False)
    for _kw, _why in (
        ('한 줄 결론', '보고자료 한 줄 결론 읽는 법'), ('상황', '보고자료 상황'), ('여론', '보고자료 여론'), ('규정', '보고자료 규정'),
        ('다음 고비', '보고자료 다음 고비'), ('학교가 할 일', '보고자료 학교가 할 일'),
        ('게시 기간', '특별 보고 게시 기간'), ('에브리타임', '업무 참고 에브리타임 정리 방식'), ('점검', '업무 참고 점검 간격'),
        ('평시', '단계 기준 평시'), ('관심', '단계 기준 관심'), ('주의', '단계 기준 주의'), ('긴급', '단계 기준 긴급'),
        ('이상 없음', '판정 딱지 이상 없음'), ('확인 필요', '판정 딱지 확인 필요'), ('기한 초과 의심', '판정 딱지 기한 초과 의심'),
        ('검토 의견', '검토 의견 의미'), ('rule.dankook.ac.kr', '규정 자료 출처'),
        ('잠그기', '업무용 사용법 잠그기'), ('이 기기에서 기억하기', '이 기기에서 기억하기'),
        ('카카오톡 보고 복사', '카카오톡 보고 복사'), ('외부', '외부 공유 주의'),
    ):
        if _kw not in txt:
            errs.append(f'staff_enc about: {_why} 없음 — {_kw}')
    _spitem = next((x for x in items if '특별 보고' in str(x.get('title') or '')), None)
    _sptxt = json.dumps(_spitem, ensure_ascii=False) if isinstance(_spitem, dict) else ''
    for _stkw in ('스토리는 게시 후 24시간 동안만 자치 소식에 보이고, 이후에는 사라집니다.', '중요한 내용은 특별 보고 경과에 요약으로 남습니다', '내용이 바뀌면 함께 고칩니다'):
        if _stkw not in _sptxt:
            errs.append(f'staff_enc about(특별 보고): 스토리 숨김·요약 유지 안내 없음 — {_stkw}')
    if not [b for b in blocks if b.get('type') == 'table' and '평시' in json.dumps(b, ensure_ascii=False)]:
        errs.append('staff_enc about: 단계 기준표(table: 평시·관심·주의·긴급) 없음')
    tb = [b for b in blocks if b.get('type') == 'times']
    if not tb:
        errs.append('staff_enc about: 자료별 최종 확인 시각(times) 블록 없음')
    else:
        keys = [it[1] for it in (tb[0].get('items') or []) if isinstance(it, list) and len(it) == 2]
        if keys != ['ig', 'press', 'special', 'et']:
            errs.append('staff_enc about.times: 인스타그램·언론·특별 보고·업무 참고 4개 시각이 아님 — ' + ', '.join(keys or ['없음']))
        labels = ' '.join(str(it[0]) for it in (tb[0].get('items') or []) if isinstance(it, list) and len(it) == 2)
        for _lb in ('특별 보고', '업무 참고'):
            if _lb not in labels:
                errs.append(f'staff_enc about.times: "{_lb}" 시각 라벨 없음')
    app = globals().get('_app', '') or open(os.path.join(HERE, 'app.js'), encoding='utf8').read()
    css = globals().get('_css', '') or open(os.path.join(HERE, 'styles.css'), encoding='utf8').read()
    for _need, _why in (
        ('STAFF.about', '업무용 안내를 STAFF.about에서 읽기'),
        ('function renderAboutStaff(', '업무용 안내 렌더러(renderAboutStaff)'),
        ("id='ab-staff'", '업무용 안내 삽입 영역(#ab-staff)'),
        ('abTimeOf', '자료별 최종 확인 시각(특별 보고·업무 참고 포함) 렌더 계산'),
    ):
        if _need not in app:
            errs.append(f'app.js: {_why} 없음 — {_need}')
    for _fn in ('function staffAfterUnlock(){', 'function lockNow(){'):
        _i = app.find(_fn)
        if _i < 0:
            errs.append(f'app.js: {_fn} 없음')
        elif 'renderAboutStaff()' not in app[_i:_i + 900]:
            errs.append(f'app.js: {_fn[9:].split(chr(40))[0]} 안에 renderAboutStaff() 호출 없음 — 잠금 해제·잠그기 즉시 이용 안내를 바꿔야 함')
    _ai = app.find('function accounts(){')
    _ae = app.find('/* about-public:end */', _ai) if _ai >= 0 else -1
    if _ai < 0 or _ae < 0 or 'renderAboutStaff()' not in app[_ai:_ae]:
        errs.append('app.js: accounts() 안에 renderAboutStaff() 호출 없음 — 초기 로드·세션 복원 때도 업무용 안내를 그려야 함')
    for _need in ('.ab-staff{', '#about .ab-staff', '.ab-dl{'):
        if _need not in css:
            errs.append(f'styles.css: 업무용 안내 스타일 없음 — {_need}')
    _sc = css.find('#about .ab-staff{')
    _se = css.find('@media(max-width:480px){.ab-dl>div', _sc) if _sc >= 0 else -1
    if _sc >= 0 and _se > _sc:
        _stc = css[_sc:_se]
        for _fs in re.findall(r'font-size:\s*([^;}]*)', _stc):
            if _fs.strip() and not _fs.strip().startswith('var(--fs-') and _fs.strip() != 'inherit':
                errs.append(f'styles.css: 업무용 안내 영역에 7단계 변수 밖의 font-size({_fs.strip()})')
    _gd = _guide_text()
    for _gs in ('이용 안내 공개판', 'STAFF.about', 'renderAboutStaff'):
        if _gs not in _gd:
            errs.append(f'WRITING-GUIDE.md: 이용 안내 공개판·업무용 안내 분리 규칙 없음 — {_gs}')
    return errs

# @@SEG 4


FP_GUIDE_RULES = (
    '비밀번호 자동 입력 양식(2026-12-21 추가)',
    '지문으로 열기(WebAuthn 패스키 + PRF, 2026-12-21 추가)',
    '이 휴대폰에서 다음부터 지문으로 열까요?',
    '새 비밀번호로 다시 열어 주세요',
    '지문으로 열기 끄기',
    'autocomplete="current-password"',
    'dku.et.prf.v1',
    '비밀번호 자체는 저장하지 않는다',
    '휴대폰·태블릿에서만',
    "pointer: coarse",
    'PC 기존 저장 기록 정리',
    'PC·노트북(터치 노트북 포함',
)


def check_webauthn_prf():
    """2026-12-21 비밀번호 자동 입력 양식·지문으로 열기(WebAuthn 패스키 + PRF) 검사."""
    errs = []
    app = globals().get('_app', '') or open(os.path.join(HERE, 'app.js'), encoding='utf8').read()
    css = globals().get('_css', '') or open(os.path.join(HERE, 'styles.css'), encoding='utf8').read()
    gd = _guide_text()
    # 1) 비밀번호 자동 입력 로그인 양식
    for need, why in (
        ('id="lock-f" autocomplete="on"', '잠금 해제 창 로그인 양식(#lock-f autocomplete="on")'),
        ('id="lock-user" name="username" autocomplete="username" value="dku-briefing" readonly tabindex="-1" aria-hidden="true"', '숨은 아이디 칸(lock-user·dku-briefing·readonly)'),
        ('id="lock-pw" name="password"', '비밀번호 칸 이름(name="password")'),
        ('autocomplete="current-password"', '비밀번호 칸 자동 완성(current-password)'),
        ('<button type="submit" class="b go">확인</button>', '제출 버튼(type="submit")'),
        ('id="et-user" name="username" autocomplete="username" value="dku-briefing" readonly tabindex="-1" aria-hidden="true"', '업무 참고 잠금 화면 숨은 아이디 칸(et-user)'),
        ('id="et-pw" name="password"', '업무 참고 비밀번호 칸 이름(name="password")'),
    ):
        if need not in app:
            errs.append(f'app.js: {why} 없음 — {need[:72]}')
    if re.search(r'<form[^>]*id="(?:lock-f|et-lock)"[^>]*autocomplete="off"', app) or re.search(r'id="(?:lock-pw|et-pw)"[^>]*autocomplete="off"', app):
        errs.append('app.js: 잠금 해제 양식에 autocomplete="off"가 남아 있음 — 비밀번호 관리자 자동 입력을 막지 말 것')
    if '.lu{position:absolute!important;left:-9999px' not in css:
        errs.append('styles.css: 숨은 아이디 칸 스타일(.lu) 없음')
    # 2) PRF 지원 판별 — 미지원 환경에서는 안내를 아예 만들지 않는다
    for need, why in (
        ('window.PublicKeyCredential&&navigator.credentials&&navigator.credentials.create&&navigator.credentials.get&&window.isSecureContext&&window.top===window.self', 'WebAuthn·보안 컨텍스트·최상위 창 지원 판별'),
        ('PublicKeyCredential.getClientCapabilities', 'getClientCapabilities 지원 판별'),
        ("'extension:prf'", 'getClientCapabilities의 extension:prf 판별'),
        ('isUserVerifyingPlatformAuthenticatorAvailable', '플랫폼 인증기(지문) 확인'),
        ('const fpIsMobile=()=>{let m=false,c=false;try{m=navigator.userAgentData?navigator.userAgentData.mobile===true:/Android|iPhone|iPad/i.test(navigator.userAgent||\'\')}catch{}try{c=!!(window.matchMedia&&window.matchMedia(\'(pointer: coarse)\').matches)}catch{}return m&&c};', '휴대폰·태블릿 전용 판별(fpIsMobile: userAgentData.mobile·모바일 UA·pointer: coarse)'),
        ('if(fpIsMobile()&&window.PublicKeyCredential&&navigator.credentials', 'fpSupport의 휴대폰·태블릿 조건(fpIsMobile) — PC·터치 노트북은 미지원'),
        ('if(fpIsMobile()&&fpRec())fpTryUnlock(\'\');else{if(!fpIsMobile())fpClear();lockDialog(\'\')}', '자물쇠 클릭: 모바일만 지문 시도, PC는 기록 즉시 삭제 + 비밀번호 창'),
        ('if(ENC&&fpRec()&&!fpIsMobile())fpClear();', '주소 직접 진입·복원 시 PC 기존 지문 기록 즉시 삭제'),
        ('async function fpSupport(){', '지문 지원 판별 함수(fpSupport)'),
        ('async function fpOffer(){', '비밀번호로 연 직후 1회 안내(fpOffer)'),
        ('if(!fpIsMobile())return;', 'fpOffer: 휴대폰·태블릿이 아니면 배너를 만들지 않음'),
        ('if(!fpIsMobile()||!(await fpSupport())){fpHideOffer();return}', 'fpEnable: 휴대폰·태블릿이 아니면 지문 켜기 실행 안 함'),
        ('if(!(await fpSupport())){if(!fpIsMobile())fpClear();lockDialog(target||\'\');return}', 'fpTryUnlock: 미지원 기기는 지문 시도 없이 PC 기록 삭제 후 비밀번호 창'),
        ('if(LOCKED||!ENC||!ET_RAWKEY||fpRec()||fpDeclined()||fpNoSup())return;', '안내 조건: 잠금 해제·키 있음·미설정·미거절·미지원 아님'),
    ):
        if need not in app:
            errs.append(f'app.js: {why} 없음 — {need[:72]}')
    if app.count('if(!fpIsMobile())fpClear();') < 2:
        errs.append('app.js: 미지원(PC) 기기의 기존 지문 기록(dku.et.prf.v1) 정리(fpClear) 호출이 부족함 — fpSupport와 주소 진입 경로에 필요')
    # 3) 안내 배너 문구·[켜기]/[나중에]
    for need, why in (
        ('이 휴대폰에서 다음부터 지문으로 열까요?', '지문 안내 배너 문구'),
        ('<button type="button" class="b go" id="fpb-on">켜기</button><button type="button" class="b" id="fpb-no">나중에</button>', '배너 [켜기]·[나중에] 버튼'),
        ("const FP_STORE='dku.et.prf.v1',FP_DECLINE='dku.et.prf.decline.v1',FP_NOSUP='dku.et.prf.nosup.v1'", '지문 설정·거절·미지원 저장 키 이름'),
        ("localStorage.getItem(FP_DECLINE)==='1'", '거절(나중에) 기기에 저장·재질문 방지'),
        ("if(b.id=='fpb-on'){fpEnable();return}", '배너 [켜기] 클릭 연결'),
        ("if(b.id=='fpb-no'){fpDecline();fpHideOffer();return}", '배너 [나중에] 클릭 연결'),
        ('fpHideOffer();', '배너 숨김'),
    ):
        if need not in app:
            errs.append(f'app.js: {why} 없음 — {need[:72]}')
    # 4) 패스키 생성·PRF get 옵션·HKDF 래핑·localStorage 저장
    for need, why in (
        ("extensions:{prf:{}}", '패스키 생성 PRF 확장(extensions:{prf:{}})'),
        ("rp:{name:'단국 학생자치 브리핑',id:location.hostname}", '패스키 웹 앱 이름(rp.name=단국 학생자치 브리핑)·rp.id=location.hostname 유지'),
        ("authenticatorSelection:{authenticatorAttachment:'platform',userVerification:'required',residentKey:'preferred'}", '패스키 생성 옵션(platform·required·preferred)'),
        ("extensions:{prf:{eval:{first:salt}}}", '지문 확인 get의 PRF 평가 옵션(eval.first)'),
        ("allowCredentials:[{type:'public-key',id}],userVerification:'required'", '지문 확인 get의 credential id·userVerification required'),
        ("crypto.subtle.importKey('raw',prfOut,'HKDF'", 'PRF 출력 HKDF 키 파생'),
        ("hash:'SHA-256',salt,info:new TextEncoder().encode('dku-briefing-webauthn-prf-wrap-v1')", 'HKDF-SHA-256 파라미터'),
        ("{name:'AES-GCM',length:256}", 'AES-GCM 256비트 래핑 키'),
        ('ET_RAWKEY=key;', 'Argon2id raw 키 보관(ET_RAWKEY)'),
        ('const rec={v:1,id:fpB64u(cred.rawId),salt:fpB64u(salt),iv:fpB64u(iv),w:fpB64u(ct),fp:etFp(ENC.ct),at:new Date().toISOString()};', 'localStorage 저장 레코드(credential id·salt·iv·wrappedKey)'),
        ("if(!fpSave(rec))throw fpNamed('QuotaExceededError');", '감싼 키 localStorage 저장'),
        ("const ext=(cred.getClientExtensionResults&&cred.getClientExtensionResults().prf)||{};", '생성 응답의 prf 지원 확인'),
        ("if(ext.enabled===false)throw fpNamed('NotSupportedError');", 'prf.enabled=false면 미지원 처리'),
        ("const prfOut=ext.results&&ext.results.first?(ext.results.first instanceof Uint8Array?ext.results.first:new Uint8Array(ext.results.first)):await fpPrfGet(cred.rawId,salt);", '생성에 PRF 값이 없으면 get 1회로 획득'),
    ):
        if need not in app:
            errs.append(f'app.js: {why} 없음 — {need[:72]}')
    # 5) 비밀번호 비저장·잠그기 뒤 지문 설정 유지·키 불일치 자동 삭제·끄기
    _fe0 = app.find('async function fpEnable(){')
    _fe1 = app.find('function fpDisable(){')
    _fe = app[_fe0:_fe1] if 0 <= _fe0 < _fe1 else ''
    if not _fe:
        errs.append('app.js: 지문 켜기 함수(fpEnable) 구간을 찾지 못함')
    else:
        if "etPwSet('');" not in _fe:
            errs.append('app.js: fpEnable이 기억해 둔 비밀번호(localStorage dku.et.pw.v1)를 지우지 않음 — 비밀번호 자체를 저장하지 말 것')
        if re.search(r'\bpw\s*:', _fe):
            errs.append('app.js: fpEnable 저장 레코드에 비밀번호(pw) 필드가 있음 — 비밀번호는 저장하지 말 것')
    for need, why in (
        ("if(stage==='open'){fpClear();lockDialog(target||'','새 비밀번호로 다시 열어 주세요')}", '키 불일치 시 감싼 키 자동 삭제 + 새 비밀번호 재요구'),
        ("else if(n==='NotSupportedError'){fpSetNoSup();lockDialog(target||'')}", '미지원 감지 시 비밀번호 창으로 복귀'),
        ('function fpDisable(){fpClear();fpDecline();fpHideOffer();renderAboutStaff();toast(\'지문으로 열기를 껐습니다.\')}', '지문으로 열기 끄기(fpDisable: 저장값 삭제·거절 저장)'),
        ('<div class="ab-fp" id="ab-fp"><h4 class="abt-t">${FP_LABEL}</h4><p class="ab-fp-st">이 휴대폰: <strong>${fpOn?\'켜짐\':\'꺼짐\'}</strong></p>', '이용 안내 지문 상태 줄(${#ab-fp})'),
        ('<button type="button" class="b" id="fp-off">지문으로 열기 끄기</button>', '이용 안내 지문으로 열기 끄기 버튼(#fp-off)'),
        ("if(b.id=='fp-off'){fpDisable();return}", '끄기 버튼 클릭 연결'),
        ('const fpOn=!!fpRec(),fpShow=fpIsMobile()&&(fpOn||(FP_SUP===true&&!fpNoSup()));', '미지원(PC) 환경에서는 이용 안내 지문 상태 줄(#ab-fp)을 만들지 않음'),
        ('if(ENC&&fpRec()&&etCan()&&!etAutoDone&&!FP_BUSY)fpTryUnlock(STAFF_PENDING);', '#special·#everytime 직접 진입 시 지문 우선(모바일)'),
        ('toast(\'지문으로 열었습니다.\');gcEvent(GC_EVENTS.unlock);', '지문 해제 성공 처리·잠금 해제 이벤트'),
    ):
        if need not in app:
            errs.append(f'app.js: {why} 없음 — {need[:72]}')
    _lk0 = app.find('function lockNow(){')
    _lk1 = app.find('function lockDialog(', _lk0) if _lk0 >= 0 else -1
    _lk = app[_lk0:_lk1] if 0 <= _lk0 < _lk1 else ''
    if not _lk:
        errs.append('app.js: lockNow 함수를 찾지 못함')
    else:
        if 'fpClear()' in _lk:
            errs.append('app.js: lockNow가 지문 설정(localStorage dku.et.prf.v1)을 지움 — 잠그기는 세션만 닫고 지문 설정은 유지할 것')
        if 'ET_RAWKEY=null' not in _lk or 'fpHideOffer()' not in _lk:
            errs.append('app.js: lockNow가 메모리 키(ET_RAWKEY)·배너를 정리하지 않음')
    # GoatCounter·URL로 감싼 키/credential id를 보내지 않는다
    _fp0 = app.find("const FP_STORE='dku.et.prf.v1'")
    _fp1 = app.find('function etLockView(){', _fp0) if _fp0 >= 0 else -1
    _fps = app[_fp0:_fp1] if 0 <= _fp0 < _fp1 else ''
    if not _fps:
        errs.append('app.js: 지문으로 열기 모듈 구간을 찾지 못함')
    else:
        for bad, why in (('gcRaw(', 'GoatCounter 전송'), ('gcEvent(', 'GoatCounter 이벤트(성공 뒤 lock 해제 이벤트만 예외)'), ('fetch(', '네트워크 전송'),
                          ('location.hash', '주소창'), ('history.replaceState', '주소창'), ('XMLHttpRequest', '네트워크 전송'), ('sendBeacon', '네트워크 전송')):
            _seg = _fps.replace("toast('지문으로 열었습니다.');gcEvent(GC_EVENTS.unlock);", '')
            if bad in _seg:
                errs.append(f'app.js: 지문 모듈에 {bad}가 있음 — 감싼 키·credential id를 {why}로 보내지 말 것')
    for need, why in (
        ('#fpb{', '지문 안내 배너 스타일'),
        ('#fpb .b.go{', '배너 [켜기] 버튼 스타일'),
        ('#about .ab-fp{', '이용 안내 지문 상태 스타일'),
    ):
        if need not in css:
            errs.append(f'styles.css: {why} 없음 — {need}')
    for _gs in FP_GUIDE_RULES:
        if _gs not in gd:
            errs.append(f'WRITING-GUIDE.md: 비밀번호 자동 입력·지문으로 열기 규칙 없음 — "{_gs}"')
    if 'check_webauthn_prf()' not in gd:
        errs.append('WRITING-GUIDE.md: check_webauthn_prf 자동 검사 안내 없음')
    return errs

# @@SEG 5


# ── 2026-12-21 빠른 점검(에브리타임·인스타그램 동시 확인) — 머리말 '다음' 시각·지연 판정·이용 안내 주기 표 검사 ──
IGQ_ABOUT_CELL = '정기 갱신 + 2시간 간격 빠른 확인'
IGQ_JS_BODY = r"""
const setNow=iso=>{NOW=new Date(iso+'+09:00').getTime();};
const setIg=(ig,chk,last)=>{M.updated_ig=ig;M.collection_status.checked_at=chk;M.source_status.instagram.last_check=last;};
const st=s=>({t:nextSlot(),ref:chkAt()});
const out={};
setNow('2026-12-21T07:50');paintUpd();out.a=_el.innerHTML.replace(/<[^>]+>/g,'');out.a_kind=nextSlot().kind;
setIg('2026-12-21T11:05','2026-12-21T07:43','2026-12-21T11:05');setNow('2026-12-21T11:06');paintUpd();out.b=_el.innerHTML.replace(/<[^>]+>/g,'');
setIg('2026-12-21T13:04','2026-12-21T07:43','2026-12-21T13:04');setNow('2026-12-21T13:05');paintUpd();out.c=_el.innerHTML.replace(/<[^>]+>/g,'');
out.c_ts=tabState().schedule.next.t;out.c_tref=tabState().schedule.ref;out.c_feedref=tabState().feed.ref;out.c_spref=tabState().special.ref;out.c_spnext=tabState().special.next.t;out.c_kind=nextSlot().kind;
innerWidth=390;setNow('2026-12-21T13:05');paintUpd();out.mob=_el.innerHTML.replace(/<[^>]+>/g,'');innerWidth=1280;
setNow('2026-12-21T15:20');paintUpd();out.d=_el.innerHTML.replace(/<[^>]+>/g,'');
setNow('2026-12-21T15:30');paintUpd();out.e=_el.innerHTML.replace(/<[^>]+>/g,'');
setNow('2026-12-21T15:31');paintUpd();out.f=_el.innerHTML.replace(/<[^>]+>/g,'');
setIg('2026-12-21T15:00','2026-12-21T07:43','2026-12-21T15:00');setNow('2026-12-21T16:35');paintUpd();out.g=_el.innerHTML.replace(/<[^>]+>/g,'');
setIg('2026-12-21T22:40','2026-12-21T07:43','2026-12-21T22:40');setNow('2026-12-21T22:45');paintUpd();out.h=_el.innerHTML.replace(/<[^>]+>/g,'');
setIg('2026-12-26T07:00','2026-12-26T07:00','2026-12-26T07:00');setNow('2026-12-26T07:50');paintUpd();out.i=_el.innerHTML.replace(/<[^>]+>/g,'');
setIg('2026-12-26T09:10','2026-12-26T09:10','2026-12-26T09:10');setNow('2026-12-26T09:15');paintUpd();out.j=_el.innerHTML.replace(/<[^>]+>/g,'');
setIg('2026-12-25T07:00','2026-12-25T07:00','2026-12-25T07:00');setNow('2026-12-25T07:50');paintUpd();out.k=_el.innerHTML.replace(/<[^>]+>/g,'');
setIg('2026-12-21T13:04','2026-12-21T07:43','2026-12-21T13:04');M.source_status.everytime={usage_saver:true};setNow('2026-12-21T13:05');paintUpd();out.saver=_el.innerHTML.replace(/<[^>]+>/g,'');delete M.source_status.everytime;
return out;
"""


def _igq_harness(app):
    """app.js에서 머리말 '다음' 시각 계산에 쓰는 실제 함수 정의를 뽑아 JS 테스트 코드로 묶는다."""
    errs = []
    L = app.splitlines()

    def at(pre):
        return next((i for i, l in enumerate(L) if l.startswith(pre)), -1)

    parts = []
    i = at('const pad=n=>')
    if i < 0:
        errs.append("app.js: 빠른 확인 계산용 도우미(const pad=…) 없음")
    else:
        j = i
        while j < len(L) and not L[j].rstrip().endswith(';'):
            j += 1
        parts.append('\n'.join(L[i:j + 1]))
    for pre, why in (
        ('const kst=v=>', '확인 시각 파서(kst)'), ('const HOL=new Set', '공휴일 목록(HOL)'), ('const kstNow=', 'KST 현재 시각(kstNow)'),
        ('const vacOf=', '방학 시간표(vacOf)'), ('const updSlots=', '정기 갱신 시각(updSlots)'), ('const refAt=', '시각 인자(refAt)'),
        ('const nextRegAfter=', '다음 정기 갱신 시각(nextRegAfter)'), ('const LATE_MS=', '지연 기준 30분(LATE_MS)'),
        ('const QUICK_H=', '빠른 확인 시각 목록(QUICK_H)'), ('const QUICK_SKIP_WD=', '빠른 확인 스킵 기준(QUICK_SKIP_WD/WE)'),
        ('const quickOK=', '빠른 확인 겹침 판정(quickOK)'), ('const nextEtAfter=', '다음 확인 시각 계산(nextEtAfter)'),
        ('const quickPaused=', '사용량 절약 판정(quickPaused)'), ('const nextPubAfter=', '공개 다음 확인 시각(nextPubAfter)'),
        ('const nextSlot=', '머리말 다음 확인 시각(nextSlot)'), ('const STG_R=', '단계 순위(STG_R)'), ('const stgLv=', '단계 판별(stgLv)'),
        ('const IV_LV=', '단계 주기(IV_LV)'), ('const ivWord=', '단계 주기 문구(ivWord)'), ('const stgInfo=', '출처 단계 정보(stgInfo)'),
        ('const spStage=', '특별 보고 공개 단계(spStage)'), ('const krHm=', '12시간제 시각(krHm)'), ('const dayLab=', '날짜 말(dayLab)'),
        ('const refLab=', '확인 시각 라벨(refLab)'), ('const nextLab=', '다음 시각 라벨(nextLab)'),
    ):
        i = at(pre)
        if i < 0:
            errs.append(f'app.js: 빠른 확인 계산용 {why} 없음 — {pre}')
        else:
            parts.append(L[i])
    i0, i1 = at('const igStampList='), at('const chkAt=')
    if i0 < 0 or i1 < i0:
        errs.append('app.js: 인스타그램 확인 시각 목록·계산(igStampList·chkAt) 없음')
    else:
        parts.append('\n'.join(L[i0:i1 + 1]))
    i0 = at('const tabState=')
    if i0 < 0:
        errs.append('app.js: 탭 상태 계산(tabState) 없음')
    else:
        i1 = next((j for j in range(i0, len(L)) if L[j] == '};'), -1)
        if i1 < 0:
            errs.append('app.js: tabState 끝(};)을 찾지 못함')
        else:
            parts.append('\n'.join(L[i0:i1 + 1]))
    i0 = at('const paintUpd=')
    if i0 < 0:
        errs.append('app.js: 머리말 렌더러(paintUpd) 없음')
    else:
        i1 = next((j for j in range(i0, min(i0 + 8, len(L))) if 'u.innerHTML=mob?' in L[j]), -1)
        if i1 < 0:
            errs.append('app.js: paintUpd 본문(u.innerHTML=mob?…)을 찾지 못함')
        else:
            parts.append('\n'.join(L[i0:i1 + 1]))
    if errs:
        return '', errs
    pre = ("let M={updated:'2026-12-21T07:43',updated_ig:'2026-12-21T07:43',updated_press:'2026-12-21T07:43',updated_special:'2026-12-21T07:43',"
           "collection_status:{checked_at:'2026-12-21T07:43'},source_status:{instagram:{level:'주의',last_check:'2026-12-21T07:43'},press:{level:'주의'}},"
           "vacation:{from:'',to:'',weekday:['09:10','16:40','22:40'],weekend:['09:10','22:40']}};\n"
           "let innerWidth=1280;const _el={innerHTML:'',textContent:''};const $=s=>_el;let NOW=0;Date.now=()=>NOW;const soon=()=>false;\n")
    return pre + '\n'.join(parts) + '\n' + IGQ_JS_BODY, []


def check_ig_quick_schedule():
    """2026-12-21 빠른 점검(에브리타임·인스타그램 동시 확인): 머리말 '다음' 시각·지연 판정 로직과 이용 안내 공개 주기 표 검사."""
    errs = []
    app = globals().get('_app', '') or open(os.path.join(HERE, 'app.js'), encoding='utf8').read()
    idx = open(os.path.join(HERE, 'index.html'), encoding='utf8').read()
    gd = _guide_text()
    for need, why in (
        ('const igStampList=', '인스타그램 확인 시각 후보(checked_at·updated_ig·source_status.instagram.last_check·updated)'),
        ("const chkAt=()=>{const L=igStampList();return L.length?L.reduce((a,b)=>a>b?a:b):String(M.updated||'')};", '가장 늦은 인스타그램 확인 시각(chkAt)'),
        ('const lastCheck=()=>{const L=igStampList().map(kst)', '갱신 중단 판정도 빠른 점검 확인 시각 포함(lastCheck)'),
        ('const QUICK_H=[1,3,7,9,11,13,15,17,19,21,23];', '빠른 확인 시각 목록(01·03·07·09·11·13·15·17·19·21·23시)'),
        ('const QUICK_SKIP_WD=[7*60+10,16*60+40,22*60+40,23*60+30],QUICK_SKIP_WE=[9*60+10,22*60+40,23*60+30];', '정기 갱신 ±30분 스킵 기준(check.sh와 동일: 평일 07:10·16:40·22:40·23:30, 주말·공휴일 09:10·22:40·23:30)'),
        ('Math.abs(m-x)<=30', '빠른 확인 정기 갱신 ±30분 스킵'),
        ('const quickPaused=()=>!!(((M.source_status||{}).everytime||{}).usage_saver);', '사용량 절약(usage_saver) 시 빠른 확인 중지'),
        ('const nextPubAfter=v=>nextEtAfter(v,quickPaused());', '정기 갱신과 빠른 확인 중 더 이른 다음 확인 시각(nextPubAfter)'),
        ('const nextSlot=()=>nextPubAfter(chkAt());', "머리말 '다음' 시각 계산(nextSlot = 정기 갱신·빠른 확인 중 이른 시각)"),
        ("const igNext=nextPubAfter(igRef),prNext=nextRegAfter(prRef),etNext=nextEtAfter(etRef,S.everytime.usage_saver);", '자치 소식·일정 다음 확인 시각도 정기 갱신·빠른 확인 중 이른 시각'),
        ("{key:'instagram',...S.instagram,next:nextPubAfter(chkAt())}", '특별 보고 공개 단계의 인스타그램 다음 확인 시각도 정기 갱신·빠른 확인 중 이른 시각'),
        ("spRef=[String(M.updated_special||''),igRef].sort().pop()", '특별 보고 확인 시각도 인스타그램 확인 시각(빠른 점검)과 연동'),
        ('if(ns){if(now>ns.ms+LATE_MS)nx=\'<span class="late">업데이트 지연</span>\';else nx=`다음 ${nextLab(ns)}`}', "머리말 지연 판정은 다음 확인 시각 + 30분(LATE_MS)"),
        ('const late=t.next;const nx=t.next?(Date.now()>late.ms+LATE_MS?', '탭별 지연 판정도 다음 확인 시각 + 30분(LATE_MS)'),
    ):
        if need not in app:
            errs.append(f'app.js: {why} 없음 — {need}')
    for bad, why in (
        ('nextSlot=()=>nextRegAfter(chkAt())', "머리말 '다음' 시각이 정기 갱신만 계산함 — 정기 갱신·빠른 확인 중 이른 시각으로 고칠 것"),
        ('igNext=nextRegAfter(igRef)', '자치 소식·일정 다음 확인 시각이 정기 갱신만 계산함 — 빠른 확인 포함'),
        ("{key:'instagram',...S.instagram,next:nextRegAfter(", '특별 보고 인스타그램 다음 확인 시각이 정기 갱신만 계산함 — 빠른 확인 포함'),
        ("[c.checked_at,M.updated_ig].map(v=>String(v||'')).find(", '인스타그램 확인 시각이 첫 값만 씀 — checked_at·updated_ig·source_status.instagram.last_check 중 가장 늦은 값으로 고칠 것'),
    ):
        if bad in app:
            errs.append(f'app.js: {why} ({bad})')
    # 이용 안내(공개) 출처별 주기 표 + 공개 화면 금지 단어
    _a = idx.find('<dialog id="about"')
    _b = idx.find('</dialog>', _a) if _a >= 0 else -1
    _abm = idx[_a:_b] if _a >= 0 and _b > _a else ''
    if not _abm:
        errs.append('index.html: 이용 안내(#about) 대화상자 없음')
    else:
        _row = re.search(r'<tr><th>자치 소식 · 일정<br>.*?</th><td>(.*?)</td></tr>', _abm, re.S)
        _cell = re.sub(r'<[^>]+>', '', _row.group(1)).strip() if _row else ''
        if _cell != IGQ_ABOUT_CELL:
            errs.append(f'index.html: 이용 안내 공개 출처별 주기 표의 자치 소식·일정 주기가 "{IGQ_ABOUT_CELL}"이 아님 — "{_cell}"')
        if IGQ_ABOUT_CELL not in _abm:
            errs.append(f'index.html: 이용 안내 공개판에 "{IGQ_ABOUT_CELL}" 문구 없음')
        for _w in ('에브리타임', '업무 참고', '내부 참고'):
            if _w in _abm:
                errs.append(f'index.html: 이용 안내 공개판에 "{_w}" 노출 — 공개 화면에는 쓰지 말 것')
    _ps = app.find('/* about-public:start */')
    _pe = app.find('/* about-public:end */')
    _abapp = app[_ps:_pe] if _ps >= 0 and _pe > _ps else ''
    if not _abapp:
        errs.append('app.js: 공개 이용 안내 렌더 구간(about-public) 표시 없음')
    else:
        for _w in ('에브리타임', '업무 참고', '내부 참고'):
            if _w in _abapp:
                errs.append(f'app.js: 공개 이용 안내 렌더 구간에 "{_w}" 노출')
    # 지침 반영
    for _gs, _why in (
        ('빠른 점검(에브리타임·인스타그램 동시 확인)', '빠른 점검(에브리타임·인스타그램 동시 확인) 규칙'),
        ('지연 판정 기준', "머리말 '다음' 시각·지연 판정 기준"),
        ('이용 안내(공개) 출처별 주기 표', '이용 안내 공개 주기 표 규칙'),
        ('커밋 제목 규칙', '커밋 제목 규칙'),
        ('공개/암호화 분리 규칙', '공개/암호화 분리 규칙'),
        ('nextPubAfter', '다음 확인 시각 계산 기준(nextPubAfter)'),
        (IGQ_ABOUT_CELL, f'이용 안내 주기 표 문구({IGQ_ABOUT_CELL})'),
    ):
        if _gs not in gd:
            errs.append(f'WRITING-GUIDE.md: {_why} 없음 — {_gs}')
    # 실제 JS 계산 검증(Playwright)
    src, herrs = _igq_harness(app)
    errs += herrs
    if herrs:
        return errs
    try:
        from playwright.sync_api import sync_playwright
    except Exception as exc:  # noqa: BLE001
        errs.append(f'빠른 확인 시각 검증: Playwright를 불러오지 못해 실행할 수 없음 — {exc}')
        return errs
    _here = os.path.abspath(HERE)
    _anc = []
    _c = _here
    while True:
        _anc.append(_c)
        _p = os.path.dirname(_c)
        if _p == _c:
            break
        _c = _p
    _chrome = None
    _libdir = None
    for _r in _anc:
        _pb = os.path.join(_r, '.pw-browsers')
        if _chrome is None and os.path.isdir(_pb):
            for _d in sorted(os.listdir(_pb)):
                for _rel in ('chrome-linux64/chrome', 'chrome-headless-shell-linux64/chrome-headless-shell'):
                    _pth = os.path.join(_pb, _d, _rel)
                    if os.path.exists(_pth):
                        _chrome = _pth
                        break
                if _chrome:
                    break
        _ld = os.path.join(_r, 'deps', 'root', 'usr', 'lib', 'x86_64-linux-gnu')
        if _libdir is None and os.path.isdir(_ld):
            _libdir = _ld
    _env = dict(os.environ)
    if _libdir:
        _env['LD_LIBRARY_PATH'] = _libdir + (':' + _env['LD_LIBRARY_PATH'] if _env.get('LD_LIBRARY_PATH') else '')
    try:
        with sync_playwright() as p:
            _kw = {}
            if _chrome:
                _kw['executable_path'] = _chrome
            if _env.get('LD_LIBRARY_PATH'):
                _kw['env'] = _env
            br = p.chromium.launch(**_kw)
            pg = br.new_page()
            res = pg.evaluate('(src)=>{return new Function(src)();}', src)
            br.close()
    except Exception as exc:  # noqa: BLE001
        errs.append(f'빠른 확인 시각 JS 검증 실행 오류: {exc}')
        return errs
    exp = {
        'a': '학생팀 · 인스타그램 오늘 오전 7:43 확인 · 다음 오전 9:00',
        'b': '학생팀 · 인스타그램 오늘 오전 11:05 확인 · 다음 오후 1:00',
        'c': '학생팀 · 인스타그램 오늘 오후 1:04 확인 · 다음 오후 3:00',
        'd': '학생팀 · 인스타그램 오늘 오후 1:04 확인 · 다음 오후 3:00',
        'e': '학생팀 · 인스타그램 오늘 오후 1:04 확인 · 다음 오후 3:00',
        'f': '학생팀 · 인스타그램 오늘 오후 1:04 확인 · 업데이트 지연',
        'g': '학생팀 · 인스타그램 오늘 오후 3:00 확인 · 다음 오후 4:40',
        'h': '학생팀 · 인스타그램 오늘 오후 10:40 확인 · 다음 내일 오전 1:00',
        'i': '학생팀 · 인스타그램 오늘 오전 7:00 확인 · 다음 오전 9:10',
        'j': '학생팀 · 인스타그램 오늘 오전 9:10 확인 · 다음 오전 11:00',
        'k': '학생팀 · 인스타그램 오늘 오전 7:00 확인 · 다음 오전 9:10',
        'saver': '학생팀 · 인스타그램 오늘 오후 1:04 확인 · 다음 오후 4:40',
        'mob': '인스타그램 오늘 오후 1:04 확인 · 다음 오후 3:00',
    }
    _why = {
        'a': '07:43 뒤 다음 빠른 확인 09:00(정기 16:40보다 이름)', 'b': '11:05 뒤 다음 빠른 확인 13:00',
        'c': '13:04(빠른 점검) 뒤 다음 빠른 확인 15:00', 'd': '15:20에는 아직 15:00 예정 시각 표시',
        'e': '15:30 경계는 지연 아님', 'f': '15:31(30분 초과)부터 업데이트 지연',
        'g': '17:00 빠른 확인은 16:40 정기 갱신 ±30분이라 건너뛰고 16:40이 다음', 'h': '23:00은 정기 갱신(22:40·23:30) ±30분이라 건너뛰고 다음 날 01:00',
        'i': '토요일 09:00은 09:10 정기 갱신 ±30분이라 건너뛰고 09:10이 다음', 'j': '토요일 09:10 뒤 다음 빠른 확인 11:00',
        'k': '공휴일(금) 09:00은 09:10 정기 갱신 ±30분이라 건너뛰고 09:10이 다음', 'saver': 'usage_saver면 빠른 확인 없이 정기 갱신 16:40',
        'mob': '휴대폰(700px 미만) 머리말 문구',
    }
    for k, v in exp.items():
        if res.get(k) != v:
            errs.append(f"빠른 확인 시각 JS 검증 실패({k}: {_why.get(k, '')}): '{res.get(k)}' ≠ 기대 '{v}'")
    for k, v, why in (('a_kind', 'quick', '07:50 다음이 빠른 확인 09:00'), ('c_kind', 'quick', '13:05 다음이 빠른 확인 15:00'),
                      ('c_ts', '15:00', '자치 소식·일정 다음 확인 시각'), ('c_tref', '2026-12-21T13:04', '자치 소식·일정 확인 시각(빠른 점검 연동)'),
                      ('c_feedref', '2026-12-21T13:04', '자치 소식 확인 시각(빠른 점검 연동)'),
                      ('c_spref', '2026-12-21T13:04', '특별 보고 확인 시각(빠른 점검 연동)'), ('c_spnext', '15:00', '특별 보고 다음 확인 시각')):
        if res.get(k) != v:
            errs.append(f"빠른 확인 시각 JS 검증 실패({k}: {why}): '{res.get(k)}' ≠ 기대 '{v}'")
    return errs

# @@SEG 6


# ── 2026-12-25 #14652 명조체 고정본(v1) 검사 ─────────────────────────────
FONT_V1_SHA256 = 'ef9a95fccacffeab285e7d268d0d251ab45067d6866b3da1955349d32429ce58'
FONT_V1_FILE = 'assets/NotoSerifKR-v1.woff2'
FONT_V1_FACE = ('@font-face{font-family:"Noto Serif KR";src:url("assets/NotoSerifKR-v1.woff2?v=1") '
                'format("woff2");font-weight:600 700;font-style:normal;font-display:swap}')
FONT_V1_PRELOAD = '<link rel="preload" href="assets/NotoSerifKR-v1.woff2?v=1" as="font" type="font/woff2" crossorigin>'
FONT_V1_FALLBACK = '"Noto Serif KR","Noto Serif CJK KR","Nanum Myeongjo",serif'
_FONT_REPORT = ''


def _font_is_text(c):
    """명조체로 보여야 하는 글자 범위(한글·한자·영문·문장부호류). 이모지·장식 기호(2600~27BF)는 뺀다."""
    o = ord(c)
    return (0x20 <= o <= 0x7E or 0xAC00 <= o <= 0xD7A3 or 0x1100 <= o <= 0x11FF or 0x3130 <= o <= 0x318F
            or 0x4E00 <= o <= 0x9FFF or 0x2000 <= o <= 0x206F or 0x2100 <= o <= 0x214F
            or 0x2190 <= o <= 0x21FF or 0x2200 <= o <= 0x22FF or 0x2460 <= o <= 0x24FF
            or 0x2500 <= o <= 0x25FF or 0x3000 <= o <= 0x303F or 0xFF00 <= o <= 0xFFEF)


def _font_screen_text():
    """화면에 쓰인 글자 — 두 캠퍼스 공개 자료 + 화면 코드 + 복호화한 잠금 자료(특별 보고·업무 참고·규정 판정)."""
    chars = set()
    for fn in ('index.html', 'styles.css', 'app.js', 'data-jukjeon.js', 'data-cheonan.js'):
        p = os.path.join(HERE, fn)
        if os.path.exists(p):
            chars |= set(open(p, encoding='utf8').read())
    if isinstance(STAFF_PAYLOAD, dict):
        chars |= set(json.dumps(STAFF_PAYLOAD, ensure_ascii=False))
    _cp = os.path.join(HERE, 'staff-cheonan.enc.json')
    if os.path.exists(_cp) and _pw:
        try:
            chars |= set(json.dumps(_dec_staff(json.load(open(_cp, encoding='utf8'))), ensure_ascii=False))
        except Exception:  # noqa: BLE001
            pass
    return {c for c in chars if _font_is_text(c)}


def check_site_name():
    """2026-12-25 #14720 링크·창 이름 '단국 학생자치 브리핑': <title>·og:title·og:description·manifest name·WebAuthn rp.name 고정, 머리말·첫 화면 제목만 캠퍼스명 유지."""
    errs = []
    idx = open(os.path.join(HERE, 'index.html'), encoding='utf8').read()
    app = open(os.path.join(HERE, 'app.js'), encoding='utf8').read()
    SITE = '단국 학생자치 브리핑'
    DESC = '단국대학교 죽전·천안캠퍼스 학생자치기구 소식·일정 브리핑'
    # ① index.html 원본 — <title>·og:title·og:description
    if idx.count(f'<title>{SITE}</title>') != 1:
        errs.append(f'index.html: <title>이 "{SITE}"와 다름 — 링크·창 이름은 {SITE} 하나로 고정')
    if idx.count(f'<meta property="og:title" content="{SITE}">') != 1:
        errs.append(f'index.html: og:title이 "{SITE}"와 다름 — 링크 미리보기 제목은 {SITE} 하나로 고정')
    if idx.count(f'<meta property="og:description" content="{DESC}">') != 1:
        errs.append(f'index.html: og:description이 "{DESC}"와 다름')
    for bad in ('<title>죽전 학생자치 브리핑</title>', '<title>천안 학생자치 브리핑</title>',
                'property="og:title" content="죽전 학생자치 브리핑"', 'property="og:title" content="천안 학생자치 브리핑"'):
        if bad in idx:
            errs.append(f'index.html: 캠퍼스별 창 이름이 남음 — {bad}')
    # ② 첫 화면 제목은 캠퍼스와 무관하게 '단국 학생자치 브리핑' 고정, 머리말(h1)만 캠퍼스명 유지
    if idx.count('<span class="ko">단국 학생자치 브리핑</span>') != 1:
        errs.append('index.html: 첫 로딩 화면(#splash .ko)이 "단국 학생자치 브리핑" 고정이 아님 — 캠퍼스와 무관하게 단국 학생자치 브리핑')
    _spm = re.search(r'<div id="splash">.*?</div>', idx, re.S)
    if not _spm or '<span class="ko">단국 학생자치 브리핑</span>' not in _spm.group(0):
        errs.append('index.html: 첫 로딩 화면(#splash) 안 제목이 "단국 학생자치 브리핑"이 아님')
    if idx.count('<span class="ko">죽전 학생자치 브리핑</span>') != 1:
        errs.append('index.html: 머리말(h1)의 캠퍼스 제목(죽전 학생자치 브리핑)이 1곳 그대로가 아님')
    # ③ app.js — 캠퍼스와 관계없이 고정, 머리말(h1)만 캠퍼스명 치환, 첫 화면 2.2초·움직임 줄이기·프리로드
    for need, why in (
        (f"const SITE_TITLE='{SITE}',SITE_DESC='{DESC}';", '링크·창 이름 고정 상수(SITE_TITLE·SITE_DESC)'),
        ('document.title=SITE_TITLE;', '창 이름 고정(document.title=SITE_TITLE)'),
        ("if(og)og.setAttribute('content',SITE_TITLE);", 'og:title 고정 갱신(SITE_TITLE)'),
        ("if(od)od.setAttribute('content',SITE_DESC);", 'og:description 고정 갱신(SITE_DESC)'),
        ("document.querySelectorAll('h1 .ko').forEach(el=>{el.textContent=nm})", '머리말(h1) 제목만 캠퍼스명 치환'),
        ("setTimeout(hide,2200)", '첫 화면 머무는 시간 2.2초(hide 2200ms)'),
        ("prefers-reduced-motion: reduce", '움직임 줄이기 설정 감지(prefers-reduced-motion: reduce)'),
        ("l.rel='preload';l.as='script'", '첫 화면 동안 캠퍼스 data-*.js 프리로드'),
        ("rp:{name:'단국 학생자치 브리핑',id:location.hostname}", '패스키 웹 앱 이름(rp.name) 고정·rp.id(location.hostname) 유지'),
    ):
        if need not in app:
            errs.append(f'app.js: {why} 없음 — {need[:90]}')
    if "querySelectorAll('#splash .ko, h1 .ko')" in app or "querySelector('#splash .ko')" in app:
        errs.append('app.js: 첫 화면(#splash .ko)을 캠퍼스 이름으로 바꾸는 선택자가 남음 — 머리말(h1 .ko)만 캠퍼스명 치환')
    if 'setTimeout(hide,1100)' in app:
        errs.append('app.js: 첫 화면 머무는 시간이 아직 1100ms — 2200ms로 늘린다')
    if 'document.title=nm;' in app:
        errs.append('app.js: 창 이름이 캠퍼스별 이름(nm)으로 바뀜 — 캠퍼스와 관계없이 단국 학생자치 브리핑으로 고정')
    if "const nm=campusKo()+' 학생자치 브리핑';" not in app:
        errs.append("app.js: 머리말·첫 화면 제목 캠퍼스명(nm=campusKo()+' 학생자치 브리핑')이 없음")
    if 'rp:{name:`${campusKo()}' in app:
        errs.append('app.js: 패스키 웹 앱 이름(rp.name)이 아직 캠퍼스별 이름 — 단국 학생자치 브리핑으로 고정')
    # ④ manifest name·short_name
    for _mf in ('manifest.json', 'manifest-cheonan.json'):
        try:
            _m = json.load(open(os.path.join(HERE, _mf), encoding='utf8'))
            if _m.get('name') != '단국 학생자치 브리핑 · D:briefing':
                errs.append(f'{_mf}: name이 "단국 학생자치 브리핑 · D:briefing"와 다름 — {_m.get("name")!r}')
            if _m.get('short_name') != 'D:briefing':
                errs.append(f'{_mf}: short_name은 "D:briefing" 유지')
        except Exception as exc:  # noqa: BLE001
            errs.append(f'{_mf} 읽기 실패: {exc}')
    return errs


def check_font_fixed():
    """2026-12-25 #14652 명조체 고정본(v1): ① 고정본 해시·git 변경 검사 ② 화면 글자 누락 보고 ③ @font-face·preload·대체 글꼴."""
    global _FONT_REPORT
    errs = []
    fp = os.path.join(HERE, FONT_V1_FILE)
    old_fp = os.path.join(HERE, 'assets', 'NotoSerifKR.woff2')
    if os.path.exists(old_fp):
        errs.append('옛 서브셋 글꼴 assets/NotoSerifKR.woff2가 남아 있음 — 지우고 고정본 NotoSerifKR-v1.woff2만 둘 것')
    if not os.path.exists(fp):
        errs.append('명조체 고정본 assets/NotoSerifKR-v1.woff2 없음 — 고정본(v1)을 그대로 둘 것(정기 업데이트에서 재생성 금지)')
        return errs
    import hashlib as _hl
    _sha = _hl.sha256(open(fp, 'rb').read()).hexdigest()
    if _sha != FONT_V1_SHA256:
        errs.append(f'명조체 고정본 변경: assets/NotoSerifKR-v1.woff2 내용 해시가 기준({FONT_V1_SHA256[:12]}…)과 다름 — 정기 업데이트에서 글꼴을 다시 만들지 말 것. 글꼴을 바꿀 때만 v2 새 이름·?v=2·FONT_V1_SHA256 갱신')
    # git: 업데이트 커밋·작업 트리에서 고정본을 건드렸는지(v1 최초 생성 커밋은 내용 해시가 같아 통과)
    try:
        import subprocess as _sp
        _repo = HERE if os.path.isdir(os.path.join(HERE, '.git')) else os.path.abspath(os.path.join(HERE, '..', 'work', 'dku-pages-repo'))
        if os.path.isdir(os.path.join(_repo, '.git')):
            def _g(*a):
                _r = _sp.run(['git', '-C', _repo, *a], capture_output=True)
                return _r.returncode, _r.stdout
            _rc, _st = _g('status', '--porcelain', '--', FONT_V1_FILE)
            if _st.decode('utf-8', 'ignore').strip() and _sha != FONT_V1_SHA256:
                errs.append('명조체 고정본 변경: 작업 트리(커밋 전)에서 assets/NotoSerifKR-v1.woff2가 바뀜 — 고정본은 업데이트에서 건드리지 말 것')
            if _g('rev-parse', '--verify', 'HEAD~1')[0] == 0 and _g('diff', '--name-only', 'HEAD~1', 'HEAD', '--', FONT_V1_FILE)[1].strip():
                _rcb, _blob = _g('show', 'HEAD:' + FONT_V1_FILE)
                if _rcb == 0 and _hl.sha256(_blob).hexdigest() != FONT_V1_SHA256:
                    errs.append('명조체 고정본 변경: 마지막 커밋이 assets/NotoSerifKR-v1.woff2를 바꿈 — 업데이트 커밋에서 글꼴 변경 금지(v1 최초 생성만 예외)')
    except Exception:  # noqa: BLE001
        pass
    # @font-face(고정 ?v=1)·preload·대체 글꼴
    _css = open(os.path.join(HERE, 'styles.css'), encoding='utf8').read() if os.path.exists(os.path.join(HERE, 'styles.css')) else ''
    _idx = open(os.path.join(HERE, 'index.html'), encoding='utf8').read() if os.path.exists(os.path.join(HERE, 'index.html')) else ''
    if FONT_V1_FACE not in _css:
        errs.append('styles.css 1행 명조체 @font-face가 고정본 형식이 아님 — ' + FONT_V1_FACE)
    if re.search(r'NotoSerifKR-v1\.woff2\?v=(?!1")', _css):
        errs.append('styles.css: 글꼴 주소 ?v=가 1이 아님 — 글꼴은 ?v=1 고정(자료 버전 ?v=YYYYMMDDHHMM과 분리)')
    if _css.count(FONT_V1_FALLBACK) < 15:
        errs.append(f'styles.css: 명조체 대체 글꼴 {FONT_V1_FALLBACK} 선언이 {_css.count(FONT_V1_FALLBACK)}곳뿐 — 명조체 선언 모두에 지정할 것')
    if 'Hahmlet' in _css:
        errs.append('styles.css: 옛 대체 글꼴 "Hahmlet"이 남아 있음 — "Noto Serif CJK KR","Nanum Myeongjo",serif로 바꿀 것')
    if _idx.count('rel="preload"') != 1 or FONT_V1_PRELOAD not in _idx:
        errs.append('index.html: 명조체 고정본 preload 없음/형식 다름 — <head>에 ' + FONT_V1_PRELOAD + ' 한 줄만 둘 것')
    # 화면 글자 가운데 고정본에 없는 글자 보고
    try:
        from fontTools.ttLib import TTFont
        _cm = TTFont(fp).getBestCmap()
        _txt = _font_screen_text()
        _miss = sorted(c for c in _txt if ord(c) not in _cm)
        _FONT_REPORT = (f'[명조체 고정본 v1] 화면 글자 {len(_txt)}자 중 고정본에 없는 글자 {len(_miss)}자'
                        + ((': ' + ''.join(_miss)[:60]) if _miss else ' (한글 완성형 KS X 1001 2,350자·기호·ASCII 포함)'))
        if _miss:
            _WARNS.append(f'명조체 고정본 누락 글자 {len(_miss)}자: {"".join(_miss)[:40]} — 고정본에 없는 드문 글자(대체 글꼴로 표시됨). 고정본에 넣어야 하면 v2로 새로 만들 것')
    except Exception as _exc:  # noqa: BLE001
        errs.append(f'명조체 고정본 점검 실패: {_exc}')
    return errs
