# -*- coding: utf-8 -*-
"""29장 인스타그램 스토리·하이라이트 시험 운영 — 장별 검사 파일(2026-12-25 4차 최적화).

common.py 의 이름 공간에서 실행됩니다(공통 함수·자료 읽기는 common.py).
구획(# @@SEG)은 원래 실행 순서를 지키기 위한 것이며 common.SEGMENT_ORDER 가 차례로 실행합니다.
실행 입구: check_data.py(자료 검사) · check_full.py(자료+화면·코드).
"""

# @@SEG 1



# ── 2026-12-20 인스타그램 스토리·하이라이트 시험 운영 검사(WRITING-GUIDE.md 29장) ──
STORY_NOTICE = '원문은 게시 후 24시간 뒤 사라짐'
STORY_PUBLIC_FORBIDDEN_KEYS = {'story_quote', 'story_quotes', 'quote', 'quotes', 'story_text', 'original_text', 'raw_text', 'caption'}
STORY_CHANGE_RE = re.compile(r'^\s*\d{1,2}\.\d{1,2}\.\s*(?:스토리|자치 소식|언론|보도|게시물)\s*[—–-]\s*\S')
STORY_GUIDE_RULES = (
    '인스타그램 스토리·하이라이트 시험 운영 규칙(1~15번)',
    '원문은 게시 후 24시간 뒤 사라짐',
    '출처 표시·만료 스토리 숨김',
    '아예 그리지 않는다',
    '○○.○○. 스토리(또는 자치 소식) — 무엇이 어떻게 바뀜',
    '공개 data-jukjeon.js에는 스토리 원문 문구(story_quote)를 넣지 않는다',
    '스토리는 게시 후 24시간 동안만 자치 소식에 보이고, 이후에는 사라집니다.',
    '중요한 내용은 특별 보고 경과에 요약으로 남습니다',
)


def _story_refs_check(errs, where, v):
    refs = v.get('story_refs') if isinstance(v, dict) else None
    if not isinstance(refs, list) or not refs:
        errs.append(f'{where}: 출처 "스토리"가 있는데 story_refs(스토리 근거)가 없음')
        return
    for j, s in enumerate(refs):
        if not isinstance(s, dict):
            errs.append(f'{where} story_refs[{j}]: 객체여야 함')
            continue
        for k in ('at', 'checked_at', 'story_quote'):
            if not str(s.get(k) or '').strip():
                if k == 'checked_at':
                    errs.append(f'{where} story_refs[{j}]: 스토리 출처에 확인 시각(checked_at) 필수')
                elif k == 'story_quote':
                    errs.append(f'{where} story_refs[{j}]: 스토리 원문 문구(story_quote) 없음 — 확인 시각과 스토리에 적힌 글자를 staff_enc 안에만 기록')
                else:
                    errs.append(f'{where} story_refs[{j}]: 게시 시각(at) 없음')
        for k in ('at', 'checked_at'):
            val = str(s.get(k) or '').strip()
            if val and not re.match(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}', val):
                errs.append(f'{where} story_refs[{j}]: {k} 형식 오류 "{val}" — YYYY-MM-DDTHH:MM')
        q = str(s.get('story_quote') or '').strip()
        if q and len(q) < 4:
            errs.append(f'{where} story_refs[{j}]: story_quote가 너무 짧음("{q}")')


def _story_walk(x, path=''):
    if isinstance(x, dict):
        yield path, x
        for k, v in x.items():
            yield from _story_walk(v, f'{path}.{k}' if path else k)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from _story_walk(v, f'{path}[{i}]')


def check_story_trial():
    errs = []
    app = globals().get('_app', '') or open(os.path.join(HERE, 'app.js'), encoding='utf8').read() if os.path.exists(os.path.join(HERE, 'app.js')) else ''
    css = globals().get('_css', '') or open(os.path.join(HERE, 'styles.css'), encoding='utf8').read() if os.path.exists(os.path.join(HERE, 'styles.css')) else ''

    # ① 공개 data.js 평문에 스토리 원문 문구(story_quote 등) 금지
    pub = {k: v for k, v in o_pub.items() if k not in ('staff_enc', 'et_enc')}
    for path, d in _story_walk(pub):
        for k in d:
            if k in STORY_PUBLIC_FORBIDDEN_KEYS:
                errs.append(f'data.js 평문 {path + "." if path else ""}{k}: 스토리 원문 문구 필드 금지 — story_quote 등 원문 문구는 staff_enc 안에만 기록')
    stories = o_pub.get('stories')
    if not isinstance(stories, list):
        errs.append('data.js: 최상위 stories 배열 없음 — 스토리·하이라이트 시험 운영 저장 구조(stories[])가 필요')
    else:
        sids = set()
        for i, s in enumerate(stories):
            if not isinstance(s, dict):
                errs.append(f'data.js stories[{i}]: 객체여야 함')
                continue
            for k in ('id', 'at', 'acc', 'sum'):
                if not s.get(k):
                    errs.append(f'data.js stories[{i}]: 필수 필드 {k} 없음')
            sid = str(s.get('id') or '')
            if sid:
                if sid in sids:
                    errs.append(f'data.js stories[{i}]: id 중복 "{sid}"')
                sids.add(sid)
            at = str(s.get('at') or '')
            if at and not re.match(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}', at):
                errs.append(f'data.js stories[{i}]: at 형식 오류 "{at}" — YYYY-MM-DDTHH:MM')
            acc = s.get('acc')
            if acc is not None and (not isinstance(acc, list) or not acc or any(not isinstance(a, str) or not a for a in acc)):
                errs.append(f'data.js stories[{i}]: acc는 계정 핸들 배열이어야 함')

    # ② 특별 보고 스토리 출처: 확인 시각(checked_at)·게시 시각(at)·원문 문구(story_quote) 필수(staff_enc 안)
    sp = STAFF_PAYLOAD.get('special') if isinstance(STAFF_PAYLOAD, dict) else None
    if isinstance(sp, dict):
        for t in sp.get('topics') or []:
            if not isinstance(t, dict):
                continue
            R = t.get('report') if isinstance(t.get('report'), dict) else {}
            if not R:
                continue
            name = t.get('short') or t.get('title') or t.get('key') or '?'
            for fld, lab in (('situation', '상황'), ('opinion', '여론'), ('rule', '규정')):
                v = R.get(fld)
                if isinstance(v, dict) and '스토리' in (v.get('src') or []):
                    _story_refs_check(errs, f'특별 보고 "{name}" {lab} 줄', v)
                elif isinstance(v, dict) and v.get('story_refs'):
                    errs.append(f'특별 보고 "{name}" {lab} 줄: story_refs가 있으나 src에 "스토리" 출처 딱지가 없음')
            D = R.get('detail') if isinstance(R.get('detail'), dict) else {}
            for i, x in enumerate(D.get('timeline') or []):
                if not isinstance(x, dict):
                    continue
                if '스토리' in (x.get('src') or []):
                    _story_refs_check(errs, f'특별 보고 "{name}" 통합 경과 {i + 1}번째', x)
                elif x.get('story_refs'):
                    errs.append(f'특별 보고 "{name}" 통합 경과 {i + 1}번째: story_refs가 있으나 src에 "스토리" 출처 딱지가 없음')
            # ③ 내용 변동(change_note)이 있으면 통합 경과에 '○○.○○. 스토리(또는 자치 소식) — 무엇이 어떻게 바뀜' 한 줄 필수
            cn = R.get('change_note')
            if isinstance(cn, str) and cn.strip():
                TL = D.get('timeline') if isinstance(D.get('timeline'), list) else []
                if not any(isinstance(x, dict) and STORY_CHANGE_RE.search(str(x.get('text') or '')) for x in TL):
                    errs.append(f'특별 보고 "{name}": 변동(change_note="{cn.strip()[:24]}")이 있는데 통합 경과에 "○○.○○. 스토리(또는 자치 소식) — 무엇이 어떻게 바뀜" 한 줄이 없음')

    # ④ 화면·지침 규칙(정적)
    for need, why in [
        ('const ST_EXP_MS=24*3600*1000;', '스토리 만료 기준 24시간(ST_EXP_MS)'),
        ('s.expired===true', '스토리 만료 플래그(expired===true) 처리(stExpired)'),
        ('원문은 게시 후 24시간 뒤 사라짐', '자치 소식 스토리 카드 안내 문구'),
        ('const stCard=', '자치 소식 스토리 카드(stCard)'),
        ('class="tag sttag"', "스토리 카드 '스토리' 딱지(.sttag)"),
        ('const stExpired=s=>', '스토리 만료 판정(stExpired)'),
        ('const sprStoryRef=s=>', '특별 보고 스토리 출처 줄 렌더러(sprStoryRef)'),
        ("const stRefTxt=s=>`${srcLabel('스토리')} · 게시 ${stWhen(s)} 확인 · 원문 보기`;", "스토리 출처 표시 '인스타그램 스토리 · 게시 ○○.○○. ○○:○○ 확인 · 원문 보기' 형식(srcLabel('스토리'))"),
        ('const sprStoryRefs=v=>', '특별 보고 story_refs 렌더러(sprStoryRefs)'),
        ('const sprStoryLive=s=>', '스토리 원문 생존 판정(sprStoryLive: 만료·주소 없음 제외)'),
        ('class="sprmore" aria-expanded="false" data-n="${live.length}">· 원문 ${live.length}건 ›</button>', "특별 보고 스토리 원문 '· 원문 ○건 ›' 한 줄 접힘 버튼"),
        ("const live=L.filter(sprStoryLive);\n if(!live.length)return '';", "모두 만료된 스토리 근거 줄은 아무것도 표시하지 않음(sprStoryRefs: !live.length → '')"),
        ("s=>!stExpired(s)&&!ruleOnly&&cat=='전체'", "자치 소식 스토리 목록에서 만료 스토리 제외(SS filter !stExpired(s))"),
        ("const stHay=s=>stExpired(s)?'':", "스토리 검색(stHay)에서 만료 스토리 제외"),
        ('const stNextExp=', '가장 먼저 만료되는 스토리 시각 계산(stNextExp)'),
        ('2147483647', '32비트 setTimeout 상한(2147483647ms) 절단'),
        ('ST_TMR=setTimeout(stCheck,d)', '가장 먼저 만료되는 시각에 다시 그리는 타이머(stArm → setTimeout(stCheck))'),
        ('const stRefresh=()=>', '만료 확인 뒤 다시 그리기(stRefresh)'),
        ('const stVis=()=>{if(!document.hidden)stRefresh()};', '탭이 다시 보일 때 만료 확인(visibilitychange → stVis)'),
        ("document.addEventListener('visibilitychange',()=>{if(!document.hidden){stale();stVis()}});", "visibilitychange 핸들러에서 stVis 호출"),
        ('ST_LIVEK=stLiveKey();stArm();', 'feed()에서 살아 있는 스토리 기준·타이머 갱신(ST_LIVEK·stArm)'),
        ('sprMeta(sprTags(x),sprStoryRefs(x))', '통합 경과 항목의 스토리 출처 줄(sprStoryRefs(x), 한 덩어리 .sprmeta)'),
        ('srf=sprStoryRefs(v)', '핵심 3줄의 스토리 출처 줄(sprStoryRefs(v))'),
        ("R.change_note?('공식 변동: '+rpt(R.change_note)):spStatLabel(t)", '카카오톡 보고 (공식 변동: 무엇) 표시(report.change_note)'),
        # 2026-12-20 스토리 회색 바탕 카드 가로 넘기기 개편(#10965 · 18:xx #11085)
        ('건 · 옆으로 넘겨 보기', '스토리 묶음 제목(스토리 ○건 · 옆으로 넘겨 보기)'),
        ('<div class="stlist', '스토리 가로 넘기기 목록(.stlist)'),
        ('const stOrg=s=>', '스토리 기구명 표시(stOrg)'),
        ('개 기구', "여러 기구 '○개 기구' 표시"),
        ('const stLeftTxt=s=>', '스토리 남은 시간 계산(stLeftTxt)'),
        ("return '곧 사라짐';", "스토리 1시간 미만 '곧 사라짐' 표시"),
        ('aria-label="${E(aria)}"', '스토리 카드 화면 읽기용 aria-label'),
        ('스토리 ${n||1}건 중 ${i+1}번째', "스토리 '○건 중 ○번째' 화면 읽기 표시"),
        ('<article class="stc" tabindex="0"', 'url 없는 스토리 카드 키보드 접근(article tabindex="0")'),
        ('class="sts"', '스토리 요약 클래스(.sts)'),
        ('class="stf"', '스토리 하단 남은 시간 줄(.stf)'),
    ]:
        if need not in app:
            errs.append(f'app.js: 스토리 시험 운영 요소 없음 — {why} ({need})')
    # 만료 스토리 숨김(정적): 자치 소식 목록은 !stExpired(s)로 거르고, 근거 줄은 살아 있는 스토리만 센다(모두 만료면 '').
    mref = re.search(r'const sprStoryRef=s=>([^\n]*);', app)
    if not mref or '<a class="spsref"' not in mref.group(1):
        errs.append('app.js: sprStoryRef가 살아 있는 스토리 원문 링크(<a class="spsref">)를 렌더링하지 않음')
    mrefs = re.search(r'const sprStoryRefs=v=>\{([^\n]*\n[^\n]*\n[^\n]*\n[^\n]*)\};', app)
    if not mrefs or 'L.filter(sprStoryLive)' not in mrefs.group(1) or "if(!live.length)return '';" not in mrefs.group(1) or 'live.map(sprStoryRef)' not in mrefs.group(1):
        errs.append("app.js: sprStoryRefs가 살아 있는 스토리만 세고 모두 만료되면 아무것도 표시하지 않는 분기(live=L.filter(sprStoryLive); if(!live.length)return '';)로 되어 있지 않음")
    if '원문 만료' in app:
        errs.append("app.js: 화면·카카오톡 보고에 '원문 만료' 문구가 남아 있음 — 만료 스토리는 자치 소식에서 숨기고 근거 줄·카톡에는 쓰지 않음")
    if isinstance(STAFF_PAYLOAD, dict) and '원문 만료' in json.dumps(STAFF_PAYLOAD, ensure_ascii=False):
        errs.append("staff_enc(특별 보고·업무 참고 자료): '원문 만료' 문구가 남아 있음 — 카카오톡·상세 보고에 그대로 나옴")
    if '원문 만료' in json.dumps(o_pub.get('stories') or [], ensure_ascii=False):
        errs.append("data.js stories[]: '원문 만료' 문구가 남아 있음")
    mcard = re.search(r'const stCard=\(([^)]*)\)=>\{([^\n]*)\};', app)
    if not mcard or 'const exp=stExpired(s)' not in mcard.group(2) or 'lk=!exp&&s.url' not in mcard.group(2):
        errs.append('app.js: stCard가 만료된 스토리에는 링크(<a>)를 걸지 않는 분기(!exp && url)로 되어 있지 않음')
    if 'visibilitychange' not in app or 'stVis' not in app:
        errs.append('app.js: 탭이 다시 보일 때 만료 스토리를 다시 그리는 visibilitychange 처리가 없음')
    # CSS: 옅은 회색 바탕 카드(var(--soft)·border:0·10px·hover #eeeff1·15.5px/14px/12.5px)·가로 넘기기·색 통일(#8a4a64)·높이/하단 정렬
    for need, why in [
        ('.stlist{display:flex', '스토리 가로 넘기기 목록(.stlist display:flex)'),
        ('overflow-x:auto', '스토리 가로 스크롤(overflow-x:auto)'),
        ('scroll-snap-type:x mandatory', '스토리 가로 스크롤 스냅(scroll-snap-type:x mandatory)'),
        ('scrollbar-width:none', '스토리 스크롤 막대 숨김(scrollbar-width:none)'),
        ('.stlist::-webkit-scrollbar{display:none}', '스토리 스크롤 막대 숨김(::-webkit-scrollbar)'),
        ('flex:0 0 78%', '스토리 카드 폭 78%(flex:0 0 78%)'),
        ('scroll-snap-align:start', '스토리 카드 스냅 정렬(scroll-snap-align:start)'),
        ('.stlist.n1 .stc{flex:0 0 100%}', '스토리 1건일 때 꽉 찬 폭(100%)'),
        ('@media(min-width:761px){', '넓은 화면 3열 전환(@media(min-width:761px))'),
        ('grid-template-columns:repeat(3,minmax(0,1fr))', '넓은 화면 한 줄 3개(grid 3열)'),
        ('background:var(--soft)', '스토리 카드 옅은 회색 바탕(background:var(--soft) #f5f5f6)'),
        ('border:0', '스토리 카드 테두리 없음(border:0)'),
        ('border-radius:10px', '스토리 카드 모서리(border-radius:10px)'),
        ('padding:12px 13px 11px', '스토리 카드 안쪽 여백(padding:12px 13px 11px)'),
        ('a.stc:hover,a.stc:active{background:#eeeff1}', '스토리 카드 hover 바탕(a.stc:hover,a.stc:active → #eeeff1)'),
        ('font-size:15.5px', '스토리 제목 15.5px(font-size:15.5px)'),
        ('margin:6px 0 4px', '스토리 제목 위아래 여백(margin:6px 0 4px)'),
        ('.sttag{color:#8a4a64', "스토리 딱지 색(#8a4a64)"),
        ('.str{color:#8a4a64', '남은 시간 글자 색(#8a4a64)'),
        ('-webkit-line-clamp:2', '스토리 제목 2줄 제한(-webkit-line-clamp:2)'),
        ('-webkit-line-clamp:3', '스토리 요약 3줄 제한(-webkit-line-clamp:3)'),
        ('margin-top:auto', '스토리 하단 정렬(margin-top:auto)'),
        ('align-items:stretch', '스토리 카드 높이 통일(align-items:stretch)'),
        ('flex-direction:column', '스토리 카드 세로 배치(flex-direction:column)'),
    ]:
        if need not in css:
            errs.append(f'styles.css: 스토리 회색 바탕 카드 개편 요소 없음 — {why} ({need})')
    # 카드 규칙별 정확한 값(다른 선택자의 같은 문자열에 걸리지 않게 선택자 단위로 확인)
    _stc_m = re.search(r'(?m)^\.stc\{([^}]*)\}', css)
    if not _stc_m or not all(x in _stc_m.group(1) for x in ('background:var(--soft)', 'border:0', 'border-radius:10px', 'padding:12px 13px 11px')):
        errs.append('styles.css: 스토리 카드 모양(옅은 회색 바탕 var(--soft)·테두리 없음 border:0·모서리 10px·안쪽 여백 12px 13px 11px) 아님')
    if not re.search(r'a\.stc:hover[^{]*\{[^}]*background:#eeeff1', css):
        errs.append('styles.css: 스토리 카드 hover 바탕(#eeeff1) 규칙 없음 — a.stc:hover,a.stc:active{background:#eeeff1}')
    _stb_m = re.search(r'(?m)^\.stc b\{([^}]*)\}', css)
    if not _stb_m or 'font-size:15.5px' not in _stb_m.group(1) or 'margin:6px 0 4px' not in _stb_m.group(1):
        errs.append('styles.css: 스토리 제목 15.5px·여백 6px 0 4px(.stc b) 아님')
    _sts_m = re.search(r'(?m)^\.sts\{([^}]*)\}', css)
    if not _sts_m or 'font-size:var(--fs-sub)' not in _sts_m.group(1) or 'line-height:1.5' not in _sts_m.group(1):
        errs.append('styles.css: 스토리 요약 14px(--fs-sub)·줄 간격 1.5(.sts) 아님')
    _stk_m = re.search(r'(?m)^\.stk\{([^}]*)\}', css)
    _stf_m = re.search(r'(?m)^\.stf\{([^}]*)\}', css)
    if not _stk_m or 'font-size:var(--fs-meta)' not in _stk_m.group(1) or not _stf_m or 'font-size:var(--fs-meta)' not in _stf_m.group(1):
        errs.append('styles.css: 스토리 딱지(.stk)·남은 시간(.stf) 글자 12.5px(--fs-meta) 아님')
    if not re.search(r'#v-special \.tp \.sprmore\{[^}]*white-space:nowrap', css):
        errs.append('styles.css: 스토리 원문 접힘 버튼(.sprmore) 줄바꿈 방지(white-space:nowrap) 없음')
    if 'spsrc-story' in css or 'spsrc-feed' in css or 'spsrc-press' in css or 'spsrc-et' in css or 'spsrc-rule' in css:
        errs.append('styles.css: 옛 색깔 출처 딱지(.spsrc-*) 규칙이 남아 있음 — F안은 문장 끝 회색 글자(.spsrc #8a909b)')
    if '#b4316b' in app or '#b4316b' in css:
        errs.append('스토리 색 통일 위반: 옛 스토리 색(#b4316b)이 app.js 또는 styles.css에 남아 있음 — #8a4a64로 통일')
    _gd = _guide_text()
    for _gs in STORY_GUIDE_RULES:
        if _gs not in _gd:
            errs.append(f'WRITING-GUIDE.md: 인스타그램 스토리·하이라이트 시험 운영 규칙 없음 — {_gs}')

    # ⑤ 실제 화면 구동 검증(Playwright): 만료 스토리 카드·출처 줄에 <a>가 없고, 살아 있는 스토리에는 링크가 걸린다
    if not errs and not _DATA_ONLY:
        try:
            errs.extend(_story_dom_check())
        except Exception as exc:  # noqa: BLE001
            errs.append(f'스토리 화면 검증 실행 중 오류: {exc}')
    return errs


def _story_dom_enc(payload):
    """스토리 화면 검증용 staff_enc 암호문(앱과 같은 비밀번호·Argon2id) — 실제 잠금 해제 흐름을 그대로 구동한다."""
    import base64 as _b64y
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    salt = os.urandom(16); iv = os.urandom(12)
    try:
        from argon2.low_level import Type, hash_secret_raw
        key = hash_secret_raw(secret=_pw.encode('utf-8'), salt=salt, time_cost=3, memory_cost=65536,
                              parallelism=1, hash_len=32, type=Type.ID)
    except ImportError:
        from cryptography.hazmat.primitives.kdf.argon2 import Argon2id
        key = Argon2id(salt=salt, length=32, iterations=3, lanes=1, memory_cost=65536).derive(_pw.encode('utf-8'))
    ct = AESGCM(key).encrypt(iv, json.dumps(payload, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), None)
    return {'kdf': 'argon2id', 's': _b64y.b64encode(salt).decode('ascii'), 'iv': _b64y.b64encode(iv).decode('ascii'), 'ct': _b64y.b64encode(ct).decode('ascii')}


def _story_dom_check():
    errs = []
    try:
        from playwright.sync_api import sync_playwright
    except Exception as exc:  # noqa: BLE001
        return [f'스토리 화면 검증: Playwright를 불러오지 못해 실행할 수 없음 — {exc}']
    import copy as _copy, functools as _ft, http.server as _hs, socketserver as _ss, threading as _th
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
    _url = f'http://127.0.0.1:{_port}/index.html'
    try:
        base = _copy.deepcopy({k: v for k, v in o.items() if k not in ('et_enc', 'staff_enc')})
        kst = datetime.timezone(datetime.timedelta(hours=9))
        now = datetime.datetime.now(kst)
        now_s = now.strftime('%Y-%m-%dT%H:%M')
        live_at = (now - datetime.timedelta(hours=2)).strftime('%Y-%m-%dT%H:%M')
        live2_at = (now - datetime.timedelta(hours=3)).strftime('%Y-%m-%dT%H:%M')
        live3_at = (now - datetime.timedelta(hours=4)).strftime('%Y-%m-%dT%H:%M')
        old_at = (now - datetime.timedelta(days=3)).strftime('%Y-%m-%dT%H:%M')
        old30_at = (now - datetime.timedelta(hours=30)).strftime('%Y-%m-%dT%H:%M')
        acc0 = (o_pub.get('meta') or {}).get('accounts') or [{'h': 'dku_loud'}]
        h0 = acc0[0].get('h') if isinstance(acc0[0], dict) else 'dku_loud'
        h0 = str(h0)
        # 살아 있는 스토리 3건 + 만료 스토리 2건(expired:true 1건, 플래그 없이 30시간 경과 1건)
        base['stories'] = [
            {'id': '_st_live', 'acc': [h0], 'at': live_at, 'checked_at': now_s, 'kind': '스토리', 'title': '스토리 테스트(공지)', 'sum': '테스트용 공지성 스토리 요약', 'url': 'https://www.instagram.com/stories/' + h0 + '/1/'},
            {'id': '_st_live2', 'acc': [h0], 'at': live2_at, 'checked_at': now_s, 'kind': '스토리', 'title': '스토리 테스트 두 번째', 'sum': '살아 있는 스토리 두 번째 요약', 'url': 'https://www.instagram.com/stories/' + h0 + '/4/'},
            {'id': '_st_live3', 'acc': [h0], 'at': live3_at, 'checked_at': now_s, 'kind': '스토리', 'title': '스토리 테스트 세 번째', 'sum': '살아 있는 스토리 세 번째 요약', 'url': 'https://www.instagram.com/stories/' + h0 + '/5/'},
            {'id': '_st_exp', 'acc': [h0], 'at': old_at, 'checked_at': now_s, 'kind': '스토리', 'title': '만료 스토리 테스트', 'sum': '만료된 스토리는 자치 소식에 그리지 않음', 'url': 'https://www.instagram.com/stories/' + h0 + '/2/', 'expired': True},
            {'id': '_st_old', 'acc': [h0], 'at': old30_at, 'checked_at': now_s, 'kind': '하이라이트', 'title': '24시간 경과 스토리 테스트', 'sum': '플래그 없이 24시간이 지난 스토리', 'url': 'https://www.instagram.com/stories/' + h0 + '/3/'},
        ]
        # 특별 보고 스토리 출처 줄 검증: staff 페이로드 사본에 story_refs(살아 있는 것+만료 / 통합 경과는 만료만)를 넣어 같은 비밀번호로 다시 잠근다.
        sp_test = False
        if isinstance(STAFF_PAYLOAD, dict) and _pw:
            pay = _copy.deepcopy(STAFF_PAYLOAD)
            sp = pay.get('special') if isinstance(pay.get('special'), dict) else {}
            topics = sp.get('topics') if isinstance(sp.get('topics'), list) else []
            if topics and isinstance(topics[0], dict):
                R0 = topics[0].setdefault('report', {}) if isinstance(topics[0].setdefault('report', {}), dict) else {}
                sit = R0.get('situation') if isinstance(R0.get('situation'), dict) else {'text': '테스트 상황 줄', 'src': ['스토리']}
                sit['text'] = sit.get('text') or '테스트 상황 줄'
                if not isinstance(sit.get('src'), list): sit['src'] = ['스토리']
                if '스토리' not in sit['src']: sit['src'].append('스토리')
                sit['story_refs'] = [
                    {'acc': h0, 'at': live_at, 'checked_at': now_s, 'url': 'https://www.instagram.com/stories/' + h0 + '/11/', 'story_quote': '테스트 스토리 원문 문구'},
                    {'acc': h0, 'at': old_at, 'checked_at': now_s, 'url': 'https://www.instagram.com/stories/' + h0 + '/12/', 'expired': True, 'story_quote': '만료된 스토리 원문 문구'},
                ]
                R0['situation'] = sit
                D0 = R0.get('detail') if isinstance(R0.get('detail'), dict) else {}
                TL0 = D0.get('timeline') if isinstance(D0.get('timeline'), list) else []
                if TL0 and isinstance(TL0[0], dict):
                    if not isinstance(TL0[0].get('src'), list): TL0[0]['src'] = []
                    if '스토리' not in TL0[0]['src']: TL0[0]['src'].append('스토리')
                    TL0[0]['story_refs'] = [
                        {'acc': h0, 'at': old_at, 'checked_at': now_s, 'url': 'https://www.instagram.com/stories/' + h0 + '/13/', 'story_quote': '만료된 타임라인 스토리 문구'},
                    ]
                base['staff_enc'] = _story_dom_enc(pay)
                sp_test = True
        body = 'window.BRIEFING_DATA = ' + json.dumps(base, ensure_ascii=False, separators=(',', ':')) + ';'
        payload = {'body': body}
        res = {}
        with sync_playwright() as p:
            kw = {}
            if _chrome: kw['executable_path'] = _chrome
            if _env.get('LD_LIBRARY_PATH'): kw['env'] = _env
            br = ctx = pg = None
            try:
                br = p.chromium.launch(**kw)
                ctx = br.new_context(viewport={'width': 1280, 'height': 900})
                pg = ctx.new_page()
            except Exception:
                try:
                    if ctx: ctx.close()
                    if br: br.close()
                except Exception:
                    pass
                br = p.chromium.launch(**kw, args=['--no-sandbox', '--disable-dev-shm-usage', '--disable-gpu', '--single-process'])
                ctx = br.new_context(viewport={'width': 1280, 'height': 900})
                pg = ctx.new_page()
            pg.route('**/data-jukjeon.js*', lambda r: r.fulfill(status=200, content_type='application/javascript; charset=utf-8', body=payload['body'], headers={'Cache-Control': 'no-store'}))
            pg.route('**/assets/**', lambda r: r.abort())
            # 가장 먼저 만료되는 스토리 시각에 거는 긴 setTimeout을 잡아 두는 시험용 감시(1시간 초과만 기록)
            pg.add_init_script("(() => { const oST = window.setTimeout; window.__STLONG = []; window.setTimeout = function(fn, ms) { if (ms > 3600000 && typeof fn === 'function') window.__STLONG.push({fn: fn, ms: ms}); return oST.apply(window, arguments); }; })();")
            pg.goto(_url + '?st=1', wait_until='domcontentloaded', timeout=20000)
            pg.wait_for_timeout(400)
            res = pg.evaluate("""() => {
              const out = {n: 0, lives: [], exp: false, old: false, notice: 0, head: '', cards: [], desk: null, secExists: false, stText: '', expWord: false, tmrMs: []};
              const cs = document.querySelectorAll('#v-feed .stc');
              out.n = cs.length;
              out.secExists = !!document.querySelector('#v-feed .stsec');
              out.head = ((document.querySelector('#v-feed .stsec h2') || {}).textContent || '').replace(/\\s+/g, ' ').trim();
              out.stText = ((document.querySelector('#st') || {}).textContent || '').replace(/\\s+/g, ' ').trim();
              out.expWord = document.body.textContent.includes('원문 만료');
              out.tmrMs = (window.__STLONG || []).filter(x => x.ms > 19 * 3600 * 1000 && x.ms <= 24 * 3600 * 1000 + 5000).map(x => x.ms);
              out.cards = [...cs].map(c => ({tag: c.tagName, aria: c.getAttribute('aria-label') || '', tabindex: c.getAttribute('tabindex') || ''}));
              for (const c of cs) {
                const t = c.querySelector('b') ? c.querySelector('b').textContent : '';
                const o = {tag: c.tagName, href: (c.getAttribute && c.getAttribute('href')) || '', a: !!c.querySelector('a') || c.tagName === 'A', text: c.textContent || '', aria: c.getAttribute('aria-label') || '', tabindex: c.getAttribute('tabindex') || ''};
                if (t.includes('만료 스토리')) out.exp = true;
                else if (t.includes('24시간 경과')) out.old = true;
                else if (t.includes('스토리 테스트')) out.lives.push(o);
              }
              out.notice = [...document.querySelectorAll('#v-feed .stc .stn')].filter(e => (e.textContent || '').includes('원문은 게시 후 24시간 뒤 사라짐')).length;
              const L = document.querySelector('#v-feed .stlist'), c0 = L ? L.querySelector('.stc') : null;
              if (L && c0) {
                const ls = getComputedStyle(L), cc = getComputedStyle(c0), b = c0.querySelector('b'), sts = c0.querySelector('.sts'), stf = c0.querySelector('.stf');
                const sc = getComputedStyle(b), ss = getComputedStyle(sts), sf = getComputedStyle(stf);
                const c0r = c0.getBoundingClientRect();
                out.desk = {display: ls.display, cols: ls.gridTemplateColumns.split(' ').filter(Boolean).length,
                  heights: [...L.querySelectorAll('.stc')].map(c => Math.round(c.getBoundingClientRect().height)),
                  tops: [...L.querySelectorAll('.stc')].map(c => Math.round(c.getBoundingClientRect().top)),
                  footGap: [...L.querySelectorAll('.stc')].map(c => Math.round(c.getBoundingClientRect().bottom - c.querySelector('.stf').getBoundingClientRect().bottom)),
                  borderW: cc.borderTopWidth, borderS: cc.borderTopStyle, borderC: cc.borderTopColor, radius: cc.borderRadius, bg: cc.backgroundColor,
                  bFs: sc.fontSize, bMt: sc.marginTop, bMb: sc.marginBottom, sFs: ss.fontSize, sLh: ss.lineHeight, pad: cc.padding,
                  kFs: getComputedStyle(c0.querySelector('.stk')).fontSize, fFs: sf.fontSize,
                  tagColor: getComputedStyle(document.querySelector('#v-feed .sttag')).color, strColor: getComputedStyle(document.querySelector('#v-feed .str')).color,
                  clampB: sc.webkitLineClamp, clampS: ss.webkitLineClamp, fwStr: getComputedStyle(document.querySelector('#v-feed .str')).fontWeight,
                  dir: cc.flexDirection, mtAuto: sf.marginTop, footBottomOK: c0r.bottom - stf.getBoundingClientRect().bottom <= 22};
              }
              return out;
            }""")
            try:
                pg.hover('#v-feed .stlist a.stc', timeout=3000)
                pg.wait_for_timeout(150)
                res['hoverBg'] = pg.evaluate("() => { const c = document.querySelector('#v-feed .stlist a.stc'); return c ? getComputedStyle(c).backgroundColor : null; }")
                pg.mouse.move(0, 0)
            except Exception as _he:  # noqa: BLE001
                res['hoverBg'] = None
                errs.append(f'스토리 화면 검증: 카드 hover 확인 실패 — {str(_he)[:80]}')
            pg.set_viewport_size({'width': 344, 'height': 760})
            pg.wait_for_timeout(300)
            res['mobile'] = pg.evaluate("""() => {
              const L = document.querySelector('#v-feed .stlist'), cs = L ? [...L.querySelectorAll('.stc')] : [], ls = L ? getComputedStyle(L) : {}, r = L ? L.getBoundingClientRect() : {left: 0, right: 0};
              if (!L || !cs.length) return {};
              const padL = parseFloat(ls.paddingLeft) || 0, padR = parseFloat(ls.paddingRight) || 0, cw = L.clientWidth - padL - padR;
              const c0 = cs[0].getBoundingClientRect(), c1 = cs[1] ? cs[1].getBoundingClientRect() : null;
              return {display: ls.display, overflowX: ls.overflowX, snap: ls.scrollSnapType, sbWidth: ls.scrollbarWidth,
                align: getComputedStyle(cs[0]).scrollSnapAlign, ratio: +(c0.width / cw).toFixed(3),
                scrollW: L.scrollWidth, clientW: L.clientWidth, peek: c1 ? Math.round(r.right - c1.left) : 0,
                sbHeight: L.offsetHeight - L.clientHeight, hscroll: document.documentElement.scrollWidth - innerWidth};
            }""")
            pg.evaluate("""() => { const L = document.querySelector('#v-feed .stlist'); if (L && L.querySelector('.stc')) L.scrollLeft = Math.round(L.querySelector('.stc').getBoundingClientRect().width + 40); }""")
            pg.wait_for_timeout(450)
            res['mobileScroll'] = pg.evaluate("""() => {
              const L = document.querySelector('#v-feed .stlist'), cs = L ? [...L.querySelectorAll('.stc')] : [], ls = L ? getComputedStyle(L) : {}, r = L ? L.getBoundingClientRect() : {left: 0};
              if (!L || cs.length < 2) return {};
              const c1 = cs[1].getBoundingClientRect();
              return {scrollLeft: Math.round(L.scrollLeft), snapDiff: Math.round((c1.left - (r.left + (parseFloat(ls.paddingLeft) || 0))) * 10) / 10};
            }""")
            pg.set_viewport_size({'width': 1280, 'height': 900})
            if sp_test:
                try:
                    pg.click('#lock')
                    pg.wait_for_selector('#lock-pw', timeout=5000)
                    pg.fill('#lock-pw', _pw)
                    pg.click('#lock-f button[type=submit]')
                    pg.wait_for_selector('#v-special .spsref', state='attached', timeout=15000)
                    pg.wait_for_timeout(200)
                    res['sp'] = pg.evaluate("""() => {
                      const q = s => [...document.querySelectorAll(s)].map(e => ({tag: e.tagName, href: e.getAttribute('href') || '', text: (e.textContent || '').trim(), cls: e.className || ''}));
                      const sit = [...document.querySelectorAll('#v-special .spr')].find(r => ((r.querySelector('dt') || {}).textContent || '').trim() === '상황');
                      const more = sit ? sit.querySelector('.sprmore') : null;
                      const box = sit ? sit.querySelector('.sprefs') : null;
                      const src = sit ? sit.querySelector('.spsrc') : null;
                      const meta = sit ? sit.querySelector('.sprmeta') : null;
                      let metaBox = null;
                      if (meta && src && more) {
                        const ms = getComputedStyle(meta), mr = meta.getBoundingClientRect(), sr = src.getBoundingClientRect(), br = more.getBoundingClientRect(), dd = sit.querySelector('dd'), dr = dd.getBoundingClientRect();
                        metaBox = {display: ms.display, ws: ms.whiteSpace, w: mr.width, ddW: dd.clientWidth, left: mr.left, right: mr.right, ddLeft: dr.left, ddRight: dr.right,
                          srcTop: sr.top, moreTop: br.top, srcRight: sr.right, moreLeft: br.left, inDd: dd.contains(meta)};
                      }
                      const leg = document.querySelector('#v-special .spleg');
                      const tlItems = [...document.querySelectorAll('#v-special .sptl-x')].map(e => (e.textContent || '').trim());
                      const tlSrc = [...document.querySelectorAll('#v-special .sptl-x .spsrc')].map(e => (e.textContent || '').trim());
                      return {spr: q('#v-special .spr .spsref'),
                        src: src ? (src.textContent || '').trim() : '', srcCls: src ? src.className : '',
                        more: more ? {tag: more.tagName, label: (more.textContent || '').trim(), expanded: more.getAttribute('aria-expanded'), ws: getComputedStyle(more).whiteSpace} : null,
                        meta: metaBox,
                        boxN: box ? box.querySelectorAll('.spsref').length : 0,
                        boxText: box ? (box.textContent || '').trim() : '',
                        refsHidden: box ? box.hidden : null,
                        moreCount: document.querySelectorAll('#v-special .sprmore').length,
                        tlItems: tlItems, tlSrc: tlSrc,
                        tlMore: document.querySelectorAll('#v-special .sptl-x .sprmore').length,
                        tlRefs: document.querySelectorAll('#v-special .sptl-x .spsref').length,
                        spWord: (document.querySelector('#v-special').textContent || '').includes('원문 만료'),
                        bodyWord: document.body.textContent.includes('원문 만료'),
                        leg: leg ? (leg.textContent || '').trim() : ''};
                    }""")
                    # 카카오톡 보고 복사(#sp-kk)를 눌러 실제로 만들어지는 문안을 가로채 '원문 만료'가 없는지 확인한다
                    try:
                        pg.evaluate("() => { window.__CLIP = null; try { Object.defineProperty(navigator, 'clipboard', {configurable: true, value: {writeText: async t => { window.__CLIP = String(t); }}}); } catch (e) { window.__CLIPERR = String(e); } }")
                        pg.evaluate("() => { const b = document.querySelector('#sp-kk'); if (b) b.click(); }")
                        pg.wait_for_function("() => window.__CLIP !== null", timeout=5000)
                        res['kk'] = pg.evaluate("() => ({len: (window.__CLIP || '').length, word: (window.__CLIP || '').includes('원문 만료'), src: (window.__CLIP || '').includes('인스타그램 스토리')})")
                    except Exception as exc:  # noqa: BLE001
                        res['kk'] = {'len': 0, 'word': False, 'src': False, 'err': str(exc)[:100]}
                    res['spMore'] = pg.evaluate("""() => {
                      const srow = [...document.querySelectorAll('#v-special .spr')].find(r => ((r.querySelector('dt') || {}).textContent || '').trim() === '상황');
                      const b = srow ? srow.querySelector('.sprmore') : null, box = srow ? srow.querySelector('.sprefs') : null;
                      if (!b || !box) return null;
                      const before = box.hidden; b.click();
                      return {before, after: box.hidden, expanded: b.getAttribute('aria-expanded'), label: (b.textContent || '').trim(), n: box.querySelectorAll('.spsref').length};
                    }""")
                except Exception as exc:  # noqa: BLE001
                    errs.append(f'스토리 화면 검증: 특별 보고 잠금 해제·스토리 출처 줄 확인 실패 — {str(exc)[:120]}')
            # 1건일 때: 제목 '스토리 1건', 넘기기 없이 꽉 찬 폭(100%)
            if isinstance(base.get('stories'), list) and base['stories']:
                base1 = _copy.deepcopy(base); base1['stories'] = [base['stories'][0]]
                payload['body'] = 'window.BRIEFING_DATA = ' + json.dumps(base1, ensure_ascii=False, separators=(',', ':')) + ';'
                try:
                    pg.set_viewport_size({'width': 344, 'height': 760})
                    pg.goto(_url + '?st=one', wait_until='domcontentloaded', timeout=20000)
                    pg.wait_for_timeout(350)
                    res['one'] = pg.evaluate("""() => {
                      const L = document.querySelector('#v-feed .stlist'), cs = L ? [...L.querySelectorAll('.stc')] : [];
                      if (!L || !cs.length) return {n: 0};
                      const ls = getComputedStyle(L), padL = parseFloat(ls.paddingLeft) || 0, padR = parseFloat(ls.paddingRight) || 0;
                      const cw = L.clientWidth - padL - padR, c0 = cs[0].getBoundingClientRect();
                      return {n: cs.length, head: ((document.querySelector('#v-feed .stsec h2') || {}).textContent || '').replace(/\\s+/g, ' ').trim(),
                        cls: L.className, ratio: +(c0.width / cw).toFixed(3), scrollW: L.scrollWidth, clientW: L.clientWidth,
                        aria: cs[0].getAttribute('aria-label') || '', display: ls.display};
                    }""")
                except Exception as exc:  # noqa: BLE001
                    errs.append(f'스토리 화면 검증: 1건 화면 확인 실패 — {str(exc)[:120]}')
            # 0건(살아 있는 스토리 없음): 스토리 묶음 전체(제목 포함)를 그리지 않는다
            try:
                base0 = _copy.deepcopy(base); base0['stories'] = [x for x in base['stories'] if x.get('id') in ('_st_exp', '_st_old')]
                payload['body'] = 'window.BRIEFING_DATA = ' + json.dumps(base0, ensure_ascii=False, separators=(',', ':')) + ';'
                pg.set_viewport_size({'width': 1280, 'height': 900})
                pg.goto(_url + '?st=zero', wait_until='domcontentloaded', timeout=20000)
                pg.wait_for_timeout(350)
                res['zero'] = pg.evaluate("""() => ({
                  n: document.querySelectorAll('#v-feed .stc').length,
                  sec: !!document.querySelector('#v-feed .stsec'),
                  stText: ((document.querySelector('#st') || {}).textContent || '').replace(/\\s+/g, ' ').trim(),
                  hasExp: document.body.textContent.includes('만료 스토리 테스트'),
                  hasOld: document.body.textContent.includes('24시간 경과 스토리 테스트'),
                  expWord: document.body.textContent.includes('원문 만료')
                })""")
            except Exception as exc:  # noqa: BLE001
                errs.append(f'스토리 화면 검증: 0건 화면 확인 실패 — {str(exc)[:120]}')
            # 화면을 켜 둔 채 25시간이 지난 상황: 가장 먼저 만료되는 시각에 걸어 둔 setTimeout 콜백이 다시 그린다
            try:
                payload['body'] = body
                pg.goto(_url + '?st=tmrcb', wait_until='domcontentloaded', timeout=20000)
                pg.wait_for_timeout(350)
                res['tmrBefore'] = pg.evaluate("() => document.querySelectorAll('#v-feed .stc').length")
                res['tmrCall'] = pg.evaluate("() => { window.__rDN = Date.now; Date.now = () => window.__rDN() + 25 * 3600 * 1000; const L = (window.__STLONG || []).filter(x => x.ms > 19 * 3600 * 1000 && x.ms <= 24 * 3600 * 1000 + 5000); if (!L.length) return false; L[L.length - 1].fn(); return true; }")
                pg.wait_for_timeout(350)
                res['tmr'] = pg.evaluate("""() => ({
                  n: document.querySelectorAll('#v-feed .stc').length,
                  sec: !!document.querySelector('#v-feed .stsec'),
                  stText: ((document.querySelector('#st') || {}).textContent || '').replace(/\\s+/g, ' ').trim(),
                  expWord: document.body.textContent.includes('원문 만료')
                })""")
            except Exception as exc:  # noqa: BLE001
                errs.append(f'스토리 화면 검증: setTimeout 재그림 확인 실패 — {str(exc)[:120]}')
            # 화면을 켜 둔 채 25시간이 지난 뒤 탭이 다시 보일 때(visibilitychange): 만료된 스토리가 있으면 다시 그린다
            try:
                pg.goto(_url + '?st=vis', wait_until='domcontentloaded', timeout=20000)
                pg.wait_for_timeout(350)
                res['visBefore'] = pg.evaluate("() => document.querySelectorAll('#v-feed .stc').length")
                pg.evaluate("() => { window.__rDN = Date.now; Date.now = () => window.__rDN() + 25 * 3600 * 1000; document.dispatchEvent(new Event('visibilitychange')); }")
                pg.wait_for_timeout(350)
                res['vis'] = pg.evaluate("""() => ({
                  n: document.querySelectorAll('#v-feed .stc').length,
                  sec: !!document.querySelector('#v-feed .stsec'),
                  stText: ((document.querySelector('#st') || {}).textContent || '').replace(/\\s+/g, ' ').trim(),
                  expWord: document.body.textContent.includes('원문 만료')
                })""")
            except Exception as exc:  # noqa: BLE001
                errs.append(f'스토리 화면 검증: visibilitychange 재그림 확인 실패 — {str(exc)[:120]}')
            # 시각을 25시간 뒤로 돌려 페이지를 열면(체크 ①) 만료 스토리 카드가 하나도 그려지지 않는다
            try:
                pg.add_init_script("(() => { const _n = Date.now(); Date.now = () => _n + 25 * 3600 * 1000; })();")
                pg.set_viewport_size({'width': 1280, 'height': 900})
                pg.goto(_url + '?st=25h', wait_until='domcontentloaded', timeout=20000)
                pg.wait_for_timeout(400)
                res['clock25'] = pg.evaluate("""() => ({
                  n: document.querySelectorAll('#v-feed .stc').length,
                  sec: !!document.querySelector('#v-feed .stsec'),
                  stText: ((document.querySelector('#st') || {}).textContent || '').replace(/\\s+/g, ' ').trim(),
                  expWord: document.body.textContent.includes('원문 만료')
                })""")
            except Exception as exc:  # noqa: BLE001
                errs.append(f'스토리 화면 검증: 25시간 뒤 시각 화면 확인 실패 — {str(exc)[:120]}')
            ctx.close(); br.close()
        # ── 자치 소식: 살아 있는 스토리 2건만, 만료 2건은 그리지 않는다 ──
        if res.get('n') != 3:
            errs.append(f"스토리 화면 검증: 자치 소식 스토리 카드 {res.get('n')}개(기대 3개 — 살아 있는 것만, 만료 2건 숨김)")
        if res.get('exp') or res.get('old'):
            errs.append('스토리 화면 검증: 만료 스토리 카드가 자치 소식에 그려짐 — 만료(expired:true 또는 24시간 경과) 스토리는 그리지 않아야 함')
        if not res.get('secExists') or len(res.get('lives') or []) != 3:
            errs.append(f"스토리 화면 검증: 살아 있는 스토리 카드 3건·스토리 묶음이 없음 — sec={res.get('secExists')}, lives={len(res.get('lives') or [])}")
        for i, card in enumerate(res.get('lives') or [], 1):
            lab = f'24시간 이내 스토리 {i}'
            if STORY_NOTICE not in card.get('text', ''):
                errs.append(f"스토리 화면 검증: {lab} 카드에 안내 문구 '{STORY_NOTICE}' 없음")
            if '스토리' not in card.get('text', ''):
                errs.append(f'스토리 화면 검증: {lab} 카드에 "스토리" 딱지 없음')
            if not card.get('a'):
                errs.append(f'스토리 화면 검증: {lab} 카드에 링크(<a>) 없음')
        if res.get('notice') != 3:
            errs.append(f"스토리 화면 검증: 안내 문구 카드 {res.get('notice')}개(기대 3개 — 살아 있는 스토리만)")
        if res.get('head') != '스토리 3건 · 옆으로 넘겨 보기':
            errs.append(f"스토리 화면 검증: 묶음 제목이 '스토리 3건 · 옆으로 넘겨 보기'가 아님 — {res.get('head')!r}")
        if '스토리 3건' not in (res.get('stText') or ''):
            errs.append(f"스토리 화면 검증: 자치 소식 요약 줄의 스토리 건수가 살아 있는 스토리 3건이 아님 — {res.get('stText')!r}")
        for idx, card in enumerate(res.get('cards') or [], 1):
            if f'스토리 3건 중 {idx}번째' not in card.get('aria', ''):
                errs.append(f"스토리 화면 검증: {idx}번째 카드 aria-label에 '스토리 3건 중 {idx}번째' 없음 — {card.get('aria','')[:60]!r}")
        if res.get('expWord'):
            errs.append("스토리 화면 검증: 화면에 '원문 만료' 문구가 남아 있음")
        if not (res.get('tmrMs') or []):
            errs.append('스토리 화면 검증: 가장 먼저 만료되는 스토리 시각에 다시 그리는 긴 setTimeout이 걸리지 않음')
        else:
            try:
                _tms = min(res['tmrMs'])
                _exp_left = (now.replace(second=0, microsecond=0) + datetime.timedelta(hours=20) - now).total_seconds() * 1000
                if not (_tms > 19 * 3600 * 1000 and _tms <= 24 * 3600 * 1000 + 5000):
                    errs.append(f'스토리 화면 검증: 다시 그리는 타이머 지연이 가장 먼저 만료되는 스토리(약 20시간 뒤) 시각이 아님 — {_tms}ms')
            except Exception:
                pass
        dk = res.get('desk') or {}
        if dk:
            if dk.get('display') != 'grid' or dk.get('cols') != 3:
                errs.append(f"스토리 화면 검증: 넓은 화면(1280px) 한 줄 3열 그리드가 아님 — display={dk.get('display')}, cols={dk.get('cols')}")
            hs = dk.get('heights') or []
            if len(set(hs)) != 1 or not hs or hs[0] <= 0:
                errs.append(f'스토리 화면 검증: 한 줄 카드 높이가 같지 않음 — {hs}')
            if len(set(dk.get('tops') or [])) != 1:
                errs.append(f"스토리 화면 검증: 카드 윗선이 한 줄로 맞지 않음 — {dk.get('tops')}")
            if not all(g <= 22 for g in (dk.get('footGap') or [99])):
                errs.append(f"스토리 화면 검증: 남은 시간 줄이 카드 맨 아래에 붙지 않음 — {dk.get('footGap')}")
            if dk.get('borderW') != '0px' or dk.get('borderS') != 'none':
                errs.append(f"스토리 화면 검증: 카드 테두리 없음(border:0) 아님 — {dk.get('borderW')} {dk.get('borderS')}")
            if dk.get('radius') != '10px' or dk.get('bg') != 'rgb(245, 245, 246)':
                errs.append(f"스토리 화면 검증: 카드 모양(border-radius 10px·옅은 회색 바탕 rgb(245, 245, 246)) 아님 — {dk.get('radius')}, {dk.get('bg')}")
            if dk.get('bFs') != '15.5px' or dk.get('bMt') != '6px' or dk.get('bMb') != '4px':
                errs.append(f"스토리 화면 검증: 제목 15.5px·여백 6px 0 4px 아님 — {dk.get('bFs')}, {dk.get('bMt')}, {dk.get('bMb')}")
            try:
                _slh = float(str(dk.get('sLh') or '0').replace('px', ''))
            except ValueError:
                _slh = 0.0
            if dk.get('sFs') != '14px' or abs(_slh - 21.0) > 0.1:
                errs.append(f"스토리 화면 검증: 요약 14px·줄 간격 1.5(21px) 아님 — {dk.get('sFs')}, {dk.get('sLh')}")
            if dk.get('pad') != '12px 13px 11px':
                errs.append(f"스토리 화면 검증: 카드 안쪽 여백(12px 13px 11px) 아님 — {dk.get('pad')}")
            if dk.get('kFs') != '12.5px' or dk.get('fFs') != '12.5px':
                errs.append(f"스토리 화면 검증: 딱지·남은 시간 12.5px 아님 — {dk.get('kFs')}, {dk.get('fFs')}")
            if res.get('hoverBg') != 'rgb(238, 239, 241)':
                errs.append(f"스토리 화면 검증: 카드 hover 바탕(#eeeff1) 아님 — {res.get('hoverBg')}")
            if dk.get('tagColor') != 'rgb(138, 74, 100)' or dk.get('strColor') != 'rgb(138, 74, 100)':
                errs.append(f"스토리 화면 검증: 스토리·남은 시간 글자 색(#8a4a64) 아님 — {dk.get('tagColor')}, {dk.get('strColor')}")
            if dk.get('clampB') != '2' or dk.get('clampS') != '3':
                errs.append(f"스토리 화면 검증: 제목 2줄·요약 3줄 제한 아님 — b={dk.get('clampB')}, sum={dk.get('clampS')}")
            if dk.get('dir') != 'column' or dk.get('fwStr') not in ('700', 'bold'):
                errs.append(f"스토리 화면 검증: 카드 세로 배치·남은 시간 굵게 아님 — dir={dk.get('dir')}, fw={dk.get('fwStr')}")
        mb = res.get('mobile') or {}
        if mb:
            if mb.get('display') != 'flex' or mb.get('overflowX') != 'auto' or mb.get('snap') != 'x mandatory':
                errs.append(f"스토리 화면 검증: 모바일(344px) 가로 스크롤 스냅 아님 — {mb.get('display')}, {mb.get('overflowX')}, {mb.get('snap')}")
            if mb.get('sbWidth') != 'none' or mb.get('sbHeight', 99) > 1:
                errs.append(f"스토리 화면 검증: 모바일 스크롤 막대가 숨겨지지 않음 — {mb.get('sbWidth')}, {mb.get('sbHeight')}")
            if mb.get('align') != 'start':
                errs.append(f"스토리 화면 검증: 카드 scroll-snap-align이 start가 아님 — {mb.get('align')}")
            if not (0.74 <= (mb.get('ratio') or 0) <= 0.81):
                errs.append(f"스토리 화면 검증: 모바일 스토리 카드 폭이 약 78%가 아님 — {mb.get('ratio')}")
            if (mb.get('peek') or 0) <= 0 or (mb.get('scrollW') or 0) <= (mb.get('clientW') or 0):
                errs.append(f"스토리 화면 검증: 오른쪽 다음 카드 끝이 살짝 보이지 않거나 가로 스크롤 불가 — peek={mb.get('peek')}, {mb.get('scrollW')}/{mb.get('clientW')}")
            if (mb.get('hscroll') or 0) > 0:
                errs.append(f"스토리 화면 검증: 344px에서 페이지 가로 넘침 발생 — +{mb.get('hscroll')}px")
        ms = res.get('mobileScroll') or {}
        if ms:
            if (ms.get('scrollLeft') or 0) <= 0 or abs(ms.get('snapDiff', 99)) > 2:
                errs.append(f"스토리 화면 검증: 가로로 넘긴 뒤 두 번째 카드가 스냅 정렬되지 않음 — scrollLeft={ms.get('scrollLeft')}, diff={ms.get('snapDiff')}")
        one = res.get('one') or {}
        if one:
            if one.get('n') != 1 or one.get('head') != '스토리 1건':
                errs.append(f"스토리 화면 검증: 1건일 때 제목 '스토리 1건'·카드 1개가 아님 — n={one.get('n')}, head={one.get('head')!r}")
            if 'n1' not in (one.get('cls') or '').split():
                errs.append(f"스토리 화면 검증: 1건일 때 .stlist.n1 클래스 없음 — {one.get('cls')!r}")
            if not (0.97 <= (one.get('ratio') or 0) <= 1.01):
                errs.append(f"스토리 화면 검증: 1건일 때 카드가 꽉 찬 폭(100%)이 아님 — {one.get('ratio')}")
            if (one.get('scrollW') or 0) - (one.get('clientW') or 0) > 1:
                errs.append(f"스토리 화면 검증: 1건일 때 가로 스크롤이 생김 — {one.get('scrollW')}/{one.get('clientW')}")
            if '스토리 1건 중 1번째' not in one.get('aria', ''):
                errs.append(f"스토리 화면 검증: 1건 카드 aria-label 오류 — {one.get('aria','')[:60]!r}")
        # 0건(모두 만료): 스토리 묶음 전체를 그리지 않는다
        z = res.get('zero') or {}
        if z.get('n') != 0 or z.get('sec'):
            errs.append(f"스토리 화면 검증: 살아 있는 스토리가 0건인데 스토리 묶음/카드가 그려짐 — n={z.get('n')}, sec={z.get('sec')}")
        if '스토리' in (z.get('stText') or ''):
            errs.append(f"스토리 화면 검증: 스토리 0건인데 자치 소식 요약 줄에 스토리 건수가 남음 — {z.get('stText')!r}")
        if z.get('hasExp') or z.get('hasOld') or z.get('expWord'):
            errs.append(f'스토리 화면 검증: 0건 화면에 만료 스토리 흔적이 남음 — {z}')
        # setTimeout 콜백(가장 먼저 만료되는 시각) 뒤 만료된 스토리가 사라짐
        if res.get('tmrBefore') != 3:
            errs.append(f"스토리 화면 검증: 타이머 시험 전 살아 있는 스토리 카드가 3개가 아님 — {res.get('tmrBefore')}")
        if res.get('tmrCall') is not True:
            errs.append(f"스토리 화면 검증: 만료 시각 타이머 콜백을 찾지 못함 — tmrCall={res.get('tmrCall')}")
        tm = res.get('tmr') or {}
        if tm.get('n') != 0 or tm.get('sec') or '스토리' in (tm.get('stText') or ''):
            errs.append(f"스토리 화면 검증: 만료 시각 setTimeout 콜백 뒤에도 만료 스토리가 사라지지 않음 — {tm}")
        if tm.get('expWord'):
            errs.append("스토리 화면 검증: 만료 시각 콜백 뒤 화면에 '원문 만료' 문구가 남음")
        # visibilitychange 뒤 만료된 스토리가 사라짐
        if res.get('visBefore') != 3:
            errs.append(f"스토리 화면 검증: visibilitychange 시험 전 살아 있는 스토리 카드가 3개가 아님 — {res.get('visBefore')}")
        v = res.get('vis') or {}
        if v.get('n') != 0 or v.get('sec') or '스토리' in (v.get('stText') or ''):
            errs.append(f"스토리 화면 검증: 25시간 뒤 visibilitychange 뒤에도 만료 스토리가 사라지지 않음 — {v}")
        if v.get('expWord'):
            errs.append("스토리 화면 검증: 만료 뒤 화면에 '원문 만료' 문구가 남음")
        # 시각을 25시간 뒤로 돌려 열었을 때(체크 ①) 만료 스토리 카드가 그려지면 실패
        c25 = res.get('clock25') or {}
        if c25.get('n') != 0 or c25.get('sec') or '스토리' in (c25.get('stText') or ''):
            errs.append(f"스토리 화면 검증: 시각을 25시간 뒤로 돌려 열었을 때 만료 스토리가 그려짐 — {c25}")
        if c25.get('expWord'):
            errs.append("스토리 화면 검증: 25시간 뒤 화면에 '원문 만료' 문구가 남음")
        if sp_test and 'sp' in res:
            sp = res.get('sp') or {}
            spr = sp.get('spr') or []
            tl = sp.get('tlItems') or []
            if len(spr) != 1:
                errs.append(f'스토리 화면 검증: 핵심 3줄 스토리 원문 목록이 살아 있는 1건만 렌더링되지 않음 — {spr[:3]}')
            else:
                if spr[0].get('tag') != 'A' or 'instagram.com' not in str(spr[0].get('href')):
                    errs.append(f"스토리 화면 검증: 24시간 이내 스토리 출처 줄에 원문 링크(<a>) 없음 — {spr[0]}")
                if '원문 만료' in spr[0].get('text', ''):
                    errs.append(f"스토리 화면 검증: 스토리 출처 줄에 '원문 만료'가 남음 — {spr[0].get('text','')[:60]}")
                if '인스타그램 스토리 · 게시 ' not in spr[0].get('text', '') or ' 확인 · ' not in spr[0].get('text', ''):
                    errs.append(f"스토리 화면 검증: 스토리 출처 줄 형식 오류 — {spr[0].get('text','')[:60]}")
            if sp.get('boxN') != 1:
                errs.append(f"스토리 화면 검증: 펼친 원문 목록이 살아 있는 1건만이 아님 — {sp.get('boxN')}")
            if '원문 만료' in (sp.get('boxText') or ''):
                errs.append("스토리 화면 검증: 펼친 원문 목록에 '원문 만료'가 남음")
            if sp.get('tlRefs') != 0 or sp.get('tlMore') != 0:
                errs.append(f"스토리 화면 검증: 통합 경과(모두 만료된 스토리)에 원문 꼬리(링크/버튼)가 남음 — refs={sp.get('tlRefs')}, more={sp.get('tlMore')}")
            if not any('인스타그램 스토리' in t for t in (sp.get('tlSrc') or [])):
                errs.append(f"스토리 화면 검증: 통합 경과 스토리 항목의 출처 '인스타그램 스토리'가 없음 — {sp.get('tlSrc')}")
            if not tl or not any('인스타그램 스토리' in t for t in tl) or any('원문 만료' in t for t in tl):
                errs.append(f"스토리 화면 검증: 통합 경과 스토리 항목이 출처만 남기고 '원문 만료' 없이 남지 않음 — {tl[:2]}")
            if sp.get('spWord') or sp.get('bodyWord'):
                errs.append("스토리 화면 검증: 특별 보고·화면에 '원문 만료' 문구가 남아 있음")
            kk = res.get('kk') or {}
            if not kk.get('len'):
                errs.append(f"스토리 화면 검증: 카카오톡 보고 복사(#sp-kk) 문안을 얻지 못함 — {kk.get('err', '')}")
            if kk.get('word'):
                errs.append("스토리 화면 검증: 카카오톡 보고에 '원문 만료' 문구가 남아 있음")
            if not kk.get('src'):
                errs.append("스토리 화면 검증: 카카오톡 보고에 스토리 출처 '[인스타그램 스토리]'가 없음")
            # F안: 출처는 문장 끝 회색 글자로 이어 쓰고, 스토리 원문은 '· 원문 ○건 ›' 한 줄로 접는다
            if '인스타그램 스토리' not in sp.get('src', '') or '·' not in sp.get('src', '') or 'spsrc' not in sp.get('srcCls', '') or '자치 소식' in sp.get('src', '') or '업무 참고' in sp.get('src', '') or '에브리타임' in sp.get('src', ''):
                errs.append(f"스토리 화면 검증: 상황 줄 출처가 실제 출처 이름('인스타그램·인스타그램 스토리')으로 이어 쓰이지 않음 — {sp.get('src')!r} ({sp.get('srcCls')!r})")
            more = sp.get('more') or {}
            if not more:
                errs.append('스토리 화면 검증: 스토리 원문 접힘 버튼(.sprmore) 없음')
            else:
                import re as _re_lbl
                if not _re_lbl.match(r'^· 원문 \d+건 ›$', more.get('label', '')):
                    errs.append(f"스토리 화면 검증: 스토리 원문 접힘 버튼 문구가 '· 원문 ○건 ›'가 아님 — {more.get('label')!r}")
                if more.get('tag') != 'BUTTON' or more.get('expanded') != 'false':
                    errs.append(f"스토리 화면 검증: 스토리 원문 접힘 버튼이 접힌 button(aria-expanded=false)이 아님 — {more}")
                if more.get('ws') != 'nowrap':
                    errs.append(f"스토리 화면 검증: 스토리 원문 접힘 버튼 white-space가 nowrap이 아님 — {more.get('ws')!r}")
            if sp.get('refsHidden') is not True:
                errs.append(f"스토리 화면 검증: 스토리 원문 목록(.sprefs)이 처음에 접혀 있지 않음 — hidden={sp.get('refsHidden')}")
            mbx = sp.get('meta') or {}
            if not mbx:
                errs.append('스토리 화면 검증: 출처·원문 한 덩어리(.sprmeta) 없음')
            else:
                if mbx.get('display') != 'inline-block' or mbx.get('ws') != 'nowrap':
                    errs.append(f"스토리 화면 검증: 출처·원문 한 덩어리(.sprmeta)가 inline-block·nowrap이 아님 — {mbx.get('display')}, {mbx.get('ws')}")
                if not (mbx.get('w', 99) <= (mbx.get('ddW') or 0) + 0.5) or not (mbx.get('right', 9999) <= (mbx.get('ddRight') or 0) + 0.5):
                    errs.append(f"스토리 화면 검증: 출처·원문 한 덩어리가 줄 칸(dd) 폭을 넘음 — w={mbx.get('w')}, ddW={mbx.get('ddW')}, right={mbx.get('right')}, ddRight={mbx.get('ddRight')}")
                if abs((mbx.get('srcTop') or 0) - (mbx.get('moreTop') or 0)) > 1.5 or not (mbx.get('srcRight', 9999) <= (mbx.get('moreLeft') or 0) + 1.5):
                    errs.append(f"스토리 화면 검증: 출처 글자와 '· 원문 ○건 ›'가 한 줄에 나란히 있지 않음 — srcTop={mbx.get('srcTop')}, moreTop={mbx.get('moreTop')}, srcRight={mbx.get('srcRight')}, moreLeft={mbx.get('moreLeft')}")
            sm = res.get('spMore') or {}
            if not sm or sm.get('before') is not True or sm.get('after') is not False or sm.get('expanded') != 'true':
                errs.append(f"스토리 화면 검증: '· 원문 ○건 ›' 클릭 시 원문 목록이 펼쳐지지 않음 — {sm}")
            if sm and '원문 접기' not in sm.get('label', ''):
                errs.append(f"스토리 화면 검증: 펼친 뒤 버튼 문구가 '· 원문 접기 ‹'로 바뀌지 않음 — {sm.get('label')!r}")
            if sp.get('leg') != '출처는 문장 끝 회색 글자':
                errs.append(f"스토리 화면 검증: 출처 안내 한 줄(.spleg)이 '출처는 문장 끝 회색 글자'가 아님 — {sp.get('leg')!r}")
    finally:
        try: _srv.shutdown()
        except Exception: pass
    return errs
