# -*- coding: utf-8 -*-
"""33장 캠퍼스(죽전·천안) — 분리·테마·전환 — 장별 검사 파일(2026-12-25 4차 최적화).

common.py 의 이름 공간에서 실행됩니다(공통 함수·자료 읽기는 common.py).
구획(# @@SEG)은 원래 실행 순서를 지키기 위한 것이며 common.SEGMENT_ORDER 가 차례로 실행합니다.
실행 입구: check_data.py(자료 검사) · check_full.py(자료+화면·코드).
"""

# @@SEG 1


def _cheonan_navy_bg_check():
    """2026-12-25 천안 남색 바탕 금지 — ?c=cheonan 잠금 전(3탭)·잠금 후(5탭) 모든 요소의 computed backgroundColor에 남색 계열 0건 실측."""
    errs = []
    try:
        import functools, http.server, socketserver, threading
        from playwright.sync_api import sync_playwright
    except Exception as exc:  # noqa: BLE001
        return [f'천안 남색 바탕 검사: Playwright를 불러오지 못함 — {exc}']
    chrome = '/workspace/.pw-browsers/chromium-1259/chrome-linux64/chrome'
    ldp = '/workspace/deps/root/usr/lib/x86_64-linux-gnu'
    if not os.path.exists(chrome):
        return ['천안 남색 바탕 검사: Chromium 실행 파일 없음 — ' + chrome]

    class _Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    try:
        srv = socketserver.TCPServer(('127.0.0.1', 0), functools.partial(_Q, directory=HERE))
    except Exception as exc:  # noqa: BLE001
        return [f'천안 남색 바탕 검사: 로컬 서버를 열지 못함 — {exc}']
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f'http://127.0.0.1:{srv.server_address[1]}/index.html'
    pw = os.environ.get('EVERYTIME_TAB_PASSWORD', '')
    audit = """()=>{
      const parse=c=>{const m=/rgba?\\(([^)]+)\\)/.exec(c||'');if(!m)return null;const a=m[1].split(',').map(x=>parseFloat(x));return {r:a[0],g:a[1],b:a[2],a:a.length>3?a[3]:1}};
      const isNavy=bg=>bg&&bg.a>0.05&&bg.b>bg.g+3&&((bg.b-bg.r>=30&&bg.b>=bg.g+6)||(bg.b-bg.r>=8&&Math.max(bg.r,bg.g,bg.b)>=180));
      const out=[];
      for(const el of document.querySelectorAll('body *')){
        const cs=getComputedStyle(el);const bg=parse(cs.backgroundColor);
        if(isNavy(bg)) out.push([el.tagName,String(el.className&&el.className.baseVal!==undefined?el.className.baseVal:el.className).slice(0,28),cs.backgroundColor,(el.innerText||'').trim().slice(0,20)]);
      }
      for(const el of document.querySelectorAll('#csw, #csw *')){
        for(const ps of ['::before','::after']){
          const cs=getComputedStyle(el,ps);if(!cs||cs.content==='none'||cs.content==='')continue;
          const bg=parse(cs.backgroundColor);
          if(isNavy(bg)) out.push([el.tagName,(String(el.className||'')+ps).slice(0,28),cs.backgroundColor,(el.innerText||'').trim().slice(0,20)]);
        }
      }
      return out;
    }"""

    def _scan(pg, state, tabs):
        found = 0
        for t in tabs:
            try:
                pg.click(f'nav button[data-tab="{t}"]')
                pg.wait_for_timeout(320)
            except Exception:  # noqa: BLE001
                pass
            for row in pg.evaluate(audit):
                found += 1
                if found <= 8:
                    errs.append(f'천안 남색 바탕 금지({state}·{t} 탭): {row[0]}.{row[1]} backgroundColor {row[2]} — 샌드 골드 변수/색으로 바꿀 것("{(row[3] or "")[:16]}")')
        if found > 8:
            errs.append(f'천안 남색 바탕 금지({state}): 남색 계열 바탕 모두 {found}건 — 위 목록부터 모두 고칠 것')

    env = dict(os.environ)
    env['LD_LIBRARY_PATH'] = ldp + ((':' + env['LD_LIBRARY_PATH']) if env.get('LD_LIBRARY_PATH') else '')
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=chrome, env=env)
        try:
            ctx = b.new_context(viewport={'width': 412, 'height': 844}, is_mobile=True, has_touch=True, timezone_id='Asia/Seoul')
            pg = ctx.new_page()
            pg.route('**/goatcounter.com/**', lambda r: r.abort())
            pg.goto(base + '?c=cheonan', wait_until='load')
            pg.wait_for_timeout(1100)
            pg.evaluate("()=>{const s=document.getElementById('splash');if(s)s.remove()}")
            _scan(pg, '잠금 전', ['feed', 'schedule', 'press'])
            ctx.close()
            if not pw:
                errs.append('천안 남색 바탕 검사: EVERYTIME_TAB_PASSWORD 환경변수 없음 — 잠금 후 다섯 탭 실측 불가')
            else:
                ctx = b.new_context(viewport={'width': 412, 'height': 844}, is_mobile=True, has_touch=True, timezone_id='Asia/Seoul')
                pg = ctx.new_page()
                pg.route('**/goatcounter.com/**', lambda r: r.abort())
                pg.goto(base, wait_until='load')
                pg.wait_for_timeout(1000)
                pg.evaluate("()=>{const s=document.getElementById('splash');if(s)s.remove()}")
                pg.click('#lock')
                pg.wait_for_timeout(450)
                pg.fill('#lock-pw', pw)
                pg.click('#lock-f button[type=submit]')
                pg.wait_for_function("()=>document.querySelector('#lock').classList.contains('on')", timeout=30000)
                pg.wait_for_timeout(700)
                pg.click('#csw button[data-c="cheonan"]')
                pg.wait_for_timeout(800)
                _scan(pg, '잠금 후', ['feed', 'schedule', 'press', 'special', 'everytime'])
                ctx.close()
        finally:
            b.close()
            srv.shutdown()
    return errs


def _campus_switch_scenarios():
    """2026-12-25 #14506 캠퍼스 전환 시나리오 A~E 실제 Playwright 구동 — 한 번 잠금 해제로 두 캠퍼스·탭 유지·새로고침 유지·잠그기·공개 방문자 요청 0건·진행선/전환 버튼 잠금."""
    errs = []
    try:
        import time as _t
        import functools, http.server, socketserver, threading
        from playwright.sync_api import sync_playwright
    except Exception as exc:  # noqa: BLE001
        return [f'캠퍼스 전환 시나리오 A~E: Playwright를 불러오지 못함 — {exc}']
    chrome = '/workspace/.pw-browsers/chromium-1259/chrome-linux64/chrome'
    ldp = '/workspace/deps/root/usr/lib/x86_64-linux-gnu'
    if not os.path.exists(chrome):
        return ['캠퍼스 전환 시나리오 A~E: Chromium 실행 파일 없음 — ' + chrome]
    if not _pw:
        return ['캠퍼스 전환 시나리오 A~E: EVERYTIME_TAB_PASSWORD 환경변수 없음 — 잠금 해제 시나리오를 실행할 수 없음']

    class _Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    class _QS(socketserver.TCPServer):
        allow_reuse_address = True
        def handle_error(self, request, client_address):
            pass   # 페이지를 먼저 닫아 끊긴 연결(BrokenPipe) 오류는 무시
    try:
        srv = _QS(('127.0.0.1', 0), functools.partial(_Q, directory=HERE))
    except Exception as exc:  # noqa: BLE001
        return [f'캠퍼스 전환 시나리오 A~E: 로컬 서버를 열지 못함 — {exc}']
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f'http://127.0.0.1:{srv.server_address[1]}/index.html'
    env = dict(os.environ)
    env['LD_LIBRARY_PATH'] = ldp + ((':' + env['LD_LIBRARY_PATH']) if env.get('LD_LIBRARY_PATH') else '')

    ST_JS = """()=>({
      url: location.href, campus: document.documentElement.getAttribute('data-campus'),
      lockOn: document.querySelector('#lock').classList.contains('on'),
      unlocked: document.body.classList.contains('unlocked'),
      tabs: [...document.querySelectorAll('nav button[data-tab]')].filter(b=>!b.hidden&&getComputedStyle(b).display!=='none').map(b=>b.dataset.tab),
      active: (document.querySelector('nav button[aria-current]')||{dataset:{}}).dataset.tab||null,
      vis: [...document.querySelectorAll('main > section')].filter(s=>!s.hidden).map(s=>s.id),
      dlg: document.querySelector('dialog[open]') ? (document.querySelector('dialog[open]').id||'dialog') : null,
      hasTaekhae: !!document.querySelector('#sp-taekhae'),
      hasSpjoint: !!document.querySelector('.spjoint'),
      spText: ((document.querySelector('#v-special')||{}).innerText||'').slice(0,400),
      etText: ((document.querySelector('#v-everytime')||{}).innerText||'').slice(0,200),
      toast: (document.querySelector('#csw-toast')||{}).innerText||'',
      toastHidden: (document.querySelector('#csw-toast')||{}).hidden,
      late: document.querySelectorAll('.late').length,
      bodyText: document.body.innerText,
      csw: [...document.querySelectorAll('#csw button[data-c]')].map(b=>({c:b.dataset.c,pressed:b.getAttribute('aria-pressed'),disabled:b.disabled,busy:b.getAttribute('aria-busy'),txt:b.textContent.trim()})),
      cswThumb: (()=>{const e=document.querySelector('#csw');if(!e)return null;const cs=getComputedStyle(e,'::before');return {bg:cs.backgroundColor,transform:cs.transform,dur:cs.transitionDuration}})(),
      cswDisabled: [...document.querySelectorAll('#csw button[data-c]')].length===2 && [...document.querySelectorAll('#csw button[data-c]')].every(b=>b.disabled),
      cswBusy: [...document.querySelectorAll('#csw button[data-c]')].map(b=>b.getAttribute('aria-busy')),
      progHidden: document.querySelector('#csw-prog') ? document.querySelector('#csw-prog').hidden : null,
      progBg: (()=>{const i=document.querySelector('#csw-prog i');return i?getComputedStyle(i).backgroundColor:null})(),
      rects: (()=>{const t=document.querySelector('#csw-toast').getBoundingClientRect(),b=document.querySelector('#csw').getBoundingClientRect();return {tTop:t.top,tBottom:t.bottom,tRight:t.right,bTop:b.top,bRight:b.right,bLeft:b.left,vw:innerWidth}})(),
      scrollY: window.scrollY,
      ss: Object.keys(sessionStorage).filter(k=>k.indexOf('dku.et.unlocked')===0)
    })"""
    FIVE = ['feed', 'schedule', 'press', 'special', 'everytime']

    def _chk(cod, msg):
        if not cod:
            errs.append(msg)

    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=chrome, env=env)
        try:
            # ── A~D: 한 창(세션)에서 이어서 ──
            ctx = b.new_context(viewport={'width': 412, 'height': 844}, is_mobile=True, has_touch=True, timezone_id='Asia/Seoul')
            pg = ctx.new_page()
            perrs = []
            pg.on('pageerror', lambda e: perrs.append(str(e)))
            pg.route('**/goatcounter.com/**', lambda r: r.abort())
            pg.goto(base, wait_until='load', timeout=60000)
            pg.wait_for_timeout(1100)
            pg.evaluate("()=>{const s=document.getElementById('splash');if(s)s.remove()}")
            pg.click('#lock'); pg.wait_for_timeout(450)
            pg.fill('#lock-pw', _pw); pg.click('#lock-f button[type=submit]')
            pg.wait_for_function("()=>document.querySelector('#lock').classList.contains('on')", timeout=30000)
            pg.wait_for_timeout(900)
            pg.click('nav button[data-tab="special"]'); pg.wait_for_timeout(800)
            # 시나리오 A: 죽전 잠금 해제 → 특별 보고 → 천안 전환(두 칸 토글의 '천안' 칸 클릭)
            pg.click('#csw button[data-c="cheonan"]')
            pg.wait_for_function("()=>location.search.includes('cheonan')", timeout=15000)
            pg.wait_for_timeout(280)
            s = pg.evaluate(ST_JS)
            _chk(s['campus'] == 'cheonan' and 'c=cheonan' in s['url'], f"시나리오 A: 천안 주소(?c=cheonan)로 바뀌지 않음 — {s['url']}")
            _chk(s['dlg'] is None, f"시나리오 A: 천안 전환 뒤 비밀번호 창이 열림 — {s['dlg']}")
            _chk(s['lockOn'] and s['unlocked'], '시나리오 A: 천안 전환 뒤 잠금 해제 상태가 아님 — 한 번 잠금 해제로 두 캠퍼스가 열려야 함')
            _chk(s['tabs'] == FIVE, f"시나리오 A: 천안 잠금 해제 메뉴가 5개가 아님 — {s['tabs']}")
            _chk(s['active'] == 'special' and s['vis'] == ['v-special'], f"시나리오 A: 보던 탭(특별 보고)을 유지하지 않음 — active={s['active']} vis={s['vis']} url={s['url']}")
            _chk(s['hasTaekhae'] and s['hasSpjoint'] and '단국대 학생총회 소집 추진' in s['spText'], f"시나리오 A: 천안 특별 보고(taekhae·양 캠퍼스 공동)가 그려지지 않음 — {s['spText'][:80]}")
            _chk(s['toast'] == '천안캠퍼스로 바뀌었습니다' and not s['toastHidden'], f"시나리오 A: 전환 안내 토스트가 보이지 않음 — '{s['toast']}' hidden={s['toastHidden']}")
            _chk([b['pressed'] for b in s['csw']] == ['false', 'true'], f"시나리오 A: 천안 전환 뒤 두 칸 aria-pressed가 맞지 않음 — {s['csw']}")
            _chk(s['cswThumb'] and s['cswThumb']['bg'] == 'rgb(166, 141, 94)', f"시나리오 A: 천안 화면 칠해진 칸이 샌드 골드(#a68d5e)가 아님 — {s['cswThumb']}")
            rc = s['rects']
            _chk(rc['tBottom'] <= rc['bTop'] + 1 and rc['bTop'] - rc['tBottom'] <= 24, f"시나리오 A: 전환 토스트가 전환 버튼 바로 위가 아님 — toast bottom {rc['tBottom']:.0f}, button top {rc['bTop']:.0f}")
            _chk(abs(rc['tRight'] - rc['bRight']) <= 2 and rc['tRight'] <= rc['vw'], f"시나리오 A: 전환 토스트가 전환 버튼 오른쪽에 맞춰져 있지 않음 — toast right {rc['tRight']:.0f}, button right {rc['bRight']:.0f}")
            _chk(s['scrollY'] == 0, f"시나리오 A: 전환 뒤 스크롤이 맨 위가 아님 — scrollY={s['scrollY']}")
            _chk(s['late'] == 0, f"시나리오 A: 천안 화면에 '업데이트 지연' 표시가 남아 있음({s['late']}곳)")
            _chk('규정 확인 필요 0건' not in s['bodyText'] and '규정 확인 0건' not in s['bodyText'], '시나리오 A: 천안 화면에 0건 표시(규정 확인 필요 0건 등)가 그려짐')
            # 3단계(2026-12-25): 천안 업무 참고 첫 수집 반영 — '모으는 중' 안내 상자 없이 사안 카드가 그려진다
            pg.click('nav button[data-tab="everytime"]'); pg.wait_for_timeout(450)
            e = pg.evaluate(ST_JS)
            _chk(e['active'] == 'everytime' and '에브리타임 동향' in e['etText'] and '천안캠퍼스 자료를 모으는 중입니다' not in e['etText'], f"시나리오 A: 천안 업무 참고 3단계 사안 화면이 아님 — {e['etText'][:80]}")
            _chk(e['late'] == 0 and '업데이트 지연' not in e['etText'], f"시나리오 A: 천안 업무 참고 탭에 업데이트 지연 표시가 붙음 — late={e['late']}")
            pg.click('nav button[data-tab="special"]'); pg.wait_for_timeout(500)

            # 시나리오 B: 천안에서 새로고침
            pg.reload(wait_until='load'); pg.wait_for_timeout(1200)
            pg.evaluate("()=>{const s=document.getElementById('splash');if(s)s.remove()}")
            s = pg.evaluate(ST_JS)
            _chk(s['campus'] == 'cheonan' and s['lockOn'] and s['unlocked'], '시나리오 B: 천안 새로고침 뒤 잠금 해제가 유지되지 않음')
            _chk(s['dlg'] is None, f"시나리오 B: 천안 새로고침 뒤 비밀번호 창이 뜸 — {s['dlg']}")
            _chk(s['tabs'] == FIVE, f"시나리오 B: 천안 새로고침 뒤 메뉴가 5개가 아님 — {s['tabs']}")
            _chk(s['active'] == 'special' and s['hasTaekhae'], f"시나리오 B: 천안 새로고침 뒤 특별 보고 화면이 복원되지 않음 — active={s['active']}")

            # 시나리오 C: 다시 죽전 전환 → 잠금 해제 유지·보던 탭(특별 보고) 유지
            pg.click('#csw button[data-c="jukjeon"]')
            pg.wait_for_function("()=>!location.search.includes('cheonan')", timeout=15000)
            pg.wait_for_timeout(900)
            s = pg.evaluate(ST_JS)
            _chk(s['campus'] == 'jukjeon' and s['lockOn'] and s['unlocked'], '시나리오 C: 죽전으로 되돌아온 뒤 잠금 해제가 유지되지 않음')
            _chk(s['dlg'] is None, f"시나리오 C: 죽전 전환 뒤 비밀번호 창이 뜸 — {s['dlg']}")
            _chk(s['tabs'] == FIVE, f"시나리오 C: 죽전 전환 뒤 메뉴가 5개가 아님 — {s['tabs']}")
            _chk(s['active'] == 'special' and s['vis'] == ['v-special'] and s['hasTaekhae'], f"시나리오 C: 전환 뒤 보던 탭(특별 보고)이 유지되지 않음 — active={s['active']} vis={s['vis']}")
            _chk(s['toast'] == '죽전캠퍼스로 바뀌었습니다', f"시나리오 C: 죽전 전환 토스트 문구가 다름 — '{s['toast']}'")
            _chk([b['pressed'] for b in s['csw']] == ['true', 'false'] and s['cswThumb'] and s['cswThumb']['bg'] == 'rgb(20, 40, 79)', f"시나리오 C: 죽전 전환 뒤 aria-pressed·칠해진 칸 색이 맞지 않음 — {s['csw']} {s['cswThumb']}")

            # 시나리오 D: 잠그기 → 두 캠퍼스 모두 잠김(천안 전환해도 잠김, 업무용 탭 없음)
            pg.click('#lock'); pg.wait_for_timeout(700)
            s = pg.evaluate(ST_JS)
            _chk((not s['lockOn']) and (not s['unlocked']) and s['tabs'] == ['feed', 'schedule', 'press'], f"시나리오 D: 잠그기 직후 죽전이 잠긴 3탭 상태가 아님 — {s['tabs']}")
            _chk(not any(k.endswith('.cheonan') for k in s['ss']) and not any(k.endswith('.jukjeon') for k in s['ss']), f"시나리오 D: 잠그기 뒤 캠퍼스 세션 저장 키가 남아 있음 — {s['ss']}")
            pg.click('#csw button[data-c="cheonan"]')
            pg.wait_for_function("()=>location.search.includes('cheonan')", timeout=15000)
            pg.wait_for_timeout(900)
            s = pg.evaluate(ST_JS)
            _chk(s['campus'] == 'cheonan' and (not s['lockOn']) and (not s['unlocked']), '시나리오 D: 잠그기 뒤 천안으로 전환했는데 잠금이 풀려 있음')
            _chk(s['tabs'] == ['feed', 'schedule', 'press'], f"시나리오 D: 잠긴 천안에 업무용 탭이 보임 — {s['tabs']}")
            _chk(s['dlg'] is None and not s['hasTaekhae'] and s['vis'] == ['v-feed'], f"시나리오 D: 잠긴 천안에 특별 보고 내용이 남음 — vis={s['vis']} dlg={s['dlg']}")
            _chk(not perrs, f"시나리오 A~D: 페이지 오류 — {perrs[:2]}")
            ctx.close()

            # 시나리오 E: 잠긴 상태(새 창)에서 전환 → 공개 탭 3개만, 업무용 자료 내려받기 0건
            ctx = b.new_context(viewport={'width': 412, 'height': 844}, is_mobile=True, has_touch=True, timezone_id='Asia/Seoul')
            pg = ctx.new_page()
            reqs = []
            pg.on('request', lambda r: reqs.append(r.url.split('/')[-1].split('?')[0]))
            pg.route('**/goatcounter.com/**', lambda r: r.abort())
            pg.goto(base, wait_until='load', timeout=60000)
            pg.wait_for_timeout(1100)
            pg.evaluate("()=>{const s=document.getElementById('splash');if(s)s.remove()}")
            pg.click('#csw button[data-c="cheonan"]')
            pg.wait_for_function("()=>location.search.includes('cheonan')", timeout=15000)
            pg.wait_for_timeout(900)
            s = pg.evaluate(ST_JS)
            _chk(s['campus'] == 'cheonan' and s['tabs'] == ['feed', 'schedule', 'press'], f"시나리오 E: 잠긴 천안이 공개 3탭만 보이는 상태가 아님 — {s['tabs']}")
            _chk(not s['lockOn'] and not s['hasTaekhae'], '시나리오 E: 잠긴 공개 방문자에게 업무용 내용이 보임')
            staff_reqs = [u for u in reqs if u.startswith('staff-') and (u.endswith('.json') or u.endswith('.js'))]
            _chk(s['dlg'] is None, f"시나리오 E: 잠긴 상태에서 전환했는데 비밀번호 창이 뜸 — {s['dlg']}")
            _chk(not staff_reqs, f"시나리오 E: 공개 방문자가 업무용 자료를 내려받음 — {staff_reqs}")
            _chk('data-cheonan.js' in reqs, f"시나리오 E: 천안 공개 자료(data-cheonan.js)를 불러오지 않음 — {reqs[:12]}")
            ctx.close()

            # 진행선·전환 버튼 잠금: 다른 캠퍼스 자료를 받는 동안(0.3초 이상) 머리말 아래 얇은 진행선·전환 버튼 disabled
            ctx = b.new_context(viewport={'width': 412, 'height': 844}, is_mobile=True, has_touch=True, timezone_id='Asia/Seoul')
            pg = ctx.new_page()
            pg.route('**/goatcounter.com/**', lambda r: r.abort())
            held = []
            def _hold(route):
                held.append(route)   # 응답을 붙잡아 다른 캠퍼스 자료를 받는 중 상태를 만든다
            pg.route('**/data-cheonan.js*', _hold)
            pg.goto(base, wait_until='load', timeout=60000)
            pg.wait_for_timeout(1100)
            pg.evaluate("()=>{const s=document.getElementById('splash');if(s)s.remove()}")
            pg.click('#csw button[data-c="cheonan"]')
            pg.wait_for_timeout(180)
            s0 = pg.evaluate(ST_JS)
            _chk(s0['cswDisabled'] is True, '진행선: 자료를 받는 동안 두 칸 버튼이 disabled가 아님')
            _chk(s0['cswBusy'] == ['true', 'true'], f"진행선: 자료를 받는 동안 두 칸 aria-busy=true가 아님 — {s0['cswBusy']}")
            _chk(s0['progHidden'] is True, '진행선: 0.3초가 지나기 전에 진행선이 보임')
            pg.wait_for_timeout(520)
            s1 = pg.evaluate(ST_JS)
            _chk(s1['progHidden'] is False, '진행선: 다른 캠퍼스 자료를 받는 중(0.3초 이상)인데 진행선(#csw-prog)이 보이지 않음')
            _chk(s1['cswDisabled'] is True, '진행선: 진행선이 떠 있는 동안 두 칸 버튼이 disabled가 아님')
            _chk(s1['cswBusy'] == ['true', 'true'], f"진행선: 전환 중 두 칸 aria-busy=true가 아님 — {s1['cswBusy']}")
            if s1['progBg'] and s1['campus'] == 'cheonan':
                m_bg = re.match(r'rgba?\(([^)]+)\)', s1['progBg'])
                if m_bg:
                    a_ = [float(x) for x in m_bg.group(1).split(',')]
                    if len(a_) >= 3 and a_[2] > a_[1] + 3 and a_[2] - a_[0] >= 30:
                        errs.append(f"진행선: 천안 테마에서 진행선 색이 남색 계열({s1['progBg']}) — var(--panel-ink) 등 테마 변수를 쓸 것")
            _t0 = _t.time()
            while not held and _t.time() - _t0 < 5:
                pg.wait_for_timeout(60)
            for r_ in held:
                try:
                    r_.continue_()
                except Exception:  # noqa: BLE001
                    pass
            pg.wait_for_function("()=>location.search.includes('cheonan')", timeout=15000)
            pg.wait_for_timeout(500)
            s2 = pg.evaluate(ST_JS)
            _chk(s2['progHidden'] is True and s2['cswDisabled'] is False and s2['cswBusy'] == [None, None], f"진행선: 전환이 끝난 뒤 진행선·두 칸 잠금이 풀리지 않음 — hidden={s2['progHidden']} disabled={s2['cswDisabled']} busy={s2['cswBusy']}")
            ctx.close()
        finally:
            b.close()
            srv.shutdown()
    return errs


def _csw_toggle_check():
    """2026-12-25 #14938 캠퍼스 전환 두 칸 미니 토글 — 모양·색·44px 누르는 영역·현재 칸 클릭 무동작·0.2초 슬라이드·움직임 줄이기·aria-pressed·스크롤/대화상자 숨김·잠금 해제 상태 동일 모양 실측."""
    errs = []
    try:
        import functools, http.server, socketserver, threading
        from playwright.sync_api import sync_playwright
    except Exception as exc:  # noqa: BLE001
        return [f'캠퍼스 토글: Playwright를 불러오지 못함 — {exc}']
    chrome = '/workspace/.pw-browsers/chromium-1259/chrome-linux64/chrome'
    ldp = '/workspace/deps/root/usr/lib/x86_64-linux-gnu'
    if not os.path.exists(chrome):
        return ['캠퍼스 토글: Chromium 실행 파일 없음 — ' + chrome]

    class _Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    class _QS(socketserver.TCPServer):
        allow_reuse_address = True
        def handle_error(self, request, client_address):
            pass
    try:
        srv = _QS(('127.0.0.1', 0), functools.partial(_Q, directory=HERE))
    except Exception as exc:  # noqa: BLE001
        return [f'캠퍼스 토글: 로컬 서버를 열지 못함 — {exc}']
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f'http://127.0.0.1:{srv.server_address[1]}/index.html'
    env = dict(os.environ)
    env['LD_LIBRARY_PATH'] = ldp + ((':' + env['LD_LIBRARY_PATH']) if env.get('LD_LIBRARY_PATH') else '')

    TOG_JS = """()=>{
      const w=document.getElementById('csw');if(!w)return null;
      const cs=getComputedStyle(w);const ps=getComputedStyle(w,'::before');
      const bs=[...w.querySelectorAll('button[data-c]')];
      const r=e=>{const b=e.getBoundingClientRect();return {left:b.left,top:b.top,right:b.right,bottom:b.bottom,w:Math.round(b.width),h:Math.round(b.height)}};
      const hit=bs.map(b=>{const q=b.getBoundingClientRect();const x=q.left+q.width/2;
        return {up:document.elementFromPoint(x,q.top-4)===b,down:document.elementFromPoint(x,q.bottom+4)===b};});
      const rx=r(w);
      return {
        campus: document.documentElement.getAttribute('data-campus')||'jukjeon',
        ready: document.documentElement.classList.contains('csw-ready'),
        off: w.classList.contains('csw-off'), ariaHidden: w.getAttribute('aria-hidden'),
        box: {w:rx.w,h:rx.h,right:innerWidth-rx.right,bottom:innerHeight-rx.bottom},
        bg: cs.backgroundColor, border: cs.borderTopWidth+' '+cs.borderTopStyle+' '+cs.borderTopColor,
        radius: cs.borderTopLeftRadius, pad: cs.paddingTop+' '+cs.paddingLeft, gap: cs.columnGap, shadow: cs.boxShadow,
        thumb: {bg: ps.backgroundColor, transform: ps.transform, dur: ps.transitionDuration, w: ps.width, left: ps.left, top: ps.top, bottom: ps.bottom},
        btns: bs.map(b=>{const c=getComputedStyle(b);const q=b.getBoundingClientRect();
          return {c:b.dataset.c, pressed:b.getAttribute('aria-pressed'), disabled:b.disabled, busy:b.getAttribute('aria-busy'),
            txt:b.textContent.trim(), h:Math.round(q.height), w:Math.round(q.width), bg:c.backgroundColor, color:c.color,
            fs:c.fontSize, fw:c.fontWeight, pad:c.paddingLeft+' '+c.paddingRight, radius:c.borderTopLeftRadius, tabIndex:b.tabIndex};}),
        hit,
        active: document.activeElement && document.activeElement.dataset ? document.activeElement.dataset.c || null : null
      };
    }"""

    def _chk(cod, msg):
        if not cod:
            errs.append(msg)

    def _txe(tr):
        """matrix(a,b,c,d,tx,ty)에서 tx(px)를 꺼낸다 — none이면 0."""
        m = re.match(r'matrix\(([^)]*)\)', tr or '')
        if not m:
            return 0.0
        try:
            return float(m.group(1).split(',')[4])
        except Exception:  # noqa: BLE001
            return 0.0

    def _dur_ok(dur, want='0.2s'):
        return all(x.strip() == want for x in str(dur or '').split(','))

    def _shape(t, where, unlocked=False):
        """두 칸 토글 모양·색 기준 — 잠금 전·후 같은 모양(머리말 색과 무관)."""
        if not t:
            errs.append(f'캠퍼스 토글({where}): #csw 없음')
            return
        b = t['box']
        _chk(len(t['btns']) == 2 and [x['c'] for x in t['btns']] == ['jukjeon', 'cheonan'], f"캠퍼스 토글({where}): #csw 안 버튼 2개(data-c jukjeon·cheonan)가 아님 — {[x['c'] for x in t['btns']]}")
        _chk(t['bg'] == 'rgb(255, 255, 255)', f"캠퍼스 토글({where}): 바깥 틀 바탕이 흰색이 아님 — {t['bg']}")
        _chk(t['border'] == '1px solid rgb(214, 217, 223)', f"캠퍼스 토글({where}): 바깥 틀 테두리가 1px solid #d6d9df가 아님 — {t['border']}")
        _chk(t['radius'] == '999px', f"캠퍼스 토글({where}): 바깥 틀 둥글기가 999px가 아님 — {t['radius']}")
        _chk(t['pad'] == '4px 4px', f"캠퍼스 토글({where}): 바깥 틀 안쪽 여백이 4px이 아님 — {t['pad']}")
        _chk(t['gap'] == '2px', f"캠퍼스 토글({where}): 칸 사이 간격이 2px가 아님 — {t['gap']}")
        _chk('rgba(0, 0, 0, 0.15) 0px 4px 14px' in t['shadow'], f"캠퍼스 토글({where}): 그림자가 0 4px 14px rgba(0,0,0,.15)가 아님 — {t['shadow']}")
        _chk(b['h'] >= 42, f"캠퍼스 토글({where}): 바깥 틀 포함 높이가 42px 미만 — {b['h']}px")
        _chk(b['h'] == 44, f"캠퍼스 토글({where}): 바깥 틀 높이가 44px(34+4*2+border 2)가 아님 — {b['h']}px")
        for i, x in enumerate(t['btns']):
            _chk(x['h'] == 34, f"캠퍼스 토글({where}): {x['c']} 칸 높이가 34px가 아님 — {x['h']}px")
            _chk(x['w'] >= 44, f"캠퍼스 토글({where}): {x['c']} 칸 너비가 44px 미만 — {x['w']}px")
            _chk(x['fs'] == '14px' and x['fw'] == '600', f"캠퍼스 토글({where}): {x['c']} 칸 글자가 14px·600이 아님 — {x['fs']}·{x['fw']}")
            _chk(x['pad'] == '14px 14px', f"캠퍼스 토글({where}): {x['c']} 칸 좌우 여백이 14px가 아님 — {x['pad']}")
            _chk(x['radius'] == '999px', f"캠퍼스 토글({where}): {x['c']} 칸 둥글기가 999px가 아님 — {x['radius']}")
            _chk(x['bg'] == 'rgba(0, 0, 0, 0)', f"캠퍼스 토글({where}): {x['c']} 칸 자체 바탕이 투명(바깥 틀 흰색)이 아님 — {x['bg']}")
            _chk(t['hit'][i]['up'] and t['hit'][i]['down'], f"캠퍼스 토글({where}): {x['c']} 칸 ::after 누르는 영역이 세로 44px(위·아래 ±5px)까지 닿지 않음 — {t['hit'][i]}")
        _chk(t['btns'][0]['txt'] == '죽전' and t['btns'][1]['txt'] == '천안', f"캠퍼스 토글({where}): 칸 글자가 죽전·천안이 아님 — {[x['txt'] for x in t['btns']]}")
        if t['campus'] == 'jukjeon':
            _chk([x['pressed'] for x in t['btns']] == ['true', 'false'], f"캠퍼스 토글({where}): 죽전 화면 aria-pressed가 [true,false]가 아님 — {[x['pressed'] for x in t['btns']]}")
            _chk(t['thumb']['bg'] == 'rgb(20, 40, 79)', f"캠퍼스 토글({where}): 죽전 화면 칠해진 칸 바탕이 남색 #14284f가 아님 — {t['thumb']['bg']}")
            _chk(t['btns'][0]['color'] == 'rgb(255, 255, 255)', f"캠퍼스 토글({where}): 죽전 화면 [죽전] 글자가 흰색이 아님 — {t['btns'][0]['color']}")
            _chk(t['btns'][1]['color'] == 'rgb(122, 100, 64)', f"캠퍼스 토글({where}): 죽전 화면 [천안] 글자가 #7a6440이 아님 — {t['btns'][1]['color']}")
            _chk(t['thumb']['transform'] in ('none', 'matrix(1, 0, 0, 1, 0, 0)'), f"캠퍼스 토글({where}): 죽전 화면 thumb가 왼쪽 칸에 있지 않음 — {t['thumb']['transform']}")
        else:
            _chk([x['pressed'] for x in t['btns']] == ['false', 'true'], f"캠퍼스 토글({where}): 천안 화면 aria-pressed가 [false,true]가 아님 — {[x['pressed'] for x in t['btns']]}")
            _chk(t['thumb']['bg'] == 'rgb(166, 141, 94)', f"캠퍼스 토글({where}): 천안 화면 칠해진 칸 바탕이 샌드 골드 #a68d5e가 아님 — {t['thumb']['bg']}")
            _chk(t['btns'][1]['color'] == 'rgb(255, 255, 255)', f"캠퍼스 토글({where}): 천안 화면 [천안] 글자가 흰색이 아님 — {t['btns'][1]['color']}")
            _chk(t['btns'][0]['color'] == 'rgb(20, 40, 79)', f"캠퍼스 토글({where}): 천안 화면 [죽전] 글자가 #14284f가 아님 — {t['btns'][0]['color']}")
            _chk(_txe(t['thumb']['transform']) > 0, f"캠퍼스 토글({where}): 천안 화면 thumb가 오른쪽 칸으로 이동하지 않음 — {t['thumb']['transform']}")

    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=chrome, env=env)
        try:
            # ── 휴대폰 412px: 잠금 전 두 칸 토글 ──
            ctx = b.new_context(viewport={'width': 412, 'height': 844}, is_mobile=True, has_touch=True, timezone_id='Asia/Seoul')
            pg = ctx.new_page()
            reqs = []
            pg.on('request', lambda r: reqs.append(r.url.split('/')[-1].split('?')[0]))
            pg.route('**/goatcounter.com/**', lambda r: r.abort())
            pg.goto(base, wait_until='load', timeout=60000)
            pg.wait_for_timeout(1100)
            pg.evaluate("()=>{const s=document.getElementById('splash');if(s)s.remove()}")
            pg.evaluate("()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))")
            t = pg.evaluate(TOG_JS)
            _shape(t, '412 잠금 전 죽전')
            _chk(t['box']['right'] == 16 and t['box']['bottom'] == 20, f"캠퍼스 토글(412): 위치가 오른쪽 16px·아래 20px가 아님 — right {t['box']['right']} bottom {t['box']['bottom']}")
            _chk(_dur_ok(t['thumb']['dur']), f"캠퍼스 토글(412): 칠해진 칸 이동 시간이 0.2s가 아님 — {t['thumb']['dur']}")

            # 지금 캠퍼스 칸([죽전]) 클릭 → 아무것도 하지 않음
            before = pg.url
            pg.click('#csw button[data-c="jukjeon"]')
            pg.wait_for_timeout(500)
            t2 = pg.evaluate(TOG_JS)
            _chk(pg.url == before and t2['campus'] == 'jukjeon' and 'data-cheonan.js' not in reqs, f"캠퍼스 토글: 지금 캠퍼스 칸([죽전]) 클릭에 반응함 — url={pg.url} campus={t2['campus']}")
            _chk(t2['off'] is False, '캠퍼스 토글: 현재 칸 클릭 뒤 토글이 숨겨짐')
            toast_hidden = pg.evaluate("()=>document.querySelector('#csw-toast').hidden")
            _chk(toast_hidden is True, '캠퍼스 토글: 지금 캠퍼스 칸 클릭에 토스트가 뜸')

            # 반대 칸([천안]) 클릭 → 전환: 0.2초 슬라이드 표본
            pg.click('#csw button[data-c="cheonan"]')
            samples = pg.evaluate("""()=>new Promise(res=>{
              const w=document.getElementById('csw');const grab=()=>getComputedStyle(w,'::before').transform;
              const out={before:grab(),s:[]};
              const mo=new MutationObserver(()=>{
                if(document.documentElement.getAttribute('data-campus')==='cheonan'){
                  mo.disconnect();
                  out.at0=grab();
                  [30,70,130,320].forEach(ms=>setTimeout(()=>out.s.push([ms,grab(),getComputedStyle(w,'::before').transitionDuration]),ms));
                  setTimeout(()=>res(out),380);
                }
              });
              mo.observe(document.documentElement,{attributes:true,attributeFilter:['data-campus']});
              setTimeout(()=>{mo.disconnect();res(out)},6000);
            })""")
            _chk(samples.get('at0') is not None, f"캠퍼스 토글: [천안] 칸 클릭으로 data-campus가 천안으로 바뀌지 않음 — {samples}")
            if samples.get('at0') is not None:
                final_tx = None
                for ms, tr, dur in samples['s']:
                    if ms == 320:
                        final_tx = tr
                _chk(final_tx and final_tx != samples.get('before') and final_tx != 'none', f"캠퍼스 토글: 전환 뒤 thumb가 옆 칸으로 이동하지 않음 — before {samples.get('before')} → {final_tx}")
                mid = [tr for ms, tr, dur in samples['s'] if ms in (30, 70, 130)]
                _chk(any(tr not in ('none', samples.get('before'), final_tx) for tr in mid), f"캠퍼스 토글: 0.2초 슬라이드 중간값이 보이지 않음(즉시 이동) — at0 {samples.get('at0')} mid {mid} final {final_tx}")
                _chk(any(_dur_ok(dur) for ms, tr, dur in samples['s']), f"캠퍼스 토글: thumb transition-duration이 0.2s가 아님 — {[d for _,_,d in samples['s']]}")
            pg.wait_for_timeout(400)
            t = pg.evaluate(TOG_JS)
            _shape(t, '412 잠금 전 천안')
            _chk(_dur_ok(t['thumb']['dur']), f"캠퍼스 토글(412 천안): 이동 시간이 0.2s가 아님 — {t['thumb']['dur']}")

            # 아래로 스크롤 → 숨김, 멈추면 다시 보임
            pg.evaluate("()=>window.scrollTo(0,700)")
            pg.wait_for_timeout(250)
            th = pg.evaluate(TOG_JS)
            _chk(th['off'] is True and th['ariaHidden'] == 'true', f"캠퍼스 토글: 아래로 스크롤했는데 숨겨지지 않음 — off={th['off']} ariaHidden={th['ariaHidden']}")
            _chk(all(x['tabIndex'] == -1 for x in th['btns']), f"캠퍼스 토글: 숨김 상태에서 두 칸 탭 순서가 남음 — {[x['tabIndex'] for x in th['btns']]}")
            pg.wait_for_timeout(800)
            ts = pg.evaluate(TOG_JS)
            _chk(ts['off'] is False and ts['ariaHidden'] == 'false', f"캠퍼스 토글: 스크롤을 멈췄는데 다시 보이지 않음 — off={ts['off']}")
            # 창(이용 안내 대화상자)이 열려 있으면 숨김
            pg.evaluate("()=>window.scrollTo(0,0)")
            pg.wait_for_timeout(120)
            pg.click('button[data-about]')
            pg.wait_for_timeout(250)
            td = pg.evaluate(TOG_JS)
            _chk(td['off'] is True, '캠퍼스 토글: 이용 안내 창이 열려 있는데 숨겨지지 않음')
            pg.click('#ax')
            pg.wait_for_timeout(300)
            td2 = pg.evaluate(TOG_JS)
            _chk(td2['off'] is False, '캠퍼스 토글: 창을 닫았는데 다시 보이지 않음')

            # 키보드 초점(:focus-visible) — Tab으로 토글 칸에 초점이 가면 테두리(outline)가 보임
            pg.evaluate("()=>{document.querySelector('#csw button[data-c=\"cheonan\"]').focus()}")
            pg.keyboard.press('Shift+Tab')
            pg.wait_for_timeout(80)
            fo = pg.evaluate("()=>{const a=document.activeElement;const c=getComputedStyle(a);return {c:a.dataset?a.dataset.c:null,ow:c.outlineWidth,os:c.outlineStyle,oc:c.outlineColor}}")
            _chk(fo['c'] in ('jukjeon', 'cheonan'), f"캠퍼스 토글: 키보드 초점이 두 칸 버튼으로 가지 않음 — {fo}")
            ctx.close()

            # ── 휴대폰 412px: 잠금 해제 상태도 같은 모양 ──
            if not _pw:
                errs.append('캠퍼스 토글: EVERYTIME_TAB_PASSWORD 환경변수 없음 — 잠금 해제 상태 실측 불가')
            else:
                ctx = b.new_context(viewport={'width': 412, 'height': 844}, is_mobile=True, has_touch=True, timezone_id='Asia/Seoul')
                pg = ctx.new_page()
                pg.route('**/goatcounter.com/**', lambda r: r.abort())
                pg.goto(base, wait_until='load', timeout=60000)
                pg.wait_for_timeout(1000)
                pg.evaluate("()=>{const s=document.getElementById('splash');if(s)s.remove()}")
                pg.click('#lock'); pg.wait_for_timeout(450)
                pg.fill('#lock-pw', _pw); pg.click('#lock-f button[type=submit]')
                pg.wait_for_function("()=>document.querySelector('#lock').classList.contains('on')", timeout=30000)
                pg.wait_for_timeout(700)
                pg.evaluate("()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))")
                tu = pg.evaluate(TOG_JS)
                _chk(pg.evaluate("()=>document.body.classList.contains('unlocked')"), '캠퍼스 토글: 잠금 해제 상태 확인 실패(body.unlocked 아님)')
                _shape(tu, '412 잠금 해제(업무용) 죽전', unlocked=True)
                pg.click('#csw button[data-c="cheonan"]')
                pg.wait_for_function("()=>location.search.includes('cheonan')", timeout=15000)
                pg.wait_for_timeout(500)
                tc = pg.evaluate(TOG_JS)
                _shape(tc, '412 잠금 해제(업무용) 천안', unlocked=True)
                _chk(pg.evaluate("()=>document.body.classList.contains('unlocked')"), '캠퍼스 토글: 천안 전환 뒤 잠금 해제가 유지되지 않음')
                ctx.close()

            # ── PC 1440px ──
            ctx = b.new_context(viewport={'width': 1440, 'height': 900}, timezone_id='Asia/Seoul')
            pg = ctx.new_page()
            pg.route('**/goatcounter.com/**', lambda r: r.abort())
            pg.goto(base, wait_until='load', timeout=60000)
            pg.wait_for_timeout(1100)
            pg.evaluate("()=>{const s=document.getElementById('splash');if(s)s.remove()}")
            pg.evaluate("()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))")
            tp = pg.evaluate(TOG_JS)
            _shape(tp, '1440 죽전')
            _chk(tp['box']['right'] == 24 and tp['box']['bottom'] == 24, f"캠퍼스 토글(1440): 위치가 오른쪽 24px·아래 24px가 아님 — right {tp['box']['right']} bottom {tp['box']['bottom']}")
            ctx.close()

            # ── 움직임 줄이기(prefers-reduced-motion: reduce): 애니메이션 없이 즉시 이동 ──
            ctx = b.new_context(viewport={'width': 412, 'height': 844}, is_mobile=True, has_touch=True, timezone_id='Asia/Seoul', reduced_motion='reduce')
            pg = ctx.new_page()
            pg.route('**/goatcounter.com/**', lambda r: r.abort())
            pg.goto(base, wait_until='load', timeout=60000)
            pg.wait_for_timeout(1100)
            pg.evaluate("()=>{const s=document.getElementById('splash');if(s)s.remove()}")
            tr = pg.evaluate(TOG_JS)
            _chk(_dur_ok(tr['thumb']['dur'], '0s'), f"캠퍼스 토글(움직임 줄이기): transition-duration이 0s가 아님 — {tr['thumb']['dur']}")
            pg.click('#csw button[data-c="cheonan"]')
            rs = pg.evaluate("""()=>new Promise(res=>{
              const w=document.getElementById('csw');const grab=()=>getComputedStyle(w,'::before').transform;
              const mo=new MutationObserver(()=>{
                if(document.documentElement.getAttribute('data-campus')==='cheonan'){
                  mo.disconnect();const at0=grab();
                  requestAnimationFrame(()=>res({at0:at0,raf:grab(),dur:getComputedStyle(w,'::before').transitionDuration}));
                }
              });
              mo.observe(document.documentElement,{attributes:true,attributeFilter:['data-campus']});
              setTimeout(()=>{mo.disconnect();res(null)},6000);
            })""")
            _chk(rs and rs.get('at0') == rs.get('raf') and _dur_ok(rs.get('dur'), '0s'), f"캠퍼스 토글(움직임 줄이기): 전환 순간 이미 최종 위치가 아니거나 transition이 남음 — {rs}")
            if rs:
                _chk(_txe(rs.get('at0')) > 0, f"캠퍼스 토글(움직임 줄이기): thumb가 천안 칸이 아님 — {rs.get('at0')}")
            pg.wait_for_timeout(400)
            trem = pg.evaluate(TOG_JS)
            _chk(trem['campus'] == 'cheonan' and [x['pressed'] for x in trem['btns']] == ['false', 'true'], f"캠퍼스 토글(움직임 줄이기): 전환이 끝나지 않았거나 aria-pressed가 안 바뀜 — {trem['campus']} {[x['pressed'] for x in trem['btns']]}")
            ctx.close()
        finally:
            b.close()
            srv.shutdown()
    return errs


def _share_link_check():
    """2026-12-25 #15112 공유 링크 정리 — 공개 화면은 그 화면 주소, 잠긴 화면(특별 보고·업무 참고·#sp-사안·#et)은 첫 화면 주소 + 소개 문구 3줄, 새 창 비밀번호 창 미노출."""
    errs = []
    PROD = 'https://vfminbae-code.github.io/dku-student-briefing/'
    DESC = '단국대 죽전·천안 학생자치기구의 공식 인스타그램 소식과 행사 일정, 관련 언론 보도를 매일 한 화면에 정리해 보여 드립니다.'
    TOAST = '소개 문구와 링크를 복사했습니다.'
    INTRO0 = '[단국 학생자치 브리핑]'
    app_txt = open(os.path.join(HERE, 'app.js'), encoding='utf-8').read()
    for need, why in (
        ("SHARE_TITLE='단국 학생자치 브리핑'", '공유 제목 상수(단국 학생자치 브리핑)'),
        (f"SHARE_DESC='{DESC}'", '공유 소개 문구 상수'),
        (f"SHARE_BASE='{PROD}'", '공유 첫 화면 주소 상수(죽전 /)'),
        ("shareHome=()=>SHARE_BASE+(cheoC()?'?c=cheonan':'')", '캠퍼스별 첫 화면 주소(천안 ?c=cheonan)'),
        ("shareIntro=()=>`[${SHARE_TITLE}]\\n${SHARE_DESC}`", '소개 두 줄([단국 학생자치 브리핑] + 소개 문구)'),
        ("if(t=='special'||t=='everytime'||h=='et'||h.startsWith('sp-'))return shareHome();", '잠긴 화면(특별 보고·업무 참고·#sp-사안·#et)은 첫 화면 주소로'),
        ("navigator.share({title,text,url})", '휴대폰 공유창 title·text·url 분리'),
        (f"copy(text+'\\n'+url,'{TOAST}')", '복사 내용 3줄과 복사 알림 문구'),
    ):
        if need not in app_txt:
            errs.append(f'공유 링크: {why} 없음 — {need[:70]}')
    if '이 화면 링크를 복사했습니다' in app_txt:
        errs.append('공유 링크: 옛 복사 알림 문구("이 화면 링크를 복사했습니다")가 남아 있음 — 소개 문구와 링크를 함께 복사하고 알림은 "소개 문구와 링크를 복사했습니다."로 쓸 것')
    _sm = re.search(r"SHARE_TITLE=.{0,1800}?\$\('#cl'\)\.onclick=.{0,900}", app_txt, flags=re.S)
    if _sm and re.search(r'(?i)password|unlock|token|cookie|staff|localstorage|sessionstorage', _sm.group(0)):
        errs.append('공유 링크: 공유 코드에 비밀번호·잠금 관련 값이 들어감 — 링크·소개 문구에는 비밀번호·잠금 값을 넣지 말 것')

    try:
        import functools, http.server, socketserver, threading
        from playwright.sync_api import sync_playwright
    except Exception as exc:  # noqa: BLE001
        return errs + [f'공유 링크: Playwright를 불러오지 못함 — {exc}']
    chrome = '/workspace/.pw-browsers/chromium-1259/chrome-linux64/chrome'
    ldp = '/workspace/deps/root/usr/lib/x86_64-linux-gnu'
    if not os.path.exists(chrome):
        return errs + ['공유 링크: Chromium 실행 파일 없음 — ' + chrome]
    if not _pw:
        return errs + ['공유 링크: EVERYTIME_TAB_PASSWORD 환경변수 없음 — 잠금 해제 상태 검증 불가']

    class _Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    class _QS(socketserver.TCPServer):
        allow_reuse_address = True
        def handle_error(self, request, client_address):
            pass
    try:
        srv = _QS(('127.0.0.1', 0), functools.partial(_Q, directory=HERE))
    except Exception as exc:  # noqa: BLE001
        return errs + [f'공유 링크: 로컬 서버를 열지 못함 — {exc}']
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f'http://127.0.0.1:{srv.server_address[1]}/index.html'
    env = dict(os.environ)
    env['LD_LIBRARY_PATH'] = ldp + ((':' + env['LD_LIBRARY_PATH']) if env.get('LD_LIBRARY_PATH') else '')
    CLIP_STUB = "() => { window.__CLIP = null; try { Object.defineProperty(navigator, 'clipboard', {configurable: true, value: {writeText: async t => { window.__CLIP = String(t); }}}); } catch (e) {} }"
    targets = []

    def _share(pg):
        pg.evaluate("() => { window.__CLIP = null; const t = document.querySelector('#toast'); if (t) { t.hidden = true; t.textContent = ''; } document.querySelector('#cl').click(); }")
        pg.wait_for_function("() => window.__CLIP !== null", timeout=5000)
        pg.wait_for_timeout(60)
        return pg.evaluate("() => ({clip: window.__CLIP, toast: document.querySelector('#toast').textContent, hidden: document.querySelector('#toast').hidden})")

    def _chk(where, res, exp_url):
        clip = (res or {}).get('clip') or ''
        lines = clip.split('\n')
        if len(lines) != 3:
            errs.append(f'공유 링크({where}): 복사 내용이 3줄(소개 2줄+주소)이 아님 — {lines!r}')
            return
        if lines[0] != INTRO0:
            errs.append(f"공유 링크({where}): 복사 내용 첫 줄이 '{INTRO0}'가 아님 — {lines[0]!r}")
        if lines[1] != DESC:
            errs.append(f'공유 링크({where}): 복사 내용 둘째 줄 소개 문구가 다름 — {lines[1]!r}')
        if lines[2] != exp_url:
            errs.append(f'공유 링크({where}): 공유 주소가 다름 — {lines[2]!r} (기대 {exp_url!r})')
        if (res.get('toast') or '') != TOAST or res.get('hidden'):
            errs.append(f"공유 링크({where}): 복사 알림이 '{TOAST}'가 아님 — '{res.get('toast')}' hidden={res.get('hidden')}")
        low = clip.lower()
        for bad in ('비밀번호', '잠금', '업무 참고', '특별 보고', 'password', 'unlock'):
            if bad in low:
                errs.append(f'공유 링크({where}): 복사 내용에 잠금·업무용 관련 값("{bad}")이 들어감')
        if exp_url not in targets:
            targets.append(exp_url)

    def _unlock(pg):
        pg.click('#lock'); pg.wait_for_timeout(400)
        pg.fill('#lock-pw', _pw); pg.click('#lock-f button[type=submit]')
        pg.wait_for_function("()=>document.body.classList.contains('unlocked')", timeout=30000)
        pg.wait_for_timeout(900)
        if not pg.evaluate("()=>document.body.classList.contains('unlocked')"):
            errs.append('공유 링크: 잠금 해제 확인 실패 — 업무용 화면 공유 검증 불가')

    def _post_dialog(pg, campus_key):
        pg.click('nav button[data-tab="feed"]'); pg.wait_for_timeout(350)
        pg.click('#list button.p'); pg.wait_for_timeout(400)
        h = pg.evaluate("()=>location.hash")
        if not (pg.evaluate("()=>{const d=document.querySelector('#dlg');return !!(d&&d.open)}") and h.startswith('#p-')):
            errs.append(f'공유 링크({campus_key} 게시물 창): 게시물 창이 열리지 않음 — hash={h!r}')
        else:
            _chk(f'{campus_key} 게시물 창', _share(pg), base + ('?c=cheonan' if '천안' in campus_key else '') + h)
        pg.evaluate("()=>document.querySelector('#dx').click()"); pg.wait_for_timeout(300)

    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=chrome, env=env)
        try:
            # ── ① 잠긴 상태(공개 화면) — 죽전·천안 × 공개 3탭 + 게시물 창 ──
            ctx = b.new_context(viewport={'width': 1280, 'height': 900}, timezone_id='Asia/Seoul')
            pg = ctx.new_page()
            perrs = []
            pg.on('pageerror', lambda e: perrs.append(str(e)))
            pg.route('**/goatcounter.com/**', lambda r: r.abort())
            pg.goto(base, wait_until='load', timeout=60000)
            pg.wait_for_timeout(1300)
            pg.evaluate("()=>{const s=document.getElementById('splash');if(s)s.remove()}")
            pg.wait_for_selector('#list button.p', timeout=15000)
            pg.evaluate(CLIP_STUB)
            for tab in ('feed', 'schedule', 'press'):
                pg.click(f'nav button[data-tab="{tab}"]'); pg.wait_for_timeout(350)
                _chk(f'죽전 공개(잠김) {tab}', _share(pg), base + '#' + tab)
            _post_dialog(pg, '죽전 공개(잠김)')
            pg.click('#csw button[data-c="cheonan"]')
            pg.wait_for_function("()=>location.search.includes('cheonan')", timeout=15000)
            pg.wait_for_timeout(800)
            for tab in ('feed', 'schedule', 'press'):
                pg.click(f'nav button[data-tab="{tab}"]'); pg.wait_for_timeout(350)
                _chk(f'천안 공개(잠김) {tab}', _share(pg), base + '?c=cheonan#' + tab)
            _post_dialog(pg, '천안 공개(잠김)')

            # ── ② 잠금 해제(업무용) — 천안 5탭 + 사안 + 게시물, 죽전 5탭 + 사안 + #et + 게시물 ──
            _unlock(pg)
            for tab in ('feed', 'schedule', 'press', 'special', 'everytime'):
                pg.click(f'nav button[data-tab="{tab}"]')
                pg.wait_for_timeout(650 if tab in ('special', 'everytime') else 300)
                exp = PROD + '?c=cheonan' if tab in ('special', 'everytime') else base + '?c=cheonan#' + tab
                _chk(f'천안 업무용 {tab}', _share(pg), exp)
            ids = pg.evaluate("()=>[...document.querySelectorAll('#v-special section.tp[id^=\"sp-\"]')].map(e=>e.id)")
            if not ids:
                errs.append('공유 링크(천안 업무용 사안): 특별 보고 사안(#sp-…)이 없음 — 사안 공유 검증 불가')
            else:
                pg.evaluate("(id)=>{location.hash='#'+id}", ids[0]); pg.wait_for_timeout(500)
                _chk(f'천안 업무용 사안 #{ids[0]}', _share(pg), PROD + '?c=cheonan')
            _post_dialog(pg, '천안 업무용')
            pg.click('#csw button[data-c="jukjeon"]')
            pg.wait_for_function("()=>!location.search.includes('cheonan')", timeout=15000)
            pg.wait_for_timeout(900)
            for tab in ('feed', 'schedule', 'press', 'special', 'everytime'):
                pg.click(f'nav button[data-tab="{tab}"]')
                pg.wait_for_timeout(650 if tab in ('special', 'everytime') else 300)
                exp = PROD if tab in ('special', 'everytime') else base + '#' + tab
                _chk(f'죽전 업무용 {tab}', _share(pg), exp)
            ids = pg.evaluate("()=>[...document.querySelectorAll('#v-special section.tp[id^=\"sp-\"]')].map(e=>e.id)")
            if not ids:
                errs.append('공유 링크(죽전 업무용 사안): 특별 보고 사안(#sp-…)이 없음 — 사안 공유 검증 불가')
            else:
                pg.evaluate("(id)=>{location.hash='#'+id}", ids[0]); pg.wait_for_timeout(500)
                _chk(f'죽전 업무용 사안 #{ids[0]}', _share(pg), PROD)
            pg.evaluate("()=>{location.hash='#et'}"); pg.wait_for_timeout(600)
            _chk('죽전 업무용 #et', _share(pg), PROD)
            _post_dialog(pg, '죽전 업무용')
            if perrs:
                errs.append(f'공유 링크: 페이지 오류 — {perrs[:2]}')
            ctx.close()

            # ── ③ 휴대폰 공유창(navigator.share) — title·text·url 분리 ──
            ctx2 = b.new_context(viewport={'width': 412, 'height': 844}, is_mobile=True, has_touch=True, timezone_id='Asia/Seoul')
            pg2 = ctx2.new_page()
            pg2.route('**/goatcounter.com/**', lambda r: r.abort())
            pg2.goto(base, wait_until='load', timeout=60000)
            pg2.wait_for_timeout(1300)
            pg2.evaluate("()=>{const s=document.getElementById('splash');if(s)s.remove()}")
            pg2.evaluate("() => { window.__SHARE = null; Object.defineProperty(navigator, 'share', {configurable: true, value: async d => { window.__SHARE = d; }}); }")

            def _ns(where, exp_url):
                pg2.evaluate("() => { window.__SHARE = null; document.querySelector('#cl').click(); }")
                try:
                    pg2.wait_for_function("() => window.__SHARE !== null", timeout=5000)
                except Exception:  # noqa: BLE001
                    errs.append(f'공유 링크({where}): 휴대폰 공유창(navigator.share)이 열리지 않음')
                    return
                sh = pg2.evaluate("() => window.__SHARE")
                if (sh or {}).get('title') != '단국 학생자치 브리핑':
                    errs.append(f"공유 링크({where}): navigator.share title이 '단국 학생자치 브리핑'이 아님 — {(sh or {}).get('title')!r}")
                if (sh or {}).get('text') != INTRO0 + '\n' + DESC:
                    errs.append(f'공유 링크({where}): navigator.share text가 소개 두 줄이 아님 — {(sh or {}).get("text")!r}')
                if (sh or {}).get('url') != exp_url:
                    errs.append(f'공유 링크({where}): navigator.share url이 다름 — {(sh or {}).get("url")!r} (기대 {exp_url!r})')

            _ns('휴대폰 공유창 공개 feed', base + '#feed')
            _unlock(pg2)
            pg2.click('nav button[data-tab="special"]'); pg2.wait_for_timeout(700)
            _ns('휴대폰 공유창 죽전 특별 보고', PROD)
            pg2.click('#csw button[data-c="cheonan"]')
            pg2.wait_for_function("()=>location.search.includes('cheonan')", timeout=15000)
            pg2.wait_for_timeout(800)
            _ns('휴대폰 공유창 천안 특별 보고', PROD + '?c=cheonan')
            ctx2.close()

            # ── ④ 새 브라우저 컨텍스트(새 창)에서 각 공유 주소를 열어도 비밀번호 창이 뜨지 않는다 ──
            def _loc(u):
                if u == PROD:
                    return base
                if u == PROD + '?c=cheonan':
                    return base + '?c=cheonan'
                return u

            for u in targets:
                c2 = b.new_context(viewport={'width': 1280, 'height': 900}, timezone_id='Asia/Seoul')
                p2 = c2.new_page()
                reqs = []
                p2.on('request', lambda r: reqs.append(r.url.split('/')[-1].split('?')[0]))
                p2.route('**/goatcounter.com/**', lambda r: r.abort())
                try:
                    p2.goto(_loc(u), wait_until='load', timeout=60000)
                    p2.wait_for_timeout(1300)
                    st = p2.evaluate("""()=>({lockdlg:(()=>{const d=document.querySelector('#lockdlg');return !!(d&&d.open)})(),
                      pw:(()=>{const i=document.querySelector('#lock-pw');if(!i)return false;const r=i.getBoundingClientRect();return r.width>0&&r.height>0})(),
                      unlocked:document.body.classList.contains('unlocked'),
                      campus:document.documentElement.getAttribute('data-campus'),
                      active:(document.querySelector('main > section:not([hidden])')||{id:''}).id,
                      post:!!(document.querySelector('#dlg')&&document.querySelector('#dlg').open)})""")
                except Exception as exc:  # noqa: BLE001
                    errs.append(f'공유 링크: 새 창에서 공유 주소 열기 실패({u}) — {str(exc)[:100]}')
                    c2.close()
                    continue
                staff_reqs = [x for x in reqs if x.startswith('staff-')]
                if st.get('lockdlg') or st.get('pw'):
                    errs.append(f'공유 링크: 새 창에서 공유 주소({u})를 열었을 때 비밀번호 창이 뜸 — lockdlg={st.get("lockdlg")} pw={st.get("pw")}')
                if st.get('unlocked'):
                    errs.append(f'공유 링크: 새 창에서 공유 주소({u})를 열었을 때 잠금이 풀린 상태임')
                if u in (PROD, PROD + '?c=cheonan'):
                    want_campus = 'cheonan' if u.endswith('?c=cheonan') else 'jukjeon'
                    if st.get('active') != 'v-feed' or st.get('campus') != want_campus:
                        errs.append(f'공유 링크: 첫 화면 주소({u})가 {want_campus} 자치 소식 첫 화면으로 열리지 않음 — active={st.get("active")} campus={st.get("campus")}')
                    if staff_reqs:
                        errs.append(f'공유 링크: 새 창 첫 화면({u})에서 업무용 자료를 내려받음 — {staff_reqs[:3]}')
                c2.close()
            for must in (PROD, PROD + '?c=cheonan'):
                if must not in targets:
                    errs.append(f'공유 링크: 첫 화면 주소 {must} 검증 누락 — 잠긴 화면 공유가 첫 화면 주소로 바뀌지 않음')
        finally:
            b.close()
            srv.shutdown()
    return errs


def _et_chart_check():
    """2026-12-25 #15144 업무 참고 그래프 정리 — 죽전·천안 × 업무 참고 모든 그래프 × 344·360·412·1440px에서
    보이는 날짜 글자 겹침 0건 · 세로축 숫자 왼쪽 잘림 0건 · 천안 채움색 #dfe7f6 0건(샌드 #efe3cf) · 천 단위 쉼표 ·
    날짜 솎기 규칙(첫·마지막 표시, 같은 달 'D일', 달 바뀜 'M.D') · 20일 합성(월 경계)·폭 변경 재계산까지 확인한다."""
    errs = []
    app = open(os.path.join(HERE, 'app.js'), encoding='utf-8').read()
    css = open(os.path.join(HERE, 'styles.css'), encoding='utf-8').read()

    # ① 정적 — 코드·변수
    for need, why in (
        ("const etNumS=v=>Number(v||0).toLocaleString('ko-KR')", '천 단위 쉼표 변환 etNumS(toLocaleString ko-KR)'),
        ("const etDateLabels=(d0,n,slot)=>", '가로축 날짜 솎기 etDateLabels'),
        ('const etTextW=s=>', '글자 폭 측정 etTextW'),
        ("x0=Math.max(30,Math.max(...tkL.map(etTextW))+8)", '왼쪽 여백 자동(x0 = 가장 긴 눈금 숫자 폭+8, 최소 30px)'),
        ("(hm?hm+' · ':'')+etNumS(total)+'건'", '누적 끝 값 천 단위 쉼표(예: 15:14 · 4,767건)'),
        ("' · 공감 '+etNumS(last.v)", '공감 끝 값 천 단위 쉼표'),
    ):
        if need not in app:
            errs.append(f'업무 참고 그래프: {why} 없음 — {need[:70]}')
    if app.count('x0=Math.max(30,Math.max(...tkL.map(etTextW))+8)') < 2:
        errs.append('업무 참고 그래프: 왼쪽 여백 자동 계산이 누적(etCumSvg)·공감(etLikeSvg) 두 함수 모두에 있지 않음')
    if app.count('fill=\\"var(--chart-fill)\\"') < 2:
        errs.append('업무 참고 그래프: 채움 fill="var(--chart-fill)"이 누적·공감 두 함수 모두에 있지 않음')
    for tok in ('fill="#dfe7f6"', '#e4e9f2', '#c6d0e0'):
        if tok in app:
            errs.append(f'업무 참고 그래프: app.js에 고정색 {tok} 이 남아 있음 — 캠퍼스 변수(--chart-fill·--chart-grid·--chart-axis)로 바꿀 것')
    _root = re.search(r':root\{[^}]*\}', css)
    if not _root or '--chart-fill:#dfe7f6' not in _root.group(0):
        errs.append('styles.css: :root에 --chart-fill:#dfe7f6(죽전 채움색) 없음')
    elif '--chart-grid:' not in _root.group(0) or '--chart-axis:' not in _root.group(0):
        errs.append('styles.css: :root에 --chart-grid·--chart-axis 없음')
    _ch = re.search(r'html\[data-campus="cheonan"\]\{[^}]*\}', css)
    if not _ch or '--chart-fill:#efe3cf' not in _ch.group(0):
        errs.append('styles.css: html[data-campus="cheonan"]에 --chart-fill:#efe3cf(천안 샌드 채움색) 없음')
    elif '--chart-grid:' not in _ch.group(0) or '--chart-axis:' not in _ch.group(0):
        errs.append('styles.css: html[data-campus="cheonan"]에 --chart-grid·--chart-axis 덮어쓰기 없음 — 천안 그래프에 하늘색 눈금선이 남음')
    if 'window.__etChartTest={etCumSvg,etLikeSvg,etTextW}' not in app:
        errs.append('app.js: 그래프 검사용 훅 window.__etChartTest={etCumSvg,etLikeSvg,etTextW} 없음')

    try:
        import functools, http.server, socketserver, threading
        from playwright.sync_api import sync_playwright
    except Exception as exc:  # noqa: BLE001
        return errs + [f'업무 참고 그래프: Playwright를 불러오지 못함 — {exc}']
    chrome = '/workspace/.pw-browsers/chromium-1259/chrome-linux64/chrome'
    ldp = '/workspace/deps/root/usr/lib/x86_64-linux-gnu'
    if not os.path.exists(chrome):
        return errs + ['업무 참고 그래프: Chromium 실행 파일 없음 — ' + chrome]
    if not _pw:
        return errs + ['업무 참고 그래프: EVERYTIME_TAB_PASSWORD 환경변수 없음 — 잠금 해제 화면 검증 불가']

    class _Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    class _QS(socketserver.TCPServer):
        allow_reuse_address = True
        def handle_error(self, request, client_address):
            pass
    try:
        srv = _QS(('127.0.0.1', 0), functools.partial(_Q, directory=HERE))
    except Exception as exc:  # noqa: BLE001
        return errs + [f'업무 참고 그래프: 로컬 서버를 열지 못함 — {exc}']
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f'http://127.0.0.1:{srv.server_address[1]}/index.html'
    env = dict(os.environ)
    env['LD_LIBRARY_PATH'] = ldp + ((':' + env['LD_LIBRARY_PATH']) if env.get('LD_LIBRARY_PATH') else '')

    AUDIT = """()=>{
      const parse=c=>{const m=/rgba?\\(([^)]+)\\)/.exec(c||'');if(!m)return null;const a=m[1].split(',').map(x=>parseFloat(x));return {r:a[0],g:a[1],b:a[2],a:a.length>3?a[3]:1}};
      const blueish=c=>{const bg=parse(c);return !!(bg&&bg.a>0.05&&bg.b>bg.g+3&&((bg.b-bg.r>=30&&bg.b>=bg.g+6)||(bg.b-bg.r>=8&&Math.max(bg.r,bg.g,bg.b)>=180)))};
      const TW=s=>{try{return window.__etChartTest&&window.__etChartTest.etTextW?+window.__etChartTest.etTextW(s).toFixed(1):0}catch(e){return 0}};
      const out=[];
      for(const el of document.querySelectorAll('#v-everytime .et-cum[data-ci]')){
        const svg=el.querySelector('svg'); if(!svg) continue;
        const sr=svg.getBoundingClientRect();
        const info=t=>{const r=t.getBoundingClientRect();return {s:t.textContent,anchor:t.getAttribute('text-anchor'),cls:t.getAttribute('class')||'',l:r.left,r:r.right,t:r.top,b:r.bottom,w:r.width,tw:TW(t.textContent)}};
        const T=[...svg.querySelectorAll('text')].filter(t=>{const r=t.getBoundingClientRect();return r.width>0&&r.height>0}).map(info);
        const xl=T.filter(t=>t.anchor==='middle'),ticks=T.filter(t=>t.anchor==='end'&&!t.cls.includes('et-cum-end')),end=T.filter(t=>t.cls.includes('et-cum-end'));
        const tickLines=[...svg.querySelectorAll('line')].filter(l=>Math.abs((+l.getAttribute('y2'))-(+l.getAttribute('y1'))-3)<0.01).length;
        const badCols=[];let areaFill=null;
        for(const e of svg.querySelectorAll('path,circle,line,rect,polygon,text')){
          const cs=getComputedStyle(e),f=cs.fill,st=cs.stroke;
          if(blueish(f)||blueish(st))badCols.push([e.tagName,f,st]);
          if(e.tagName==='path'&&(e.getAttribute('fill')||'').includes('var(--chart-fill)'))areaFill=f;
        }
        out.push({ci:el.dataset.ci,kind:el.dataset.kind,w:Math.round(el.clientWidth),svgL:sr.left,svgR:sr.right,xl,ticks,end,tickLines,badN:badCols.length,badCols:badCols.slice(0,3),areaFill});
      }
      return out;
    }"""

    SYNTH = """(w)=>{
      const host=document.querySelector('#v-everytime')||document.body;
      const box=document.createElement('div');box.className='et-cum';box.style.cssText='position:absolute;left:-9999px;top:0;width:'+w+'px;visibility:hidden;pointer-events:none';host.appendChild(box);
      const TW=s=>{try{return +window.__etChartTest.etTextW(s).toFixed(1)}catch(e){return 0}};
      const grab=(svg)=>{const sr=svg.getBoundingClientRect();const info=t=>{const r=t.getBoundingClientRect();return {s:t.textContent,anchor:t.getAttribute('text-anchor'),cls:t.getAttribute('class')||'',l:r.left,r:r.right,t:r.top,b:r.bottom,w:r.width,tw:TW(t.textContent)}};
        const T=[...svg.querySelectorAll('text')].filter(t=>{const r=t.getBoundingClientRect();return r.width>0&&r.height>0}).map(info);
        const xl=T.filter(t=>t.anchor==='middle'),ticks=T.filter(t=>t.anchor==='end'&&!t.cls.includes('et-cum-end')),end=T.filter(t=>t.cls.includes('et-cum-end'));
        const tickLines=[...svg.querySelectorAll('line')].filter(l=>Math.abs((+l.getAttribute('y2'))-(+l.getAttribute('y1'))-3)<0.01).length;
        const fills=[...svg.querySelectorAll('path')].map(p=>getComputedStyle(p).fill);
        return {svgL:sr.left,svgR:sr.right,xl,ticks,end,tickLines,fills};};
      const buckets=[];let dayN=0;
      for(let i=0;i<20;i++){const n=((i%4)+1)*40;dayN+=n;const d=new Date(Date.UTC(2026,11,20+i));buckets.push({t:d.toISOString().slice(0,10),n})}
      const t={title:'합성 20일',cum:{title:'합성 20일 누적',kind:'days',from:'2026-12-20',to:'2027-01-08',buckets}};
      box.innerHTML=window.__etChartTest.etCumSvg(t,w,'15:14');
      const cum=grab(box.querySelector('svg'));
      const ck=[];for(let i=0;i<8;i++){const d=new Date(Date.UTC(2026,11,23+Math.floor(i/3),9+i*2,10));ck.push({t:d.toISOString().slice(0,16),likes:100+i*187})}
      const t2={title:'합성 공감',likesline:{title:'합성 공감',checks:ck}};
      box.innerHTML=window.__etChartTest.etLikeSvg(t2,w,'15:14');
      const like=grab(box.querySelector('svg'));
      box.remove();
      return {cum,like,dayN};
    }"""

    def _label_errs(tag, xl, kind):
        xs = sorted(xl, key=lambda t: (t['l'] + t['r']) / 2)
        ov = 0
        for i in range(len(xs)):
            for j in range(i + 1, len(xs)):
                a, b = xs[i], xs[j]
                if a['l'] < b['r'] - 0.5 and a['r'] > b['l'] + 0.5 and a['t'] < b['b'] - 0.5 and a['b'] > b['t'] + 0.5:
                    ov += 1
                    if ov <= 3:
                        errs.append(f'업무 참고 그래프({tag}): 가로축 글자 "{a["s"]}" ↔ "{b["s"]}" 겹침 — 간격이 글자 폭+8px 이상일 때만 모두 표시하고 좁으면 솎을 것')
        if ov > 3:
            errs.append(f'업무 참고 그래프({tag}): 가로축 글자 겹침 모두 {ov}건')
        for i in range(len(xs) - 1):
            a, b = xs[i], xs[i + 1]
            cd = (b['l'] + b['r']) / 2 - (a['l'] + a['r']) / 2
            need = max(a.get('tw') or a['w'], b.get('tw') or b['w']) + 8
            if cd < need - 1.5:
                errs.append(f'업무 참고 그래프({tag}): "{a["s"]}" ↔ "{b["s"]}" 간격 {cd:.1f}px < 글자 폭+8px({need:.1f}) — 칸 간격보다 촘촘히 표시됨')
        if kind == 'cum':
            for t in xs:
                if not re.match(r'^\d{1,2}\.\d{1,2}$|^\d{1,2}일$', t['s']):
                    errs.append(f'업무 참고 그래프({tag}): 날짜 표기 "{t["s"]}"가 "12.18"·"14일" 형식이 아님')

    def _num_errs(tag, labels):
        for t in labels:
            s = t['s']
            if re.search(r'(?<![\d,])\d{4,}(?![\d,])', s):
                errs.append(f'업무 참고 그래프({tag}): 세로축 숫자 "{s}"에 천 단위 쉼표 없음 — toLocaleString(ko-KR)')
            for tok in re.findall(r'\d[\d,]*\d', s):
                if ',' in tok and not re.match(r'^\d{1,3}(,\d{3})+$', tok):
                    errs.append(f'업무 참고 그래프({tag}): 숫자 "{s}"의 쉼표 자리(천 단위)가 맞지 않음')

    def _check_graphs(tag, campus, graphs):
        if not graphs:
            errs.append(f'업무 참고 그래프({tag}): 업무 참고 그래프가 0개 — 사안별 그래프가 그려지지 않음')
            return
        for g in graphs:
            tg = f'{tag} ci={g["ci"]} {g["kind"]} w={g["w"]}'
            xl, ticks, end = g['xl'], g['ticks'], g['end']
            if len(xl) < 1:
                errs.append(f'업무 참고 그래프({tg}): 가로축 글자가 없음')
            _label_errs(tg, xl, g['kind'])
            _num_errs(tg, ticks + end)
            if not end:
                errs.append(f'업무 참고 그래프({tg}): 끝 값 라벨(.et-cum-end) 없음')
            for t in ticks + end:
                if t['l'] < g['svgL'] - 0.5:
                    errs.append(f'업무 참고 그래프({tg}): 세로축 숫자 "{t["s"]}" 왼쪽이 그래프 밖으로 잘림 — x={t["l"]:.1f} < svg.left={g["svgL"]:.1f} (x0=가장 긴 눈금 폭+8)')
            if g['kind'] == 'cum':
                n = g['tickLines'] + 1
                if g['tickLines'] < 1:
                    errs.append(f'업무 참고 그래프({tg}): 날짜 칸 눈금(작은 세로선)이 없음')
                if not re.match(r'^\d{1,2}\.\d{1,2}$', xl[0]['s']):
                    errs.append(f'업무 참고 그래프({tg}): 첫 날짜 표시 "{xl[0]["s"]}"가 "12.12" 형식이 아님')
                if not re.match(r'^\d{1,2}\.\d{1,2}$|^\d{1,2}일$', xl[-1]['s']):
                    errs.append(f'업무 참고 그래프({tg}): 마지막 날짜 표시 "{xl[-1]["s"]}"가 "12.25"·"25일" 형식이 아님')
                if len(xl) == n and not all(re.match(r'^\d{1,2}\.\d{1,2}$', t['s']) for t in xl):
                    errs.append(f'업무 참고 그래프({tg}): 모든 날을 표시할 때는 전부 "12.18" 형식이어야 함 — {[t["s"] for t in xl][:8]}')
            if g['kind'] == 'like' and not re.match(r'^\d{2}:\d{2}$|^\d{1,2}\.\d{1,2}$|^\d{1,2}일$|^\d{1,2}:\d{2}$', xl[0]['s']):
                errs.append(f'업무 참고 그래프({tg}): 공감 추이 첫 표시 "{xl[0]["s"]}" 형식 확인')
            if g['areaFill'] is None:
                errs.append(f'업무 참고 그래프({tg}): 누적선 아래 채움(path, var(--chart-fill))을 찾지 못함')
            elif campus == 'cheonan':
                if g['areaFill'] != 'rgb(239, 227, 207)':
                    errs.append(f'업무 참고 그래프({tg}): 천안 채움색 {g["areaFill"]} ≠ rgb(239, 227, 207)(#efe3cf) — --chart-fill 천안 덮어쓰기 확인')
            elif g['areaFill'] != 'rgb(223, 231, 246)':
                errs.append(f'업무 참고 그래프({tg}): 죽전 채움색 {g["areaFill"]} ≠ rgb(223, 231, 246)(#dfe7f6)')
            if campus == 'cheonan' and g.get('badN'):
                errs.append(f'업무 참고 그래프({tg}): 천안 그래프 안 남색·하늘색 {g["badN"]}건 — {g.get("badCols")[:3]}')

    def _unlock(pg):
        pg.click('#lock'); pg.wait_for_timeout(400)
        pg.fill('#lock-pw', _pw); pg.click('#lock-f button[type=submit]')
        pg.wait_for_function("()=>document.body.classList.contains('unlocked')", timeout=30000)
        pg.wait_for_timeout(900)

    def _boot(b, W):
        mob = W < 700
        ctx = b.new_context(viewport={'width': W, 'height': 900}, is_mobile=mob, has_touch=mob, timezone_id='Asia/Seoul')
        pg = ctx.new_page()
        perrs = []
        pg.on('pageerror', lambda e: perrs.append(str(e)))
        pg.route('**/goatcounter.com/**', lambda r: r.abort())
        pg.goto(base, wait_until='load', timeout=60000)
        pg.wait_for_timeout(1200)
        pg.evaluate("()=>{const s=document.getElementById('splash');if(s)s.remove()}")
        _unlock(pg)
        return ctx, pg, perrs

    def _audit_campus(pg, campus):
        cur = pg.evaluate("()=>document.documentElement.getAttribute('data-campus')")
        if cur != campus:
            pg.click(f'#csw button[data-c="{campus}"]')
            if campus == 'cheonan':
                pg.wait_for_function("()=>location.search.includes('cheonan')", timeout=15000)
            else:
                pg.wait_for_function("()=>!location.search.includes('cheonan')", timeout=15000)
            pg.wait_for_timeout(900)
        pg.click('nav button[data-tab="everytime"]')
        pg.wait_for_timeout(900)
        return pg.evaluate(AUDIT)

    def _synth(pg, tag, widths):
        for w in widths:
            try:
                r = pg.evaluate(SYNTH, w)
            except Exception as exc:  # noqa: BLE001
                errs.append(f'업무 참고 그래프(합성 20일 {tag} w={w}): 그리기 실패 — {str(exc)[:120]}')
                continue
            c = r['cum']
            tg = f'합성 20일 {tag} w={w}'
            if c['tickLines'] != 19:
                errs.append(f'업무 참고 그래프({tg}): 날짜 칸 눈금 {c["tickLines"]}개 ≠ 19개(20일-1) — 글자만 솎고 눈금은 모든 날에 둘 것')
            _label_errs(tg, c['xl'], 'cum')
            _num_errs(tg, c['ticks'] + c['end'])
            labs = [t['s'] for t in c['xl']]
            if not labs or labs[0] != '12.20':
                errs.append(f'업무 참고 그래프({tg}): 첫 표시 {labs[:1]} ≠ "12.20"')
            if not any(re.match(r'^1\.\d{1,2}$', s) for s in labs):
                errs.append(f'업무 참고 그래프({tg}): 달이 바뀌는 표시 "1.3" 형식이 없음 — {labs}')
            if not labs or labs[-1] != '8일':
                errs.append(f'업무 참고 그래프({tg}): 마지막 표시 {labs[-1:]} ≠ "8일"')
            if not c['end'] or c['end'][0]['s'] != '15:14 · 2,000건':
                errs.append(f'업무 참고 그래프({tg}): 끝 값 {[t["s"] for t in c["end"]]} ≠ "15:14 · 2,000건"')
            for t in c['ticks'] + c['end']:
                if t['l'] < c['svgL'] - 0.5:
                    errs.append(f'업무 참고 그래프({tg}): 세로축 숫자 "{t["s"]}" 왼쪽 잘림 — x={t["l"]:.1f} < svg.left={c["svgL"]:.1f}')
            lk = r['like']
            tgl = f'합성 공감 {tag} w={w}'
            _label_errs(tgl, lk['xl'], 'like')
            if not lk['end'] or '1,409' not in lk['end'][0]['s']:
                errs.append(f'업무 참고 그래프({tgl}): 공감 끝 값 천 단위 쉼표 없음 — {[t["s"] for t in lk["end"]]}')
            if not all(f == 'rgb(223, 231, 246)' for f in lk['fills'] if f != 'none'):
                errs.append(f'업무 참고 그래프({tgl}): 공감 그래프 채움색 {lk["fills"]} ≠ #dfe7f6(죽전)')

    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=chrome, env=env)
        try:
            # ② 모바일 한 창에서 344(처음) → 360 → 412(폭 변경 재계산) × 죽전·천안
            ctx, pg, perrs = _boot(b, 344)
            for W in (344, 360, 412):
                if W != 344:
                    pg.set_viewport_size({'width': W, 'height': 900})
                    pg.wait_for_timeout(1000)
                for campus, cname in (('jukjeon', '죽전'), ('cheonan', '천안')):
                    graphs = _audit_campus(pg, campus)
                    _check_graphs(f'{cname} {W}px', campus, graphs)
                    if campus == 'jukjeon':
                        real14 = any(g['kind'] == 'cum' and g['tickLines'] >= 13 for g in graphs)
                        if W == 412:
                            if not real14:
                                errs.append('업무 참고 그래프(죽전 412px): 14일 이상 사안 그래프(tickLines>=13)가 실제 자료에 없음 — 최장 사안 확인 필요')
                            # 폭 변경 재계산: 412 → 344 → 412
                            first = next((g for g in graphs if g['kind'] == 'cum' and g['tickLines'] >= 13), graphs[0] if graphs else None)
                            labs412 = [t['s'] for t in first['xl']] if first else []
                            pg.set_viewport_size({'width': 344, 'height': 900}); pg.wait_for_timeout(1000)
                            g344 = _audit_campus(pg, 'jukjeon')
                            _check_graphs('죽전 344px(412→344 재계산)', 'jukjeon', g344)
                            pg.set_viewport_size({'width': 412, 'height': 900}); pg.wait_for_timeout(1000)
                            g412 = _audit_campus(pg, 'jukjeon')
                            _check_graphs('죽전 412px(344→412 재계산)', 'jukjeon', g412)
                            f2 = next((g for g in g412 if g['kind'] == 'cum' and g['tickLines'] >= 13), g412[0] if g412 else None)
                            labs412b = [t['s'] for t in f2['xl']] if f2 else []
                            if labs412 != labs412b:
                                errs.append(f'업무 참고 그래프(죽전 412px): 폭을 되돌렸는데 날짜 표시가 처음과 다름 — {labs412} → {labs412b}')
                        gw = [g['w'] for g in graphs if g['kind'] == 'cum']
                        _synth(pg, f'죽전 {W}px', sorted({188, *(gw[:1] or [])}))
                    elif W == 412 and campus == 'cheonan':
                        pass
            if perrs:
                errs.append(f'업무 참고 그래프: 모바일 창 페이지 오류 — {perrs[:2]}')
            ctx.close()

            # 3) PC 1440px — 새 창에서 처음부터 한 번
            ctx, pg, perrs = _boot(b, 1440)
            for campus, cname in (('jukjeon', '죽전'), ('cheonan', '천안')):
                graphs = _audit_campus(pg, campus)
                _check_graphs(f'{cname} 1440px', campus, graphs)
                if campus == 'jukjeon':
                    gw = [g['w'] for g in graphs if g['kind'] == 'cum']
                    _synth(pg, '죽전 1440px', sorted({188, *(gw[:1] or [])}))
            if perrs:
                errs.append(f'업무 참고 그래프: PC 창 페이지 오류 — {perrs[:2]}')
            ctx.close()
        finally:
            b.close()
            srv.shutdown()
    return errs


def check_campus():
    """2026-12-25 천안캠퍼스 1단계 — 캠퍼스 분리·색 변수·단계 딱지 색 고정·업데이트 지연 알약·공개 자료 평문 금지(캠퍼스별)·게시물 사진 존재."""
    errs = []
    idx = open(os.path.join(HERE, 'index.html'), encoding='utf8').read()
    app = open(os.path.join(HERE, 'app.js'), encoding='utf8').read()
    css = open(os.path.join(HERE, 'styles.css'), encoding='utf8').read()

    # ① 캠퍼스 파일 존재·분리 (정본: data-{campus}.js · staff-{campus}.enc.json)
    for fn_, why in (('data-jukjeon.js', '죽전 공개 자료'), ('data-cheonan.js', '천안 공개 자료(준비 중 스켈레톤)'),
                     ('staff-jukjeon.enc.json', '죽전 잠금 암호문'), ('staff-cheonan.enc.json', '천안 잠금 암호문 자리')):
        if not os.path.exists(os.path.join(HERE, fn_)):
            errs.append(f'캠퍼스 분리: dku-student-briefing/{fn_} 없음 — {why}를 둘 것')
    for old_fn in ('data.js', 'staff.enc.json'):
        if os.path.exists(os.path.join(HERE, old_fn)):
            errs.append(f'캠퍼스 분리: 옛 파일 {old_fn}이 남아 있음 — 정본(data-jukjeon.js·staff-jukjeon.enc.json)만 둘 것')

    # 천안 공개 자료 — 2026-12-25 2단계: 실제 첫 수집 자료(게시물·스토리·언론·사진)와 빈 탭 안내
    cj = {}
    dc_ = os.path.join(HERE, 'data-cheonan.js')
    if os.path.exists(dc_):
        try:
            _ds = open(dc_, encoding='utf8').read()
            cj = json.loads(_ds[_ds.index('=') + 1:].strip().rstrip(';'))
            cm = cj.get('meta') or {}
            if cm.get('coming_soon'):
                errs.append('data-cheonan.js: 2단계 실제 자료인데 meta.coming_soon이 참 — 빈 탭 안내는 탭별 자료 0건일 때만(coming_soon 금지)')
            if not isinstance(cj.get('posts'), list) or not cj.get('posts'):
                errs.append('data-cheonan.js: 2단계 천안 게시물(posts)이 비어 있음 — 첫 수집 자료를 넣을 것')
            if not isinstance(cj.get('stories'), list):
                errs.append('data-cheonan.js: stories 배열 없음')
            if cj.get('staff_enc_url') != 'staff-cheonan.enc.json' or 'staff_enc' in cj:
                errs.append('data-cheonan.js: staff_enc_url은 staff-cheonan.enc.json 포인터만, staff_enc 암호문 금지')
            # 2026-12-25 3단계: 빈 탭 안내 시각(meta.soon_eta)은 실제 예약 작업이 있을 때만 쓴다(없어도 됨).
            if cm.get('soon_eta') is not None and not re.match(r'^\d{2}:\d{2}$', str(cm.get('soon_eta') or '')):
                errs.append('data-cheonan.js: meta.soon_eta는 HH:MM 형식이거나 없어야 함 — 실제 예약 작업이 있을 때만 쓸 것')
            if 'updated_et' in cm or 'everytime' in (cm.get('source_status') or {}):
                errs.append('data-cheonan.js: 업무 참고 메타(updated_et·source_status.everytime)가 공개 평문에 남아 있음 — staff-cheonan.enc.json 안에만 둘 것')
            _pe = (((cm.get('enrollment') or {}).get('public') or {}).get('undergrad') or {})
            if _pe.get('jukjeon') != 11649 or _pe.get('cheonan') != 10584:
                errs.append(f'data-cheonan.js: 재학생 기준값(jukjeon 11,649·cheonan 10,584) 불일치 — {_pe}')
            if not (cm.get('accounts') or []):
                errs.append('data-cheonan.js: meta.accounts(천안 공식 계정 목록) 비어 있음')
            if not (cm.get('press') or {}).get('items'):
                errs.append('data-cheonan.js: meta.press.items(천안 관련 언론 보도) 비어 있음')
            for _pi in ((cm.get('press') or {}).get('items') or []):
                for _lk in (_pi.get('links') or []):
                    if not re.match(r'^https?://', str(_lk.get('url') or '')):
                        errs.append(f'data-cheonan.js press: 확인한 링크(http/https) 없음 — {str(_pi.get("title"))[:40]}')
            for _st in (cj.get('stories') or []):
                if not _st.get('checked_at') or not re.match(r'^https://www\.instagram\.com/stories/', str(_st.get('url') or '')):
                    errs.append(f'data-cheonan.js story: checked_at 또는 stories 원문 주소 없음 — {str(_st.get("id"))}')
            for _p in (cj.get('posts') or []):
                for _k in ('rule_short', 'rule_point', 'rule_detail', 'rule_dup_of'):
                    if _k in _p:
                        errs.append(f'data-cheonan.js posts[{_p.get("id")}]: 규정 판정 키 "{_k}"가 공개 자료에 있음 — 잠금 자료에만 둘 것')
                _tx = str(_p.get('title') or '') + str(_p.get('sum') or '') + json.dumps(_p.get('facts') or [], ensure_ascii=False)
                if re.search(r'0\d{2}[-.\s]?\d{3,4}[-.\s]?\d{4}', _tx) or re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', _tx):
                    errs.append(f'data-cheonan.js posts[{_p.get("id")}]: 공개 요약에 전화번호·이메일 — 개인 연락처는 싣지 말 것')
            # 공개 자료 평문 금지(천안)
            for _k in ('everytime', 'special', 'rule_short', 'rule_point', 'rule_detail', 'story_quote'):
                if _k in cj:
                    errs.append(f'data-cheonan.js 평문: 민감 키 "{_k}"가 남아 있음 — 잠금 자료(staff-cheonan.enc.json)에만 둘 것')
            for _kw in _LEAK.get('all', []):
                if _kw in _ds:
                    errs.append(f'data-cheonan.js 평문: 업무 참고 사안 이름 "{_kw}" 노출 — 잠금 자료에만 둘 것')
        except Exception as exc:  # noqa: BLE001
            errs.append(f'data-cheonan.js 읽기 실패: {exc}')

    # 천안 잠금 암호문 — 같은 비밀번호 구조(kdf·s·iv·ct) + 2단계 공용 사안(taekhae·joint) 확인, 업무 참고는 아직 없음
    sc_ = os.path.join(HERE, 'staff-cheonan.enc.json')
    if os.path.exists(sc_):
        try:
            sj = json.load(open(sc_, encoding='utf8'))
            for k_ in ('kdf', 's', 'iv', 'ct'):
                if k_ not in sj:
                    errs.append(f'staff-cheonan.enc.json: 키 "{k_}" 없음 — 같은 비밀번호 구조(kdf·s·iv·ct)로 둘 것')
            if sj.get('ct') and sj.get('kdf') != 'argon2id':
                errs.append('staff-cheonan.enc.json: kdf가 argon2id가 아님 — Argon2id로 암호화할 것')
            if not sj.get('ct') or len(str(sj.get('ct'))) < 200:
                errs.append('staff-cheonan.enc.json: 암호문이 비어 있음 — 천안 특별 보고(공용 사안 taekhae)를 넣어 잠글 것')
            elif _pw:
                try:
                    _cj_staff = _dec_staff(sj)
                    for _ct in ((_cj_staff.get('special') or {}).get('topics') or []):   # 2026-12-25 #14857 신문 기사형 개요 검사(천안)
                        errs.extend(sp_overview_check(_ct, '천안'))
                    _tk = [t for t in ((_cj_staff.get('special') or {}).get('topics') or []) if isinstance(t, dict) and t.get('key') == 'taekhae']
                    if not _tk:
                        errs.append('staff-cheonan.enc.json: 공용 사안 taekhae(양 캠퍼스 공동 학생총회) 없음')
                    else:
                        _t0 = _tk[0]
                        if _t0.get('joint') is not True:
                            errs.append('staff-cheonan.enc.json: taekhae 사안에 joint:true 없음 — 화면에 "양 캠퍼스 공동" 딱지를 표시해야 함')
                        _ps = _t0.get('posts') or []
                        for _need_id in ('DhVlOBSGF_T', 'DhNNp4lkoUW', 'DgzvNi8KTa6'):
                            if _need_id not in _ps:
                                errs.append(f'staff-cheonan.enc.json: taekhae posts에 공용 게시물 {_need_id} 없음')
                        for _need_id in ('DhVlOBSGF_T', 'DhNNp4lkoUW'):
                            if not any(isinstance(q, dict) and q.get('id') == _need_id for q in (cj.get('posts') or [])):
                                errs.append(f'data-cheonan.js: taekhae 근거 공용 게시물 {_need_id}가 천안 공개 게시물에 없음')
                    # 2026-12-25 3단계: 천안 업무 참고(everytime) — staff-cheonan.enc.json 안에만, 공개 data-cheonan.js 평문 금지(위 검사 유지)
                    _cet = _cj_staff.get('everytime')
                    if not isinstance(_cet, dict) or not (_cet.get('topics') or []) or not (_cet.get('brief') or []):
                        errs.append('staff-cheonan.enc.json: 3단계 천안 업무 참고(everytime: topics·brief) 없음 — staff_cheonan_current.json의 everytime을 encrypt_et.py --campus cheonan으로 잠글 것')
                    else:
                        for _ce in check_everytime(_cet):
                            errs.append(f'천안 업무 참고: {_ce}')
                        _cmeta = _cj_staff.get('meta') or {}
                        _css = ((_cmeta.get('source_status') or {}).get('everytime')) or {}
                        if not _css:
                            errs.append('staff-cheonan.enc.json: meta.source_status.everytime 없음 — 단계·확인 시각을 함께 잠글 것')
                        else:
                            if _css.get('level') != _cet.get('mode'):
                                errs.append(f"staff-cheonan.enc.json: meta.source_status.everytime.level \"{_css.get('level')}\" ≠ everytime.mode \"{_cet.get('mode')}\" — 같은 값으로 맞출 것")
                            if str(_css.get('collected_at') or '') != str(_cet.get('collected_at') or ''):
                                errs.append(f"staff-cheonan.enc.json: source_status.everytime.collected_at \"{_css.get('collected_at')}\" ≠ everytime.collected_at \"{_cet.get('collected_at')}\" — 같은 값으로 맞출 것")
                            _cet_lc = ((_STATUS_C or {}).get('last_check') or {}).get('everytime') if isinstance(_STATUS_C, dict) else ''
                            _cet_ut = (_STATUS_C or {}).get('updated_et') if isinstance(_STATUS_C, dict) else ''
                            if not str(_cet_lc or '') or str(_cet_lc) != str(_cet_ut or ''):
                                errs.append('status.json: campus.cheonan.last_check.everytime과 updated_et가 비었거나 다름 — 같은 시각으로 맞출 것')
                        if not re.match(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}$', str((_STATUS_C or {}).get('updated_et') or '')):
                            errs.append('status.json: campus.cheonan.updated_et 없음 — 천안 업무 참고 최종 확인 시각')
                        _etk = [str(t.get('key')) for t in (_cet.get('topics') or []) if isinstance(t, dict)]
                        _eks = (_tk[0].get('et_keys') or []) if _tk else []
                        if not _eks:
                            errs.append('staff-cheonan.enc.json: taekhae.et_keys 없음 — 천안 everytime 사안 key와 연결할 것')
                        for _ek in _eks:
                            if _ek not in _etk:
                                errs.append(f'staff-cheonan.enc.json: taekhae.et_keys \"{_ek}\"가 천안 everytime topics key에 없음 — 일치시킬 것')
                except Exception as exc:  # noqa: BLE001
                    errs.append(f'staff-cheonan.enc.json 복호화 실패: {exc}')
        except Exception as exc:  # noqa: BLE001
            errs.append(f'staff-cheonan.enc.json 읽기 실패: {exc}')

    # ② index.html — 자료 스크립트는 app.js 하나뿐(선택 캠퍼스 자료만 동적 로드), 캠퍼스 두 칸 미니 토글·토스트
    for need, why in (
        ('<div id="csw" class="csw" role="group" aria-label="캠퍼스 선택">', '캠퍼스 선택 두 칸 토글(#csw, role=group, aria-label="캠퍼스 선택")'),
        ('<button type="button" data-c="jukjeon" aria-pressed="true">죽전</button>', '죽전 칸 버튼(data-c="jukjeon" · aria-pressed="true")'),
        ('<button type="button" data-c="cheonan" aria-pressed="false">천안</button>', '천안 칸 버튼(data-c="cheonan" · aria-pressed="false")'),
        ('id="csw-toast"', '캠퍼스 전환 안내 토스트(#csw-toast)'),
        ('<script defer src="app.js?v=', 'app.js defer 로드'),
    ):
        if need not in idx:
            errs.append(f'index.html: {why} 없음 — {need}')
    _msw = re.search(r'<div id="csw"[^>]*>(.*?)</div>', idx, re.S)
    _swb = re.findall(r'<button[^>]*data-c="(jukjeon|cheonan)"[^>]*aria-pressed="(true|false)"[^>]*>([^<]*)</button>', _msw.group(1)) if _msw else []
    if _swb != [('jukjeon', 'true', '죽전'), ('cheonan', 'false', '천안')]:
        errs.append(f'index.html: #csw 안에 aria-pressed 버튼 2개(data-c jukjeon·cheonan)가 아님 — {_swb}')
    # 2026-12-25(#14938): 옛 전환 버튼 구성(csw-now·csw-to·csw-ico·⇄)이 코드/HTML/CSS에 남으면 실패
    for _fn_, _txt_ in (('index.html', idx), ('app.js', app), ('styles.css', css)):
        for _rx_, _what_ in ((r'csw-now', 'csw-now'), (r'csw-to(?![0-9A-Za-z-])', 'csw-to'), (r'csw-ico', 'csw-ico'), (r'⇄', '⇄')):
            if re.search(_rx_, _txt_):
                errs.append(f'{_fn_}: 캠퍼스 토글 옛 구성 "{_what_}" 이 남아 있음 — 두 칸 토글(data-c 버튼 2개)로 교체할 것')
    if re.search(r'<script[^>]*src="data[^"]*"', idx):
        errs.append('index.html: data 스크립트를 정적으로 불러옴 — 선택 캠퍼스 자료만 동적 로드해야 함(data-cheonan.js는 죽전 방문자가 받지 않음)')
    if re.search(r'data-cheonan|data-jukjeon', idx):
        errs.append('index.html: 캠퍼스 자료 파일 이름이 직접 적혀 있음 — app.js가 data-{campus}.js를 동적으로 만들 것')

    # ③ app.js — 캠퍼스 상태·동적 로드·주소·저장 금지·테마·문구 치환·사진 자리 표시
    for need, why in (
        ("const CAMPUS_Q=/[?&]c=cheonan(?:&|$)/.test(location.search);", '?c=cheonan 주소 인식(기본 죽전)'),
        ("const soon=()=>!!(M&&M.coming_soon);", '천안 준비 중(coming_soon) 판별'),
        ("document.documentElement.setAttribute('data-campus',CAMPUS);", 'html[data-campus] 설정'),
        ("s.src='data-'+c+'.js'+(dataVer()?'?v='+dataVer():'');", '선택 캠퍼스 자료만 동적 로드(data-{campus}.js, ?v=data_v)'),
        ("history.replaceState(null,'',location.pathname+(CAMPUS==='cheonan'?'?c=cheonan':'')+location.hash)", '전환 시 주소 ?c=cheonan / 제거(history.replaceState)'),
        ("cswToast(campusLabel()+'로 바뀌었습니다')", '전환 토스트 표시'),
        ("cswToastT=setTimeout(()=>{e.hidden=true},1500)", '토스트 1.5초 유지'),
        ("b.classList.toggle('csw-off',off)", '전환 버튼 숨김 클래스(.csw-off)'),
        ("cswBlocked()||cswHid", '대화상자·메뉴·말풍선·검색 입력 중 숨김'),
        ("document.activeElement.id==='q'", '검색창 입력 중 숨김'),
        ("if(cswAcc>=80){cswHid=true;cswPaint()}", '아래로 80px 이상 스크롤 시 숨김'),
        ("cswStopT=setTimeout(()=>{cswStopT=0;if(cswHid){cswHid=false;cswPaint()}},600)", '0.6초 멈추면 다시 표시'),
        ("if(y<=0){cswHid=false;cswAcc=0;clearTimeout(cswStopT);cswPaint();return}", '페이지 맨 위에서는 항상 표시'),
        ("천안캠퍼스 자료를 모으는 중입니다", '천안 빈 탭 안내 문구'),
        ("M.soon_eta", '빈 탭 안내의 첫 반영 예정 시각(meta.soon_eta)'),
        ("const soonEta=()=>", '빈 탭 첫 반영 예정 시각 판정(soonEta)'),
        ("cur-eta>30?'':", 'soon_eta 30분 넘게 지나면 화면에서 시각 숨김'),
        ("+(soonEta()?' · 첫 반영 예정 '+soonEta():'')", '첫 반영 시각은 soonEta가 있을 때만 표시'),
        ("cheoC()&&!P.length", '천안 자치 소식 0건이면 안내 상자만'),
        ("cheoC()&&!ev().length", '천안 일정 0건이면 빈 달력 대신 안내 상자만'),
        ("cheoC()&&!T_.length&&!LOCKED", '천안 특별 보고 0건이면 안내 상자만'),
        ("cheoC()&&etEmpty", '천안 업무 참고 준비 중이면 빈 필터·검색창 대신 안내 상자만'),
        ("cheoC()&&!prItems().length", '천안 언론 보도 0건이면 안내 상자만'),
        ("fv.classList.add('soononly')", '천안 자치 소식 0건일 때 필터·검색창·달력 숨김(soononly)'),
        ('<span class=\"spjoint\">양 캠퍼스 공동</span>', '양 캠퍼스 공동 딱지(spjoint)'),
        ("if(soon()||tabSoon(k))return '';const t=tabState()[k];", '천안 준비 중: 탭 시각 줄·지연 표시 없음'),
        ("if(soon()){u.textContent='단국대학교 학생팀';return}", '천안 준비 중: 머리말 시각·지연 표시 없음'),
        ("document.title=SITE_TITLE;", '창 이름 고정(캠퍼스와 무관 — 단국 학생자치 브리핑)'),
        ("tc.setAttribute('content',CAMPUS==='cheonan'?'#a68d5e':'#14284F')", '캠퍼스별 theme-color 갱신'),
        ("el.dataset.campusTxt.replace(/죽전/g,campusKo())", "이용 안내 문구의 '죽전' 캠퍼스 이름 치환"),
        ("document.querySelectorAll('h1 .ko').forEach(el=>{el.textContent=nm})", '머리말(h1) 제목만 캠퍼스 이름 치환(첫 화면은 단국 고정)'),
        ("onerror=\"this.closest('.i').classList.add('noimg')\"", '카드 사진 로드 실패 시 회색 자리 표시(onerror)'),
        ("onerror=\"this.closest('.dd').classList.add('noimg')\"", '상세 사진 로드 실패 시 회색 자리 표시(onerror)'),
    ):
        if need not in app:
            errs.append(f'app.js: {why} 없음 — {need}')
    if re.search(r"localStorage\.setItem\([^)]*campus", app, re.I):
        errs.append('app.js: 캠퍼스 선택을 localStorage에 저장함 — 마지막 선택은 저장하지 않는다(replaceState 주소만)')
    # 2026-12-25 #14506: 한 번 잠금 해제로 두 캠퍼스 — 캠퍼스별 세션 키·공유 키 백그라운드 복호화·탭 고정·0건 표시 제거·진행선·토스트 위치
    for _need, _why in (
        ("ETK_P='dku.et.unlocked.v1.'", '캠퍼스별 잠금 해제 세션 키 접두사(dku.et.unlocked.v1.)'),
        ("const etSKey=c=>ETK_P+(c||CAMPUS);", '캠퍼스별 세션 키 생성(etSKey)'),
        ("sessionStorage.setItem(etSKey('jukjeon'),_old)", '옛 키 dku.et.unlocked.v1 → 죽전 키 마이그레이션'),
        ("const otherCamp=c=>c==='cheonan'?'jukjeon':'cheonan';", '다른 캠퍼스 계산(otherCamp)'),
        ('async function etDecKey(enc,key){', '같은 Argon2id 키로 다른 캠퍼스 암호문 복호화(etDecKey — 키 1회 파생·파일별 iv)'),
        ("if(!enc||!ET_RAWKEY||!ENC||enc.s!==ENC.s)return null;", '다른 캠퍼스 백그라운드 복호화는 같은 salt일 때만(공유 키)'),
        ('function etWarmCampus(c){', '다른 캠퍼스 백그라운드 로드·복호화 캐시(etWarmCampus)'),
        ('const etWarmOther=()=>etWarmCampus(otherCamp(CAMPUS));', '잠금 해제 뒤 다른 캠퍼스 백그라운드 준비 호출(etWarmOther)'),
        ('async function etOtherReady(c){', '백그라운드 로드가 끝나기 전에 전환하면 그때 즉시 받아서 엶(etOtherReady)'),
        ('staffAfterUnlock();etWarmOther();', '잠금 해제 직후 다른 캠퍼스 백그라운드 복호화 시작'),
        ("delete UNLOCKED_BY[CAMPUS];delete UNLOCKED_BY[otherCamp(CAMPUS)]", '잠그기에서 두 캠퍼스 메모리 캐시 삭제'),
        ("for(const c of ['jukjeon','cheonan'])sessionStorage.removeItem(etSKey(c));sessionStorage.removeItem(ETK)", '잠그기에서 두 캠퍼스 세션 키·옛 키 삭제'),
        ("if(spb)spb.hidden=LOCKED;", '잠금 해제 시 특별 보고 탭 항상 표시(두 캠퍼스 5탭 고정)'),
        ("if(etTab)etTab.hidden=LOCKED;", '잠금 해제 시 업무 참고 탭 항상 표시(두 캠퍼스 5탭 고정)'),
        ("const tabSoon=k=>cheoC()&&((k==='everytime'&&etEmptyNow())||(k==='special'&&!T_.length));", "자료 없는 '준비 중' 탭 판별(tabSoon — 시각·지연 표시 없음)"),
        ("return rc>0?`<button type=\"button\" class=\"trule\" id=\"sp-rc\" aria-label=\"규정 확인 필요 ${rc}건, 첫 해당 사안으로 이동\">규정 확인 필요 ${rc}건</button>`:''};", '규정 확인 필요 0건 표시 제거(spRuleTxt는 rc>0일 때만 그림)'),
        ("if(!STAFF||!rc){rnb.hidden=true;rnb.innerHTML='';", '자치 소식 규정 확인 필터 버튼 0건일 때 숨김(0건 표시 제거)'),
        ("const v=V.includes(h)&&(h!='special'||T_.length||soon()||!LOCKED)?h:'feed';", '잠금 해제 시 특별 보고 탭(빈 안내)으로 이동 유지'),
        ('if(wasUnlocked)await etOtherReady(next);', '전환 시 다른 캠퍼스 자료 준비를 기다림(백그라운드 미완이면 즉시 로드)'),
        ("const _sb=b.closest('#csw');if(_sb){if(b.dataset.c&&b.dataset.c!==CAMPUS)switchCampus(b.dataset.c);return}", '두 칸 토글: 지금 캠퍼스가 아닌 칸 클릭 → switchCampus(클릭 칸)·지금 캠퍼스 칸은 아무것도 안 함'),
        ("const cswBtns=()=>{const b=cswEl();return b?[...b.querySelectorAll('button[data-c]')]:[]};", '두 칸 버튼 목록(cswBtns)'),
        ("const next=nextCampus||otherCamp(CAMPUS);", 'switchCampus(클릭 칸) 대상 캠퍼스 계산'),
        ("btns.forEach(x=>{x.disabled=true;x.setAttribute('aria-busy','true')});", '전환 중 두 칸 모두 disabled·aria-busy="true"'),
        ("btns.forEach(x=>{x.disabled=false;x.removeAttribute('aria-busy')});", '전환 끝나면 두 칸 disabled·aria-busy 해제'),
        ("sw.querySelectorAll('button[data-c]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.c===CAMPUS?'true':'false'));", '현재 캠퍼스에 맞춰 aria-pressed 갱신'),
        ("cswBtns().forEach(x=>{x.tabIndex=off?-1:0});", '숨김 상태에서 두 칸 탭 순서 제외'),
        ("requestAnimationFrame(()=>requestAnimationFrame(()=>document.documentElement.classList.add('csw-ready')));", '첫 화면에서는 토글 thumb가 미끄러지지 않게 csw-ready 지연'),
        ('const cswProg=on=>{const e=$(\'#csw-prog\');if(!e)return;', '머리말 아래 진행선(#csw-prog) 표시 함수'),
        ('cswProgT=setTimeout(()=>{cswProgT=null;const el=$(\'#csw-prog\');if(el)el.hidden=false},300)', '다른 캠퍼스 자료를 받는 중 0.3초 이상 걸릴 때만 진행선 표시'),
        ('await bootApp(B);', '캠퍼스 전환에서 앱 재구성 완료를 기다림(bootApp Promise)'),
        ("if(wasUnlocked&&LOCKED&&!['special','everytime'].includes(tabNow()))", '전환 뒤 잠금이면 같은 비밀번호로 열도록 비밀번호 창 연결'),
        ('try{B=JSON.parse(JSON.stringify(B))}catch(e){}', '캠퍼스 캐시(DATA_BY) 오염 방지 — 작업용 복사본으로 그림'),
    ):
        if _need not in app:
            errs.append(f'app.js: {_why} 없음 — {_need[:70]}')
    for _need, _why in (
        ('id="csw-prog" class="csw-prog" role="progressbar" aria-label="캠퍼스 자료 불러오는 중" hidden', '머리말 아래 얇은 진행선(#csw-prog)'),
    ):
        if _need not in idx:
            errs.append(f'index.html: {_why} 없음 — {_need}')
    for _need, _why in (
        ('.csw-toast{position:fixed;right:16px;bottom:calc(72px + env(safe-area-inset-bottom,0px));', '전환 토스트를 전환 버튼 바로 위에(휴대폰 right 16px·bottom 72px)'),
        ('@media(min-width:700px){.csw-toast{right:24px;bottom:76px}}', '전환 토스트 PC 위치(전환 버튼 바로 위 right 24px·bottom 76px)'),
        ('.csw-prog{position:absolute;left:0;right:0;bottom:-1px;height:2px;', '머리말 아래 얇은 진행선(.csw-prog 2px)'),
        ('background:var(--panel-ink);animation:cswprog', '진행선 색은 테마 변수 var(--panel-ink)(남색 리터럴 금지)'),
        ('.csw button:disabled{cursor:default;opacity:.6}', '전환 중 두 칸 disabled 모양'),
    ):
        if _need not in css:
            errs.append(f'styles.css: {_why} 없음 — {_need[:70]}')
    # 두 캠퍼스 잠금 암호문: 같은 비밀번호·같은 Argon2id salt·파라미터, 파일별 별도 iv(한 번 파생한 키로 둘 다 풀기)
    try:
        _je = json.load(open(os.path.join(HERE, 'staff-jukjeon.enc.json'), encoding='utf8'))
        _ce = json.load(open(os.path.join(HERE, 'staff-cheonan.enc.json'), encoding='utf8'))
        if _je.get('kdf') != 'argon2id' or _ce.get('kdf') != 'argon2id':
            errs.append('두 캠퍼스 잠금 암호문: kdf가 argon2id가 아님 — Argon2id·같은 salt·파라미터')
        if not _je.get('s') or _je.get('s') != _ce.get('s'):
            errs.append('두 캠퍼스 잠금 암호문: Argon2id salt가 다름 — 한 번 잠금 해제로 두 캠퍼스를 풀 수 없음(encrypt_et.py --campus cheonan으로 죽전 salt 공유 재암호화)')
        if not _je.get('iv') or not _ce.get('iv') or _je.get('iv') == _ce.get('iv'):
            errs.append('두 캠퍼스 잠금 암호문: 파일별 iv가 따로 있지 않음 — 각 파일 고유 랜덤 iv를 쓸 것')
    except Exception as exc:  # noqa: BLE001
        errs.append(f'두 캠퍼스 잠금 암호문 salt·iv 검사 실패: {exc}')
    for _ln in app.splitlines():
        _t = _ln.strip()
        if _t.startswith(('/*', '*')) or 'const C={' in _t or 'PRC={' in _t or 'theme-color' in _t:
            continue
        for _tok in ('#14284f', '#1d458f', '#1e3a8a', '#0f1f3d'):
            if _tok in _t.lower():
                errs.append(f'app.js: 테마 색 {_tok} 직접 지정 — var(--panel)·var(--blue)·var(--blue-dark) 등 변수를 쓸 것 ({_t[:60]})')
                break

    # ④ styles.css — 천안 라즈베리 테마·색 변수 치환·단계 딱지 고정·전환 버튼·지연 알약·여백·자리 표시
    for need, why in (
        ('html[data-campus="cheonan"]{--panel:#a68d5e;--panel-ink:#7a6440;--panel-dark:#8a744c;--blue:#7a6440;--blue-dark:#7a6440;--accent-sm:#1f2430;', '천안 샌드 골드 테마(--panel #a68d5e·--panel-ink #7a6440·--panel-dark #8a744c·--blue #7a6440·작은 강조 #1f2430)'),
        ('--panel:#14284f;--panel-ink:#14284f;--panel-dark:#0f1f3d;--blue-dark:#1e3a8a;--accent-sm:#1d458f;--hot:#b42a20;', '죽전 색 변수(--panel·--panel-ink·--panel-dark·--blue-dark·--accent-sm)'),
        ('.csw{position:fixed;right:16px;bottom:calc(20px + env(safe-area-inset-bottom,0px));z-index:40;display:inline-grid;grid-template-columns:1fr 1fr;align-items:center;gap:2px;box-sizing:border-box;padding:4px;border-radius:999px;border:1px solid #d6d9df;background:#fff;box-shadow:0 4px 14px rgba(0,0,0,.15);', '미니 토글 바깥 틀(휴대폰 위치·두 칸 그리드·칸 사이 2px·안쪽 여백 4px·테두리 1px #d6d9df·흰 바탕·그림자 0 4px 14px rgba(0,0,0,.15)·알약 999px)'),
        ('.csw::before{content:"";position:absolute;left:4px;top:4px;bottom:4px;width:calc(50% - 5px);border-radius:999px;background:#14284f;pointer-events:none}', '칠해진 칸 배경 알약(::before thumb) — 죽전 화면 남색 #14284f'),
        ('html.csw-ready .csw::before{transition:transform .2s ease,background-color .2s ease}', 'thumb 0.2초 슬라이드(움직임 줄이기에서는 전역 transition:none 규칙으로 즉시 이동)'),
        ('html[data-campus="cheonan"] .csw::before{transform:translateX(calc(100% + 2px));background:#a68d5e}', '천안 화면 thumb — 샌드 골드 #a68d5e로 옆 칸 이동(천안 남색 바탕 금지)'),
        ('.csw button{position:relative;z-index:1;display:inline-flex;align-items:center;justify-content:center;height:34px;min-width:44px;box-sizing:border-box;padding:0 14px;border:0;border-radius:999px;background:transparent;font-family:inherit;font-size:14px;font-weight:600;line-height:1;color:#7a6440;', "각 칸: 높이 34px·좌우 여백 14px·14px 600·알약·최소 너비 44px(천안 글자 #7a6440)"),
        ('.csw button[data-c="jukjeon"]{color:#14284f}', "죽전 칸 글자 #14284f(천안 화면에서도 글자에만 남색)"),
        ('.csw button[aria-pressed="true"]{color:#fff}', '칠해진 칸(aria-pressed=true) 글자 흰색'),
        ('.csw button::after{content:"";position:absolute;left:0;right:0;top:-5px;bottom:-5px;border-radius:999px}', '각 칸 누르는 영역 ::after 세로 ±5px 확장(높이 34+10=44px)'),
        ('.csw button:focus-visible{outline:2px solid var(--blue);outline-offset:2px}', '각 칸 키보드 초점 테두리'),
        ('.csw.csw-off{transform:translateY(calc(100% + 28px));opacity:0;pointer-events:none}', '토글 스크롤 숨김(.csw-off)'),
        ('@media(min-width:700px){.csw{right:24px;bottom:24px}}', '토글 PC 위치(right 24px·bottom 24px)'),
        ('#upd .late,.tref .late,body.unlocked header #upd .late{display:inline-flex;align-items:center;gap:3px;background:#fff;color:#b42a20;border:1px solid #e6b7b2;border-radius:999px;height:17px;box-sizing:border-box;', '업데이트 지연 알약(흰 바탕·빨간 글씨·알약·줄 높이 유지 17px)'),
        ('#upd .late::before,.tref .late::before{content:"!";display:inline-grid;place-items:center;width:12px;height:12px;border-radius:50%;background:#b42a20;color:#fff;', "지연 알약 앞 '!' 아이콘"),
        ('body.unlocked header #upd .late{color:#b42a20;border-color:#fff}', '업무용 머리말 위 지연 알약 가독성'),
        ('body{padding-bottom:calc(72px + env(safe-area-inset-bottom,0px))}', '페이지 맨 아래 72px 여백(가림 방지)'),
        ('.i.noimg{background:#e9ecef}', '사진 로드 실패 자리 표시(회색)'),
        ('.soon{', '천안 빈 탭 안내 상자(.soon)'),
        ('#v-feed.soononly aside,#v-feed.soononly .col>.q', '천안 자치 소식 0건일 때 필터·검색창·달력 숨김(soononly)'),
    ):
        if need not in css:
            errs.append(f'styles.css: {why} 없음 — {need}')
    # 단계 딱지 색 — 평시·긴급은 캠퍼스와 무관하게 고정(리터럴), 주의·관심은 캠퍼스 변수(--lv1-bg·--lv3-bg)로 교체
    for sel_, col_ in (('.lv.l0', '#b42318'), ('.lv.l2', '#f3f4f6'), ('.stg.s0', '#b42318'), ('.stg.s2', '#f3f4f6')):
        m_ = re.search(re.escape(sel_) + r'\{([^}]*)\}', css)
        if not m_ or ('background:' + col_) not in m_.group(1) or 'var(--' in m_.group(1):
            errs.append(f'styles.css: 단계 딱지 {sel_} 색이 캠퍼스와 무관하게 고정({col_})되어 있지 않음 — var()로 바꾸지 말 것')
    for sel_, var_ in (('.lv.l1', '--lv1-bg'), ('.stg.s1', '--lv1-bg'), ('#v-everytime .lv.l1', '--lv1-bg'),
                       ('.lv.l3', '--lv3-bg'), ('.stg.s3', '--lv3-bg'), ('#v-everytime .lv.l3', '--lv3-bg')):
        m_ = re.search(re.escape(sel_) + r'\{([^}]*)\}', css)
        if not m_ or ('background:var(' + var_ + ')') not in m_.group(1):
            errs.append(f'styles.css: 단계 딱지 {sel_} 바탕이 캠퍼스 변수 var({var_})가 아님 — 주의 #5e4d2c·관심 #f5eee2(천안)·#1d458f·#e7eefc(죽전)')
    for _ch_ in ('--lv1-bg:#5e4d2c;--lv1-fg:#fff;--lv1-bd:#5e4d2c;--lv3-bg:#f5eee2;--lv3-fg:#5e4d2c;--lv3-bd:#e9dcc5',
                 '--lv1-bg:#1d458f;--lv1-fg:#fff;--lv1-bd:#1d458f;--lv3-bg:#e7eefc;--lv3-fg:#1d458f;--lv3-bd:#c7d5f5'):
        if _ch_ not in css:
            errs.append(f'styles.css: 단계 딱지 캠퍼스 색 정의 없음 — {_ch_[:44]}…(천안 주의 #5e4d2c·관심 #f5eee2, 죽전 #1d458f·#e7eefc)')
    # 2026-12-25 천안 남색 바탕 금지 — 옛 라즈베리 색·주의/관심 색 변수·샌드 가독성 보완 규칙
    _cv = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    for _tok_ in ('#a3305f', '#82264c'):
        if _tok_ in _cv.lower():
            errs.append(f'styles.css: 옛 라즈베리 색 {_tok_} 남아 있음 — 천안 색은 샌드 골드(#a68d5e·#8a744c·#7a6440)로 교체')
    for _need_, _why_ in (
        ('html[data-campus="cheonan"] .sp .spl3 i.on{display:inline-block;background:#fff;color:#b45309', '천안: 샌드 바탕 위 노란 글씨(공식 추가 동향)를 흰 바탕 작은 상자로'),
        ('html[data-campus="cheonan"] body.unlocked header #upd,', '천안: 샌드 바탕 위 12px 이하 글씨 굵기 600 보완'),
        ('body.unlocked header{background:var(--panel)', '업무용 머리말이 캠퍼스 변수 var(--panel) 사용'),
    ):
        if _need_ not in css:
            errs.append(f'styles.css: {_why_} 규칙 없음 — {_need_[:60]}')
    # 천안 화면(잠금 전·후, 다섯 탭) 남색 계열 backgroundColor 0건 — 브라우저로 실측
    if not _DATA_ONLY:
        errs.extend(_cheonan_navy_bg_check())
        errs.extend(_campus_switch_scenarios())
        errs.extend(_csw_toggle_check())
        errs.extend(_share_link_check())
        errs.extend(_et_chart_check())
    # 색 변수 치환 — 테마 색(#14284f·#1d458f·#1e3a8a·#0f1f3d·#14284b) 직접 지정이 단계 딱지 밖에 남지 않았는지
    fixed_sel = ('.lv.l0', '.lv.l1', '.lv.l2', '.lv.l3', '.stg.s0', '.stg.s1', '.stg.s2', '.stg.s3',
                 '#v-everytime .lv.l1', '#v-everytime .lv.l3')
    _bad = 0
    _css_nc = re.sub(r'/\*.*?\*/', lambda m_: '\n' * m_.group(0).count('\n'), css, flags=re.S)
    for i_, ln_ in enumerate(_css_nc.splitlines(), 1):
        t_ = ln_.strip()
        if not t_ or t_.startswith(':root{') or t_.startswith('html[data-campus="cheonan"]{'):
            continue
        if any(t_.startswith(sel) for sel in fixed_sel) or '.csw' in t_:
            continue
        for tok in ('#14284f', '#1d458f', '#1e3a8a', '#0f1f3d', '#14284b'):
            if tok in t_.lower():
                _bad += 1
                if _bad <= 12:
                    errs.append(f'styles.css {i_}: 테마 색 {tok} 직접 지정 — var(--panel)·var(--panel-dark)·var(--blue)·var(--blue-dark) 변수로 쓸 것')
                break

    # ⑤ 게시물마다 대표 사진 assets/{id}.jpg 존재
    for _p in list(o_pub.get('posts') or []) + list((cj or {}).get('posts') or []):
        _id = str(_p.get('id') or '')
        _fp = os.path.join(HERE, 'assets', _id + '.jpg')
        if not _id or not os.path.exists(_fp) or os.path.getsize(_fp) < 1000:
            errs.append(f'게시물 사진: assets/{_id}.jpg 없음(또는 빈 파일) — 자치 소식 게시물 대표 사진을 받아 assets/에 넣을 것')

    # 양 캠퍼스 공동 딱지 — 천안 변수(--lv3-bg)로만(남색 리터럴 금지)
    _m_j = re.search(r'\.spjoint\{([^}]*)\}', css)
    if not _m_j:
        errs.append('styles.css: .spjoint(양 캠퍼스 공동 딱지) 규칙 없음')
    elif 'background:var(--lv3-bg)' not in _m_j.group(1):
        errs.append('styles.css: .spjoint 바탕이 var(--lv3-bg)가 아님 — 천안 샌드 색 변수로 둘 것')

    # ⑥ rule_facts.json campus 필드·천안 재학생 기준값
    try:
        _rf = json.load(open(os.path.join(HERE, 'rule_facts.json'), encoding='utf8'))
        for _r in (_rf.get('rules') or []):
            if _r.get('campus') not in ('common', 'jukjeon', 'cheonan', 'both'):
                errs.append(f'rule_facts.json rules[{_r.get("name")}]: campus 필드 없음 — 학교 규정 common, 학생회칙 jukjeon')
            if _r.get('name') == '학생회칙' and _r.get('campus') != 'jukjeon':
                errs.append('rule_facts.json: 학생회칙 campus는 jukjeon이어야 함(천안 회칙은 아직 없음)')
            if _r.get('name') in ('학칙', '학생생활 규정', '학생자치단체운영 규정') and _r.get('campus') != 'common':
                errs.append(f'rule_facts.json: {_r.get("name")} campus는 common이어야 함')
        for _e in (_rf.get('entries') or []):
            if _e.get('campus') not in ('common', 'jukjeon', 'cheonan', 'both'):
                errs.append(f'rule_facts.json entries[{_e.get("rule")} {_e.get("article")}]: campus 필드 없음')
        _pe2 = ((((_rf.get('enrollment') or {}).get('public') or {}).get('undergrad')) or {})
        if _pe2.get('jukjeon') != 11649 or _pe2.get('cheonan') != 10584:
            errs.append(f'rule_facts.json enrollment: jukjeon 11,649·cheonan 10,584 불일치 — {_pe2}')
    except Exception as exc:  # noqa: BLE001
        errs.append(f'rule_facts.json campus 검사 실패: {exc}')
    return errs
