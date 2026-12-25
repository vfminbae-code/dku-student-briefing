# -*- coding: utf-8 -*-
"""25장 PC 3단(목차|본문|요약)·PC 정렬 검사(full 전용) — 장별 검사 파일(2026-12-25 4차 최적화).

common.py 의 이름 공간에서 실행됩니다(공통 함수·자료 읽기는 common.py).
구획(# @@SEG)은 원래 실행 순서를 지키기 위한 것이며 common.SEGMENT_ORDER 가 차례로 실행합니다.
실행 입구: check_data.py(자료 검사) · check_full.py(자료+화면·코드).
"""

# @@SEG 1


# ── 2026-12-21 PC 1200px 이상 3단(목차|본문|요약) 배치 검사(#12228) ────────────
def check_pc3_layout():
    errs = []
    css = open(os.path.join(HERE, 'styles.css'), encoding='utf8').read()
    app = open(os.path.join(HERE, 'app.js'), encoding='utf8').read()
    gd = _guide_text()
    # ① 1200px 이상에서만 3단 격자(보이는 탭에만 :not([hidden]))·칸 너비·간격
    for need, why in (
        ('#v-special:not([hidden]).pc3,#v-press:not([hidden]).pc3,#v-everytime:not([hidden]).pc3{display:grid;grid-template-columns:200px minmax(0,1fr) 280px;column-gap:var(--pc-gap);align-items:start}', '1200~1279px 3단 격자(200px|1fr|280px·gap var(--pc-gap)·보이는 탭 :not([hidden]))'),
        ('#v-special:not([hidden]).pc3,#v-press:not([hidden]).pc3,#v-everytime:not([hidden]).pc3{grid-template-columns:230px minmax(0,1fr) 320px}', '1280px 이상 3단 격자(230px|1fr|320px)'),
        ('#v-special.pc3>*,#v-press.pc3>*,#v-everytime.pc3>*{max-width:none;margin-inline:0}', '1200px 이상에서 760px 제한·가운데 정렬 풀기'),
        ('#v-special>*,#v-press>*,#v-everytime>*,#list .sps .spl,#list .prc{max-width:760px}', '1199px 이하 760px 제한 유지'),
        ('@media(max-width:1199px){', '1199px 이하 전용 규칙 블록'),
    ):
        if need not in css:
            errs.append(f'styles.css: {why} 없음 — {need[:70]}')
    if not re.search(r'#v-special\.pc3 \.pc-toc,[^{]*\{[^}]*position:sticky;top:var\(--pc-top,96px\)[^}]*max-height:calc\(100vh - var\(--pc-top,96px\) - 16px\)[^}]*overflow-y:auto[^}]*background:#fff;border:1px solid var\(--card-line\);border-radius:var\(--card-radius\);padding:var\(--card-pad\)\}', css):
        errs.append('styles.css: 목차·요약 칸 sticky(top var(--pc-top))·max-height·overflow-y:auto·흰 상자(var(--card-line)·var(--card-radius)·var(--card-pad)) 규칙 없음')
    if not re.search(r'\.pc-h\{[^}]*font-size:var\(--label-size\)[^}]*color:#5d6472', css):
        errs.append('styles.css: 칸 안 소제목(.pc-h) var(--label-size) 12.5px 회색(#5d6472) 규칙 없음')
    if '#eef0f3' not in css:
        errs.append('styles.css: 항목 사이 옅은 줄(#eef0f3) 없음')
    if not re.search(r'@media print\{[^}]*#v-special\.pc3,#v-press\.pc3,#v-everytime\.pc3\{display:block!important\}', css):
        errs.append('styles.css: 인쇄(@media print) 1단 유지 규칙 없음')
    # ② app.js — 3단 틀·목차/요약 내용·IntersectionObserver·sticky 높이
    for need, why in (
        ('class="pc-toc"', '왼쪽 목차 칸(.pc-toc)'), ('class="pc-main"', '가운데 본문 칸(.pc-main)'), ('class="pc-sum"', '오른쪽 요약 칸(.pc-sum)'),
        ('class="pc3w"', '3단 묶음(.pc3w)'), ("v.classList.add('pc3')", '3단 적용 표시(pc3)'),
        ("v.classList.remove('pc3')", '잠금·빈 화면에서 pc3 표시 제거'),
        ('data-pc-go="', '목차 항목 클릭 대상(data-pc-go)'),
        ('pcObserve', '목차 현재 위치 관찰(pcObserve)'), ('IntersectionObserver', 'IntersectionObserver 현재 사안 표시'),
        ('pcTopSync', '머리말 높이+12px(--pc-top) 동기화'), ("'--pc-top'", 'CSS 변수 --pc-top'),
        ('spSumHtml', '특별 보고 요약(다음 고비·규정 확인 필요)'), ('다음 고비', '특별 요약 ① 다음 고비'),
        ('규정 확인 필요', '특별 요약 ② 규정 확인 필요'), ('pc-dd', '다음 고비 D-날짜 딱지'),
        ('prSumHtml', '언론 보도 요약(분류별 건수·최근 매체)'), ('분류별 건수', '언론 요약 ① 분류별 건수'),
        ('최근 매체', '언론 요약 ② 최근 매체'), ('사안별 흐름', '업무 참고 요약 ② 사안별 흐름'),
        ('etMini(L,so)', '업무 참고 요약 ② 미니 그래프 목록'), ('pc-hn', '분류별 건수 현재 필터 기준 표시'),
        ('et-minis', '업무 참고 요약 미니 목록 묶음'),
    ):
        if need not in app:
            errs.append(f'app.js: {why} 없음 — {need}')
    if not re.search(r'spSumHtml=\(\)=>\{.*?sprJudge\(t\)!==\'확인 필요\'', app, re.S):
        errs.append("app.js: 특별 보고 규정 확인 필요가 '확인 필요' 딱지가 붙은 사안만 거르지 않음")
    if not re.search(r'dues\.slice\(0,5\)', app):
        errs.append('app.js: 다음 고비 최대 5개 제한(dues.slice(0,5)) 없음')
    if 'd<tk' not in app:
        errs.append('app.js: 다음 고비 지난 일정 제외(d<tk) 없음')
    if not re.search(r'media\.slice\(0,10\)', app):
        errs.append('app.js: 최근 매체 최대 10개(media.slice(0,10)) 없음')
    if "prCat==='전체'?'전체 보도 기준':`필터 ${prCat} 기준`" not in app:
        errs.append('app.js: 분류별 건수 소제목 옆 현재 필터 기준 표시 없음')
    # ③ 지침
    if 'PC 1200px 이상 3단' not in gd:
        errs.append("WRITING-GUIDE.md: 'PC 1200px 이상 3단' 화면 배치 규칙 없음")
    if 'check_pc3_layout' not in gd and False:
        pass
    return errs

# ── 2026-12-25 PC 레이아웃 통일(1200px 이상) 정렬 검사 ────────────────────────
# 1200px 이상에서 세 탭(press·special·everytime)이 탭 머리(제목·설명·시각) 바로 아래 20px에서 3단을 시작하고,
# 가운데 칸 맨 위에 작은 회색 이름표(.pc-mlabel) 한 줄 → (필터) → 같은 카드 틀(흰 바탕·1px var(--card-line)·var(--card-radius)·var(--card-pad)·카드 사이 14px)이 놓이고,
# 카드 제목 시작 x가 카드 왼쪽 + 20px(1px 테두리 + 20px 안쪽 여백 = 21px)로 세 탭이 같은지 1440px 화면에서 실측한다.
# 1199px 이하는 그대로(.pc-mlabel·.spno 숨김, 필터는 탭 머리 아래 전체 폭 줄).
def check_pc_align():
    errs = []
    css = open(os.path.join(HERE, 'styles.css'), encoding='utf8').read()
    app = open(os.path.join(HERE, 'app.js'), encoding='utf8').read()
    gd = _guide_text()
    for v, val in (('--pc-gap', '22px'), ('--card-pad', '18px 20px'), ('--card-radius', '12px'), ('--card-line', '#e2e4e8'), ('--label-size', '12.5px')):
        if not re.search(r':root\{[^}]*' + re.escape(v) + ':' + re.escape(val), css):
            errs.append(f'styles.css: PC 3단 공통값 변수 {v}:{val}가 :root에 없음 — 카드·좌우 상자·이름표가 이 변수 하나만 쓰게 한다')
    for need, why in (
        ('.pc-mlabel,.spno{display:none}', '1199px 이하에서 PC 이름표(.pc-mlabel)·사안 번호(.spno) 숨김'),
        ('#v-special:not([hidden]).pc3{grid-template-areas:"tab tab tab" "toc mlab sum" "toc main sum"}', '특별 보고 3단 칸 배치(이름표가 가운데 칸 맨 위)'),
        ('#v-press:not([hidden]).pc3,#v-everytime:not([hidden]).pc3{grid-template-areas:"tab tab tab" "toc mlab sum" "toc filt sum" "toc main sum"}', '언론 보도·업무 참고 3단 칸 배치(이름표 아래 필터, 그 아래 본문)'),
        ('#v-special.pc3>.tabh,#v-press.pc3>.tabh,#v-everytime.pc3>.tabh{grid-area:tab;margin-bottom:20px}', '탭 머리와 3단 사이 20px 간격'),
        ('#v-special.pc3>.tabh .thid,#v-press.pc3>.tabh .thid,#v-everytime.pc3>.tabh .thid,#v-schedule .tabh .thid{min-height:34px}', '네 탭 탭 머리 제목 줄(.thid) 최소 34px — 세 탭 3단 시작 y를 절대값으로도 같게'),
        ('.pc-mlabel{display:block;grid-area:mlab;margin:0;font-size:var(--label-size);font-weight:600;line-height:1.55;color:#5d6472;letter-spacing:-.01em}', '가운데 칸 맨 위 이름표(.pc-mlabel: --label-size 12.5px·회색 #5d6472)'),
        ('#v-press.pc3>.prf,#v-everytime.pc3>.et-line{grid-area:filt}', '언론 보도 분류 필터(.prf)·업무 참고 기간 필터(.et-line)를 가운데 칸 맨 위로 이동'),
        ('#v-press.pc3 .pc-main>article.prc{background:#fff;border:1px solid var(--card-line);border-radius:var(--card-radius);padding:var(--card-pad);margin-top:0}', '언론 보도 기사 카드 틀(흰 바탕·var(--card-line)·var(--card-radius)·var(--card-pad))'),
        ('#v-press.pc3 .pc-main>article.prc+article.prc{margin-top:14px}', '언론 보도 카드 사이 14px'),
        ('#v-everytime.pc3 .eth{display:none}', '업무 참고 큰 소제목(.eth) 숨김 — 가운데 칸 이름표로 대체'),
        ('#v-everytime.pc3 .pc-main>section.ettp{background:#fff;border:1px solid var(--card-line);border-radius:var(--card-radius);padding:var(--card-pad)!important;margin-top:0}', '업무 참고 사안 카드 틀(흰 바탕·var(--card-line)·var(--card-radius)·var(--card-pad))'),
        ('#v-everytime.pc3 .pc-main>section.ettp+section.ettp{margin-top:14px}', '업무 참고 카드 사이 14px'),
        ('#v-special.pc3 .pc-main>.tp{display:flex;flex-direction:column;background:#fff;border:1px solid var(--card-line);border-radius:var(--card-radius)', '특별 보고 사안 카드 틀(흰 바탕·var(--card-line)·var(--card-radius))'),
        ('#v-special.pc3 .pc-main>.tp+.tp{margin-top:14px}', '특별 보고 카드 사이 14px'),
        ('#v-special.pc3 .pc-main>.tp .sphd{order:1;background:var(--tint-4);padding:18px 20px 12px;border-radius:var(--card-radius) var(--card-radius) 0 0}', '특별 보고 옅은 남색 머리띠 유지 + 작은 정보 줄(.sphd)을 제목 위로'),
        ('#v-special.pc3 .pc-main>.tp>.tpband{order:2;background:var(--tint-4);padding:0 20px 14px;border-radius:0}', '특별 보고 머리띠 안 제목 시작 = 카드 왼쪽 1px 테두리 + 20px 안쪽 여백'),
        ('#v-schedule .tabh{margin-bottom:20px}', '일정 탭 탭 머리 아래 20px에서 달력 칸 시작'),
        ('#v-schedule .sc .ch{margin-top:0}', '일정 탭 월 이동 줄을 달력 칸 맨 위 이름표 자리로'),
        ('#v-schedule .sc>div:last-child{background:#fff;border:1px solid var(--card-line);border-radius:var(--card-radius);padding:var(--card-pad)}', '일정 탭 오른쪽 오늘·지금 진행 중 목록을 요약 칸과 같은 상자로'),
    ):
        if need not in css:
            errs.append(f'styles.css: PC 정렬 {why} 규칙 없음 — {need[:60]}')
    for need, why in (
        ('class="pc-mlabel">보도 ${L.length}건 · 최신순<', '언론 보도 가운데 이름표 "보도 ○건 · 최신순"(실제로 그린 건수)'),
        ('class="pc-mlabel">사안 ${T_.length}건<', '특별 보고 가운데 이름표 "사안 ○건"'),
        ('class="pc-mlabel">주요 동향 ${cnt[etP]}건 · 반응 큰 순<', '업무 참고 가운데 이름표 "주요 동향 ○건 · 반응 큰 순"'),
        ('class="spno">사안 ${i+1}</span>', '특별 보고 카드 작은 정보 줄의 사안 번호(.spno)'),
    ):
        if need not in app:
            errs.append(f'app.js: PC 정렬 {why} 없음 — {need}')
    if '--pc-gap' not in gd or '--card-pad' not in gd:
        errs.append('guide: PC 3단 공통값(--pc-gap·--card-pad·--card-radius·--card-line·--label-size) 규칙 없음 — guide/25-typography.md 3단 문단을 고칠 것')
    if _DATA_ONLY:
        return errs
    try:
        from playwright.sync_api import sync_playwright
    except Exception as exc:  # noqa: BLE001
        errs.append(f'PC 정렬 실측: Playwright를 불러오지 못해 실행할 수 없음 — {exc}')
        return errs
    import functools as _ft, http.server as _hs, socketserver as _ss, threading as _th
    _here = os.path.abspath(HERE)
    _anc = []; _c = _here
    while True:
        _anc.append(_c); _p = os.path.dirname(_c)
        if _p == _c: break
        _c = _p
    _chrome = None; _libdir = None
    for _r in _anc:
        _pb = os.path.join(_r, '.pw-browsers')
        if _chrome is None and os.path.isdir(_pb):
            for _d in sorted(os.listdir(_pb)):
                for _rel in ('chrome-linux64/chrome', 'chrome-headless-shell-linux64/chrome-headless-shell'):
                    _pth = os.path.join(_pb, _d, _rel)
                    if os.path.exists(_pth): _chrome = _pth; break
                if _chrome: break
        _ld = os.path.join(_r, 'deps', 'root', 'usr', 'lib', 'x86_64-linux-gnu')
        if _libdir is None and os.path.isdir(_ld): _libdir = _ld
    _env = dict(os.environ)
    if _libdir: _env['LD_LIBRARY_PATH'] = _libdir + (':' + _env['LD_LIBRARY_PATH'] if _env.get('LD_LIBRARY_PATH') else '')
    class _Handler(_hs.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    class _Server(_ss.TCPServer):
        allow_reuse_address = True
    _srv = _Server(('127.0.0.1', 0), _ft.partial(_Handler, directory=HERE))
    _port = _srv.server_address[1]
    _th.Thread(target=_srv.serve_forever, daemon=True).start()
    _JS = """(k)=>{
      const q=(s,r=document)=>r.querySelector(s);
      const v=document.getElementById('v-'+k), tabh=q('.tabh',v), toc=q('.pc-toc',v), ml=q('.pc-mlabel',v);
      const card=q('.pc-main > article.prc, .pc-main > section.tp, .pc-main > section.ettp', v);
      const h2=card?q('h2, .et-judge', card):null;
      const R=e=>{if(!e)return null; const b=e.getBoundingClientRect(); return {x:+b.x.toFixed(1), y:+b.y.toFixed(1), w:+b.width.toFixed(1), h:+b.height.toFixed(1)}};
      const cs=e=>e?getComputedStyle(e):null;
      return {tabhBottom: tabh?+tabh.getBoundingClientRect().bottom.toFixed(1):null, toc:R(toc),
        mlabel: ml?Object.assign({t:(ml.textContent||'').trim(), d:cs(ml).display}, R(ml)):null,
        card: card?{bg:cs(card).backgroundColor, bw:cs(card).borderTopWidth, bc:cs(card).borderTopColor, rad:cs(card).borderRadius}:null,
        h2: h2?R(h2):null, titleOffset: (card&&h2)?+(h2.getBoundingClientRect().left-card.getBoundingClientRect().left).toFixed(1):null,
        hscroll: document.documentElement.scrollWidth-innerWidth};
    }"""
    try:
        with sync_playwright() as p:
            kw = {}
            if _chrome: kw['executable_path'] = _chrome
            if _env.get('LD_LIBRARY_PATH'): kw['env'] = _env
            br = p.chromium.launch(**kw)
            ctx = br.new_context(viewport={'width': 1440, 'height': 900}, timezone_id='Asia/Seoul')
            pg = ctx.new_page(); perr = []
            pg.on('pageerror', lambda e: perr.append(str(e)))
            pg.route(lambda u: not u.startswith('http://127.0.0.1'), lambda r: r.abort())
            pg.goto(f'http://127.0.0.1:{_port}/index.html', wait_until='load', timeout=20000); pg.wait_for_timeout(1000)
            pg.evaluate("()=>{const s=document.getElementById('splash'); if(s) s.remove();}")
            pg.evaluate("()=>document.fonts.ready"); pg.wait_for_timeout(200)
            if not _pw:
                errs.append('PC 정렬 실측: EVERYTIME_TAB_PASSWORD 없음 — 잠금을 풀어 특별 보고·업무 참고 3단 위치를 확인할 수 없음')
            else:
                pg.click('#lock'); pg.wait_for_timeout(300); pg.fill('#lock-pw', _pw); pg.click('#lock-f button[type=submit]')
                pg.wait_for_function("()=>document.querySelector('#lock').getAttribute('aria-label')==='잠그기'", timeout=30000); pg.wait_for_timeout(400)
                tab = {}
                for k in ('press', 'special', 'everytime'):
                    pg.evaluate("(k)=>document.querySelector('nav button[data-tab='+k+']').click()", k); pg.wait_for_timeout(500)
                    tab[k] = pg.evaluate(_JS, k)
                gaps = {}; offs = {}; h2xs = {}
                for k in ('press', 'special', 'everytime'):
                    t = tab.get(k) or {}
                    tb = t.get('tabhBottom'); toc = t.get('toc') or {}; ml = t.get('mlabel') or {}
                    if tb is None or toc.get('y') is None:
                        errs.append(f'PC 정렬 실측: {k} 탭 3단 칸(.pc-toc) 위치를 읽지 못함')
                        continue
                    gap = round(toc['y'] - tb, 1); gaps[k] = gap
                    if abs(gap - 20) > 0.6:
                        errs.append(f'PC 정렬 실측: {k} 탭 3단 시작이 탭 머리 아래 {gap}px(기대 20px) — .tabh margin-bottom 20px 확인')
                    if not ml or ml.get('d') == 'none' or not ml.get('t'):
                        errs.append(f'PC 정렬 실측: {k} 탭 가운데 칸 맨 위 이름표(.pc-mlabel)가 이름표 자리에 보이지 않음')
                    elif abs(ml['y'] - toc['y']) > 0.6:
                        errs.append(f"PC 정렬 실측: {k} 탭 이름표(.pc-mlabel) y={ml['y']}가 3단 시작 y={toc['y']}와 다름 — 이름표가 가운데 칸 맨 위에 있어야 한다")
                    off = t.get('titleOffset'); offs[k] = off
                    if off is None:
                        errs.append(f'PC 정렬 실측: {k} 탭 가운데 첫 카드와 제목을 찾지 못함'); continue
                    if abs(off - 21) > 0.6:
                        errs.append(f'PC 정렬 실측: {k} 탭 카드 제목 시작이 카드 왼쪽 + {off}px(기대 21px = 1px 테두리 + 20px 안쪽 여백) — var(--card-pad) 20px 확인')
                    c = t.get('card') or {}
                    if c.get('bg') != 'rgb(255, 255, 255)' or c.get('bw') != '1px' or c.get('bc') != 'rgb(226, 228, 232)' or c.get('rad') != '12px':
                        errs.append(f"PC 정렬 실측: {k} 탭 카드 틀(흰 바탕·1px var(--card-line) #e2e4e8·12px 모서리)이 아님 — bg={c.get('bg')} border={c.get('bw')} {c.get('bc')} radius={c.get('rad')}")
                    if t.get('hscroll', 0) > 0:
                        errs.append(f"PC 정렬 실측: 1440px {k} 탭 가로 넘침 +{t.get('hscroll')}px")
                    if t.get('h2'): h2xs[k] = t['h2']['x']
                if len(gaps) == 3 and (max(gaps.values()) - min(gaps.values()) > 0.6):
                    errs.append(f'PC 정렬 실측: 세 탭 3단 시작 y값(탭 머리 아래 간격)이 다름 — {gaps} (모두 20px이어야 함)')
                ys = {k: (tab.get(k) or {}).get('toc', {}).get('y') for k in ('press', 'special', 'everytime')}
                if all(v is not None for v in ys.values()) and (max(ys.values()) - min(ys.values()) > 0.6):
                    errs.append(f'PC 정렬 실측: 세 탭 3단 시작 y값이 절대값으로 다름 — {ys} (탭 머리 제목 줄 .thid 높이를 같게 맞춰야 함)')
                if len(offs) == 3 and len(set(offs.values())) > 1:
                    errs.append(f'PC 정렬 실측: 세 탭 카드 제목 시작 x 오프셋이 다름 — {offs} (카드 왼쪽 + 20px 동일)')
                if len(h2xs) == 3 and len(set(h2xs.values())) > 1:
                    errs.append(f'PC 정렬 실측: 세 탭 카드 제목 시작 x값이 다름 — {h2xs} (가운데 칸 카드 제목 시작 x가 같아야 함)')
                if perr:
                    errs.append(f'PC 정렬 실측: 1440px 화면 오류 {perr[:2]}')
            ctx.close(); br.close()
    except Exception as exc:  # noqa: BLE001
        errs.append(f'PC 정렬 실측 실행 오류: {exc}')
    finally:
        try: _srv.shutdown()
        except Exception: pass
    return errs
