# -*- coding: utf-8 -*-
"""32장 재학생 수 기준값(enrollment)과 인원 비율 — 장별 검사 파일(2026-12-25 4차 최적화).

common.py 의 이름 공간에서 실행됩니다(공통 함수·자료 읽기는 common.py).
구획(# @@SEG)은 원래 실행 순서를 지키기 위한 것이며 common.SEGMENT_ORDER 가 차례로 실행합니다.
실행 입구: check_data.py(자료 검사) · check_full.py(자료+화면·코드).
"""

# @@SEG 1

# ── 2026-12-21 #12455 재학생 수 기준값(enrollment — 학생팀 확인값 staff 우선)과 인원 비율 검사 ──
# 기준값은 rule_facts.json 과 data.js 공개 meta.enrollment에 같은 값으로 둔다:
#   {"staff": null|{undergrad{jukjeon,cheonan,total},as_of,kind,given_at,source}, "public":{...}, "history":[...]}
# 활성 기준값 = ① staff가 있으면 항상 staff, 없으면 ② public.
# 오류(exit 1): 구조(staff/public/history)·양쪽 불일치·staff 형식·app.js 연동/하드코딩·이용 안내 기준 줄·
#   PC 요약 기준 줄·출처 표기(학생팀 확인(YYYY.MM.DD 기준) / YYYY.M.D 공시 기준)·지침 누락.
# 경고(WARNING, exit 0): 특별 보고·카카오톡 보고의 참여·서명·참석·투표·응답 맥락 'N명'에 비율(%)이 없거나,
#   비율 값이 활성 기준값 계산(소수점 첫째 자리)과 다르거나, 정족수 실제 인원(1/10·1/8·33.3%·2/3)이 계산과 다르면 경고.
ENR_CTX = re.compile(r'(참여|참석|서명|투표|응답|참가|동의|희망|총의조사|수요조사|설문|개회\s*기준)')
ENR_SKIP = re.compile(r'(학칙|규정|제\s*\d+\s*조|집회\s*시)')
ENR_DATE_RE = re.compile(r'^\d{4}-\d{2}-\d{2}$')
ENR_SEM_RE = re.compile(r'^\d{4}-[12]학기$')
ENR_GUIDE_RULES = (
    '## 32. 재학생 수 기준값(enrollment',
    'enrollment.staff',
    'enrollment.public',
    'enrollment.history',
    '인원 기준값 우선순위: ① `staff` > ② `council` > ③ `public`',
    'enrollment.council',
    '학생팀 확인(YYYY.MM.DD 기준)',
    '공시 기준',
    '회원 1/10',
    '회원 1/8',
    '33.3%',
    '출석 2/3',
    '죽전 소집 조건 1,000명',
    '천안 개회 기준 1,250명',
    '980명(죽전 학부 재학생의 약 8.4%)',
    '에브리타임 글 수·댓글·공감 수는 같은 사람이 여러 번 쓸 수 있으므로 재학생 대비 비율을 계산하지 않는다',
    '정족수·성원은 학생회칙이나 공식 공고 기준을 우선한다',
    '언론이 다른 숫자를 쓰면 원문 숫자는 그대로 두고, 비율은 우리 기준값으로만 계산한다',
    'check_enrollment_ratio',
)
ENR_STAFF_SOURCE = '학생팀 확인(포털)'
ENR_PUBLIC_SOURCE_RE = re.compile(r'^https://cms\.dankook\.ac\.kr/web/kor/750/?$')


def _enr_meta(obj):
    """data.js meta.enrollment 구조 검증(staff/public/history) — (enr, errs)."""
    errs = []
    enr = ((obj.get('meta') or {}).get('enrollment')) if isinstance(obj, dict) else None
    if not isinstance(enr, dict):
        return None, ['data.js meta.enrollment 없음 — 재학생 수 기준값을 meta.enrollment에 저장할 것(WRITING-GUIDE 32장)']
    if not isinstance(enr.get('public'), dict):
        errs.append('meta.enrollment: public 객체 필요(홈페이지 공시값) — 옛 평면 구조는 안 됨')
    if 'staff' not in enr:
        errs.append('meta.enrollment: staff 키 필요(null 또는 학생팀 확인값)')
    if not isinstance(enr.get('history'), list):
        errs.append('meta.enrollment: history 배열 필요')
    p = enr.get('public') if isinstance(enr.get('public'), dict) else {}
    u, g = p.get('undergrad'), p.get('grad')
    if not isinstance(u, dict) or not isinstance(g, dict):
        errs.append('meta.enrollment.public: undergrad·grad 객체 필요')
    else:
        for k in ('jukjeon', 'cheonan', 'total'):
            v = u.get(k)
            if not isinstance(v, int) or v <= 0:
                errs.append(f'meta.enrollment.public.undergrad.{k} 없음/정수 아님 — {v!r}')
        for k in ('jukjeon', 'cheonan'):
            v = g.get(k)
            if not isinstance(v, int) or v <= 0:
                errs.append(f'meta.enrollment.public.grad.{k} 없음/정수 아님 — {v!r}')
        try:
            if int(u.get('total', 0)) != int(u.get('jukjeon', 0)) + int(u.get('cheonan', 0)):
                errs.append('meta.enrollment.public.undergrad.total이 jukjeon+cheonan 합과 다름')
        except (TypeError, ValueError):
            pass
        for k in ('as_of', 'checked_at'):
            if not ENR_DATE_RE.match(str(p.get(k) or '')):
                errs.append(f'meta.enrollment.public.{k}는 YYYY-MM-DD 날짜여야 함 — {p.get(k)!r}')
        if not ENR_PUBLIC_SOURCE_RE.match(str(p.get('source') or '')):
            errs.append('meta.enrollment.public.source는 대학현황 주소(https://cms.dankook.ac.kr/web/kor/750)여야 함')
    s = enr.get('staff')
    if s is not None:
        if not isinstance(s, dict):
            errs.append('meta.enrollment.staff는 null 또는 객체여야 함')
        else:
            su = s.get('undergrad')
            if not isinstance(su, dict):
                errs.append('meta.enrollment.staff.undergrad 객체 필요')
            else:
                for k in ('jukjeon', 'cheonan', 'total'):
                    v = su.get(k)
                    if not isinstance(v, int) or v <= 0:
                        errs.append(f'meta.enrollment.staff.undergrad.{k} 없음/정수 아님 — {v!r}')
                try:
                    if int(su.get('total', 0)) != int(su.get('jukjeon', 0)) + int(su.get('cheonan', 0)):
                        errs.append('meta.enrollment.staff.undergrad.total이 jukjeon+cheonan 합과 다름')
                except (TypeError, ValueError):
                    pass
            if s.get('kind') not in ('재학', '재적'):
                errs.append(f'meta.enrollment.staff.kind는 재학 또는 재적이어야 함 — {s.get("kind")!r}')
            ao = str(s.get('as_of') or '')
            if not (ENR_DATE_RE.match(ao) or ENR_SEM_RE.match(ao)):
                errs.append(f'meta.enrollment.staff.as_of는 YYYY-MM-DD 날짜 또는 YYYY-N학기여야 함 — {s.get("as_of")!r}')
            if not ENR_DATE_RE.match(str(s.get('given_at') or '')):
                errs.append(f'meta.enrollment.staff.given_at은 YYYY-MM-DD 날짜여야 함 — {s.get("given_at")!r}')
            if str(s.get('source') or '') != ENR_STAFF_SOURCE:
                errs.append(f'meta.enrollment.staff.source는 \'{ENR_STAFF_SOURCE}\'여야 함 — {s.get("source")!r}')
    h = enr.get('history')
    if isinstance(h, list):
        for i, e in enumerate(h):
            if not isinstance(e, dict):
                errs.append(f'meta.enrollment.history[{i}] 객체 아님')
                continue
            if not ENR_DATE_RE.match(str(e.get('at') or '')):
                errs.append(f'meta.enrollment.history[{i}].at은 YYYY-MM-DD 날짜여야 함 — {e.get("at")!r}')
            if e.get('field') not in ('staff', 'public'):
                errs.append(f'meta.enrollment.history[{i}].field는 staff 또는 public이어야 함 — {e.get("field")!r}')
            if 'prev' not in e or 'new' not in e:
                errs.append(f'meta.enrollment.history[{i}]에 prev·new 기록 필요')
    return enr, errs


def _enr_active(enr):
    """활성 기준값 — ① staff가 있으면 항상 staff, 없으면 ② public (캠퍼스 하나만 있으면 나머지는 public)."""
    p = enr.get('public') if isinstance(enr.get('public'), dict) else {}
    s = enr.get('staff') if (isinstance(enr.get('staff'), dict) and isinstance(enr['staff'].get('undergrad'), dict)) else None
    pu = p.get('undergrad') if isinstance(p.get('undergrad'), dict) else {}
    pg = p.get('grad') if isinstance(p.get('grad'), dict) else {}
    su = (s.get('undergrad') or {}) if s else {}
    sg = (s.get('grad') if isinstance(s.get('grad'), dict) else {}) if s else {}

    def pk(sd, pd, k):
        v = sd.get(k) if isinstance(sd, dict) else None
        try:
            return int(v) if v is not None else int((pd or {}).get(k) or 0)
        except (TypeError, ValueError):
            return 0
    j, c = pk(su, pu, 'jukjeon'), pk(su, pu, 'cheonan')
    kind = str((s.get('kind') if s else '') or '재학')
    if kind not in ('재학', '재적'):
        kind = '재학'
    return {
        'source_kind': 'staff' if s else 'public', 'kind': kind,
        'jukjeon': j, 'cheonan': c,
        'total': (j + c) if s else (pk(pu, {}, 'total') or j + c),
        'gjukjeon': pk(sg, pg, 'jukjeon'), 'gcheonan': pk(sg, pg, 'cheonan'),
        'as_of': str((s.get('as_of') if s else p.get('as_of')) or ''),
        'given_at': str((s.get('given_at') if s else '') or ''),
    }


def _enr_label(basis, a):
    k = '재적' if a.get('kind') == '재적' else '재학'
    return {'jukjeon': f'죽전 학부 {k}생', 'cheonan': f'천안 학부 {k}생', 'total': f'양 캠퍼스 학부 {k}생',
            'gjukjeon': '죽전 대학원 재학생', 'gcheonan': '천안 대학원 재학생'}.get(basis, f'죽전 학부 {k}생')


def _enr_stamp(a):
    if a.get('source_kind') == 'staff':
        s = a.get('as_of') or a.get('given_at') or ''
        m = re.match(r'^(\d{4})-(\d{2})-(\d{2})', s)
        return f'{m.group(1)}.{m.group(2)}.{m.group(3)}' if m else s
    m = re.match(r'^(\d{4})-(\d{2})-(\d{2})', a.get('as_of') or '')
    return f'{m.group(1)}.{int(m.group(2))}.{int(m.group(3))}' if m else (a.get('as_of') or '')


def _enr_basis_of(txt, default='jukjeon'):
    t = str(txt or '')
    if '대학원' in t:
        return 'gcheonan' if '천안' in t else 'gjukjeon'
    if '천안' in t and '죽전' not in t:
        return 'cheonan'
    if re.search(r'(두|양)\s*캠퍼스|양캠|학부\s*합계|전체\s*학부', t):
        return 'total'
    return default


def _enr_pct(n, enr, basis='jukjeon'):
    a = _enr_active(enr)
    d = {'jukjeon': a['jukjeon'], 'cheonan': a['cheonan'], 'total': a['total'],
         'gjukjeon': a['gjukjeon'], 'gcheonan': a['gcheonan']}.get(basis) or 0
    try:
        v = float(str(n).replace(',', ''))
    except ValueError:
        return ''
    return f'{v / d * 100:.1f}' if d and v > 0 else ''


def _enr_quorum_expected(enr):
    """활성 기준값으로 계산한 정족수 실제 인원 — 1/10·1/8·33.3%·2/3 예시."""
    a = _enr_active(enr)
    n = a['jukjeon']
    if not n:
        return {}
    cd = lambda x, y: -(-int(x) // int(y))  # noqa: E731
    return {
        'sosip': cd(n, 10),
        'gaehui': cd(n, 8),
        'election': cd(n * 333, 1000),
        'ex23': cd(1000 * 2, 3),
        'cheonan_gaehui': cd(a['cheonan'], 8) if a['cheonan'] else 0,
        'notice_jukjeon_diff': cd(n, 10) - 1000,
        'notice_cheonan_diff': (cd(a['cheonan'], 8) - 1250) if a['cheonan'] else 0,
    }


def _enr_scan_text(label, text, enr, default='jukjeon', seen=None):
    warns = []
    t = str(text or '')
    a = _enr_active(enr)
    for m in re.finditer(r'(\d[\d,]*)\s*명', t):
        b4 = t[max(0, m.start() - 18):m.start()]
        af = t[m.end():m.end() + 46]
        if not (ENR_CTX.search(b4) or ENR_CTX.search(af[:30])):
            continue
        if ENR_SKIP.search(b4):
            continue
        key = f'{m.group(0)}|{b4[-12:]}|{af[:14]}'
        par = re.match(r'^\s*\(([^()]*)\)', af)
        seg = par.group(1) if par else af.split('(')[0]
        if '%' not in seg:
            if seen is not None:
                if key in seen:
                    continue
                seen.add(key)
            exp = _enr_pct(m.group(1), enr, default)
            ex = f'{m.group(0)}({_enr_label(default, a)}의 약 {exp}%)' if exp else m.group(0)
            warns.append(f'{label}: "{m.group(0)}" 참여·인원 비율(%) 없음 — 예: {ex} (WRITING-GUIDE 32장)')
            continue
        rm = re.search(r'약\s*(\d+(?:\.\d+)?)\s*%', seg) or re.search(r'(\d+(?:\.\d+)?)\s*%', seg)
        if rm:
            basis = _enr_basis_of(seg, _enr_basis_of(b4, default))
            exp = _enr_pct(m.group(1), enr, basis)
            try:
                okv = (not exp) or abs(float(exp) - float(rm.group(1))) <= 0.051
            except ValueError:
                okv = True
            if not okv:
                if seen is not None:
                    if key in seen:
                        continue
                    seen.add(key)
                warns.append(f'{label}: "{m.group(0)}" 비율 {rm.group(1)}% — 기준값({_enr_label(basis, a)}) 계산 {exp}%와 다름 (WRITING-GUIDE 32장)')
    # 정족수 실제 인원(‘회원 1/10(약 N명)’ 등)이 적혀 있으면 계산과 맞는지 경고
    q = _enr_quorum_expected(enr)
    if q:
        for key, pat, want in (
            ('회원 1/10', r'회원\s*1/10[^\d]{0,12}?약\s*([\d,]+)\s*명', q['sosip']),
            ('회원 1/8', r'회원\s*1/8[^\d]{0,12}?약\s*([\d,]+)\s*명', q['gaehui']),
            ('33.3%', r'33\.3\s*%[^\d]{0,12}?약\s*([\d,]+)\s*명', q['election']),
            ('출석 2/3 예시', r'1,000명\s*출석\s*시\s*2/3[는은]?\s*([\d,]+)\s*명', q['ex23']),
        ):
            for m in re.finditer(pat, t):
                try:
                    got = int(m.group(1).replace(',', ''))
                except ValueError:
                    continue
                if got != want:
                    k2 = f'q|{key}|{got}'
                    if seen is not None:
                        if k2 in seen:
                            continue
                        seen.add(k2)
                    warns.append(f'{label}: {key} 실제 인원 {got:,}명 — 기준값 계산 {want:,}명과 다름 (WRITING-GUIDE 32장)')
    return warns


def _enr_topic_fields(t):
    """특별 보고 사안에서 인원 비율 규칙을 적용하는 글 칸(규정 조문 인용·30자 조건 cond는 제외)."""
    L = []

    def add(k, v):
        if isinstance(v, str) and v.strip():
            L.append((k, v))

    add('개요', sp_overview_text(t))
    add('상단 요약', t.get('gist'))
    add('판단', (t.get('verdict') or {}).get('judgment'))
    for j, b in enumerate(t.get('brief') or []):
        add(f'brief {j + 1}', b)
    add('stage_reason', t.get('stage_reason'))
    add('change_detail', t.get('change_detail'))
    add('change_note', t.get('change_note'))
    R = t.get('report') if isinstance(t.get('report'), dict) else {}
    add('배경', R.get('background'))
    add('전일 대비', R.get('change'))
    c = R.get('conclusion')
    if isinstance(c, dict):
        add('앞으로', c.get('next'))
        add('학교는', c.get('school'))
    else:
        add('판단', c)
    for k, lab in SPR_LABELS:
        v = R.get(k) or {}
        add(f'{lab} 줄', v.get('text') if isinstance(v, dict) else '')
    for j, x in enumerate(R.get('todos') or []):
        add(f'학교가 할 일 {j + 1}', x)
    for j, x in enumerate(R.get('deadlines') or []):
        if isinstance(x, dict):
            add(f'다음 고비 {j + 1}', x.get('event'))
    D = R.get('detail') if isinstance(R.get('detail'), dict) else {}
    for j, x in enumerate(D.get('timeline') or []):
        if isinstance(x, dict):
            add(f'통합 경과 {j + 1}', x.get('text'))
    for j, x in enumerate(D.get('ruleTable') or []):
        if isinstance(x, dict):
            add(f'규정 쟁점 {j + 1} 쟁점', x.get('issue'))
            add(f'규정 쟁점 {j + 1} 상태', x.get('status'))
    for j, x in enumerate(D.get('branches') or []):
        if isinstance(x, dict):
            # cond(조건)는 30자 압축 문구라 비율 생략 — 같은 기준이 '앞으로' 줄에 비율과 함께 있다
            add(f'경우별 대응 {j + 1} 결과', x.get('then'))
            add(f'경우별 대응 {j + 1} 대응', x.get('act'))
    return L


def check_enrollment_ratio():
    """2026-12-21 #12455 재학생 수 기준값(enrollment, staff 우선) — 구조·연동 오류(errs)와 비율 누락·불일치 경고(warns)."""
    errs, warns = [], []
    app = globals().get('_app', '') or open(os.path.join(HERE, 'app.js'), encoding='utf8').read()
    idx = open(os.path.join(HERE, 'index.html'), encoding='utf8').read() if os.path.exists(os.path.join(HERE, 'index.html')) else ''
    gd = _guide_text()
    enr, e0 = _enr_meta(o_pub)
    errs += e0
    # rule_facts.json 과 양쪽 연동(규칙 수치 제외 enrollment 전체가 정확히 같아야 함)
    try:
        rf = json.load(open(os.path.join(HERE, 'rule_facts.json'), encoding='utf8'))
        r_enr = rf.get('enrollment')
        if not isinstance(r_enr, dict):
            errs.append('rule_facts.json: enrollment 없음 — data.js meta.enrollment와 같은 기준값을 둘 것')
        elif enr and json.dumps(r_enr, sort_keys=True) != json.dumps(enr, sort_keys=True):
            errs.append('rule_facts.json: enrollment가 data.js meta.enrollment와 다름 — 두 곳을 같은 값으로 맞출 것')
    except Exception as e:  # noqa: BLE001
        errs.append(f'rule_facts.json 읽기 실패: {e}')
    # app.js — meta.enrollment(① staff 우선)에서 불러 쓰는 유틸(숫자를 코드에 박지 않는다)
    for need, why in (
        ('M.enrollment', 'meta.enrollment 참조(enr())'),
        ('const enr=()=>', '기준값 읽기 유틸(enr)'),
        ("source_kind:s?'staff':'public'", '① staff 우선 활성 기준값 선택'),
        ('const enrLabel=', '재적 반영 분모 이름(enrLabel)'),
        ('const enrCap=', '비율 문구 생성 유틸(enrCap)'),
        ('const enrEnsure=', '본문 비율 보완·재계산 유틸(enrEnsure)'),
        ('const enrBaseLine=', 'PC 3단 요약 칸 기준 줄 유틸(enrBaseLine)'),
        (" · 학생팀 확인(${st} 기준)", '① 있을 때 기준 줄 출처 표기(학생팀 확인(YYYY.MM.DD 기준))'),
        (' 공시 기준`', '① 없을 때 기준 줄 출처 표기(YYYY.M.D 공시 기준)'),
        ('const enrAboutLine=', '이용 안내 한 줄 유틸(enrAboutLine)'),
        ('enrAboutApply()', '이용 안내 한 줄 적용(enrAboutApply())'),
        ("$('#ab-enr')", '이용 안내 기준 줄 요소(#ab-enr)'),
        ('학생팀 확인(포털)', '① 있을 때 이용 안내 출처(학생팀 확인(포털))'),
        ('const enrQuorum=', '규정 실제 수치 계산(enrQuorum)'),
        ('cd(n/10)', '회원 1/10 소집 요구 인원 계산'),
        ('cd(n/8)', '회원 1/8 개회 인원 계산'),
        ('cd(n*333/1000)', '33.3% 선거 인원 계산'),
        ('cd(1000*2/3)', '출석 2/3 예시 계산'),
        ('const enrRuleNote=', '규정 조문 실제 인원 덧붙임(enrRuleNote)'),
        ('const enrRuleRef=', '규정 쟁점 공지 기준 비교(enrRuleRef)'),
        ('enrEnsure(', '개요·판단·상황·카톡 문안에 enrEnsure 적용'),
        ('enrRefHtml()', 'PC 3단 요약 칸 기준 줄 렌더링(enrRefHtml())'),
        ('class="enr-ref"', 'PC 3단 요약 칸 기준 줄(.enr-ref)'),
    ):
        if need not in app:
            errs.append(f'app.js: 재학생 기준값 연동 없음 — {why} ({need})')
    if 'ENR_FULL=' not in app or '재학|재적)생의' not in app or 'ENR_SHORT=' not in app:
        errs.append('app.js: 이미 적힌 비율 재계산 패턴(전체형·짧은형) 없음')
    for hard in ('11,649', '11649', '10,584', '10584', '22,233', '22233',
                 '1,165', '1165', '1,457', '1457', '3,880', '3880', '1,323', '1323'):
        if hard in app:
            errs.append(f'app.js: 재학생 수 {hard}를 코드에 직접 씀 — meta.enrollment에서 불러 쓸 것')
        if hard in idx:
            errs.append(f'index.html: 재학생 수 {hard}를 직접 씀 — meta.enrollment에서 불러 쓸 것')
    # 이용 안내 한 줄(공개판) — 공시 기본 문구 + app.js가 #ab-enr에 활성 출처 문구를 넣는다
    ab_line = '인원 비율은 단국대 홈페이지 대학현황의 학부 재학생 수(고등교육통계 기준)로 계산'
    if ab_line not in idx:
        errs.append(f'index.html: 이용 안내에 인원 비율 기준 한 줄 없음 — "{ab_line}"')
    if 'id="ab-enr"' not in idx:
        errs.append('index.html: 이용 안내 기준 줄에 id="ab-enr" 없음 — app.js가 활성 출처 문구로 바꿔야 함')
    # 지침
    for g_ in ENR_GUIDE_RULES:
        if g_ not in gd:
            errs.append(f'WRITING-GUIDE.md: 재학생 수 기준값·비율 규칙 없음 — "{g_}"')
    # 특별 보고·카카오톡 보고 경고(활성 기준값 — staff가 있으면 staff 기준)
    if enr:
        seen = set()
        for i, t in enumerate(active_topics()):
            if not isinstance(t, dict):
                continue
            name = t.get('short') or t.get('title') or f'사안 {i + 1}'
            for k, v in _enr_topic_fields(t):
                warns += _enr_scan_text(f'특별 보고 "{name}" {k}', v, enr, seen=seen)
        ssrc = (o.get('meta') or {}).get('source_status') or {}
        for src in ('instagram', 'press', 'special'):
            v = ssrc.get(src) or {}
            if isinstance(v, dict) and v.get('stage_reason'):
                warns += _enr_scan_text(f'meta.source_status.{src}.stage_reason', v['stage_reason'], enr, seen=seen)
        try:
            ktxt, _kc = kakao_report(active_topics())
            for ln in ktxt.split('\n'):
                if ln.strip():
                    warns += _enr_scan_text('카카오톡 보고', ln, enr, seen=seen)
        except Exception as e:  # noqa: BLE001
            errs.append(f'카카오톡 보고 문구 비율 검사 실패: {e}')
    return errs, warns


# ── 2026-12-25 #14918 공동 사안(양 캠퍼스 합산) 인원에 단일 캠퍼스 분모 비율 금지 ──
# 12.22. 전체학생총회처럼 죽전·천안 공동 총회의 합산 인원(3,232·3,242·3,204·2,684명 등)에
# '죽전 학부 재학생의 약 …%'·'천안 학부 재학생의 약 …%'를 붙이면 exit 1(양 캠퍼스 학부 재학생 기준으로 고칠 것).
JOINT_RATIO_COUNTS = frozenset({
    3242, 3232, 3204, 3120, 3105, 2829, 2684, 2628, 2600, 2542, 2418, 2312, 2101, 2013,
    1909, 1850, 1610, 1444, 1144, 1001,
})
CAMPUS_RATIO_RE = re.compile(r'(\d[\d,]*)(?:\s*/\s*(\d[\d,]*))?\s*명\s*,?\s*\(?\s*(?:죽전|천안)\s*학부\s*재학생의\s*약\s*(\d+(?:\.\d+)?)\s*%')
_CN_STAFF_CACHE = {}


def _joint_ratio_scan(label, obj, errs):
    for path, text in iter_data_strings(obj, ''):
        for m in CAMPUS_RATIO_RE.finditer(text):
            try:
                nums = {int(x.replace(',', '')) for x in (m.group(1), m.group(2)) if x}
            except ValueError:
                continue
            if nums & JOINT_RATIO_COUNTS:
                ctx = text[max(0, m.start() - 16):m.end() + 8].replace('\n', ' ')
                errs.append(f'{label} {path}: 공동(양 캠퍼스) 합산 인원에 한 캠퍼스 분모 비율 — "{m.group(0)}" ({ctx[:80]}) → 양 캠퍼스 학부 재학생 기준으로 고칠 것')


def check_joint_ratio():
    """공동 총회(양 캠퍼스 합산) 인원에 단일 캠퍼스 분모 비율이 붙은 문장 검사(죽전·천안 잠금 자료 + 공개 자료)."""
    errs = []
    if isinstance(STAFF_PAYLOAD, dict):
        _joint_ratio_scan('죽전 특별 보고·업무 참고', STAFF_PAYLOAD, errs)
    _joint_ratio_scan('data-jukjeon.js', o_pub, errs)
    try:
        _cp = os.path.join(HERE, 'staff-cheonan.enc.json')
        if os.path.exists(_cp) and _pw:
            _ce = _CN_STAFF_CACHE.get('j')
            if _ce is None:
                _ce = _dec_staff(json.load(open(_cp, encoding='utf8')))
                _CN_STAFF_CACHE['j'] = _ce
            _joint_ratio_scan('천안 특별 보고·업무 참고', _ce, errs)
    except Exception:  # noqa: BLE001 - 복호화 실패는 check_campus가 보고
        pass
    try:
        _dc = os.path.join(HERE, 'data-cheonan.js')
        if os.path.exists(_dc):
            _dt = open(_dc, encoding='utf8').read()
            _joint_ratio_scan('data-cheonan.js', json.loads(_dt[_dt.index('=') + 1:].strip().rstrip(';')), errs)
    except Exception:  # noqa: BLE001
        pass
    return errs
