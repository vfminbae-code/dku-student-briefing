# -*- coding: utf-8 -*-
"""31장 단계 기준(평시·관심·주의·긴급)과 stage_reason — 장별 검사 파일(2026-12-25 4차 최적화).

common.py 의 이름 공간에서 실행됩니다(공통 함수·자료 읽기는 common.py).
구획(# @@SEG)은 원래 실행 순서를 지키기 위한 것이며 common.SEGMENT_ORDER 가 차례로 실행합니다.
실행 입구: check_data.py(자료 검사) · check_full.py(자료+화면·코드).
"""

# @@SEG 1

# ── 특별보고 검사 ────────────────────────────────────────
topics = o['meta'].get('special', {}).get('topics', [])
# ── 특별 보고 게시 기간(until) = 마지막 관련 글 + 단계별 기간 (2026-12-19) ──
# 긴급 30일 · 주의 14일 · 관심 10일 · 평시 3일. 게시 기간이 규칙과 다르면 실패.
UNTIL_DAYS = {'긴급': 30, '주의': 14, '관심': 10, '평시': 3}
for _t in topics:
    _wu = '특별보고 ' + str(_t.get('title') or '')[:20]
    _lv = str(_t.get('level') or '')
    _last = str(_t.get('last') or '')[:10]
    _until = str(_t.get('until') or '')[:10]
    if not re.match(r'^\d{4}-\d{2}-\d{2}$', _until):
        out.append(f'{_wu}: 게시 기간(until) 없음/형식 오류 — 마지막 글(last)+단계별 기간으로 계산할 것')
        continue
    if _lv not in UNTIL_DAYS:
        out.append(f'{_wu}: 단계 "{_lv}"에 대한 게시 기간 규칙 없음')
        continue
    try:
        _ld = datetime.date.fromisoformat(_last)
        _ud = datetime.date.fromisoformat(_until)
    except ValueError:
        out.append(f'{_wu}: last/until 날짜 형식 오류')
        continue
    _exp_until = _ld + datetime.timedelta(days=UNTIL_DAYS[_lv])
    if _ud != _exp_until:
        out.append(f'{_wu}: 게시 기간(until {_until}) ≠ last {_last} + {_lv} {UNTIL_DAYS[_lv]}일 = {_exp_until.isoformat()} — 규칙대로 다시 계산할 것')

# @@SEG 2

# 2026-12-19 업데이트 단계 체계: 출처별 단계(meta.source_status)·방학 시간표(meta.vacation)
_SS = o.get('meta', {}).get('source_status')
if not isinstance(_SS, dict):
    out.append('meta.source_status 없음 — 출처별 단계(instagram·press·everytime)를 기록할 것')
else:
    for _src in ('instagram', 'press', 'everytime', 'special'):
        _x = _SS.get(_src)
        if not isinstance(_x, dict):
            out.append(f'meta.source_status.{_src} 없음')
            continue
        if _x.get('level') not in ('평시', '관심', '주의', '긴급'):
            out.append(f'meta.source_status.{_src}.level "{_x.get("level")}" 값 오류 — 평시·관심·주의·긴급 가운데 하나(주요·참고·경계 폐지)')
        if not str(_x.get('stage_reason') or '').strip():
            out.append(f'meta.source_status.{_src}.stage_reason 없음 — 단계 이유 한 줄을 기록할 것')
    _etss = _SS.get('everytime') or {}
    if not isinstance(_etss.get('new_posts'), int) or isinstance(_etss.get('new_posts'), bool) or _etss.get('new_posts') < 0:
        out.append('meta.source_status.everytime.new_posts 없음 — 이번 점검의 새 글 수(정수)를 기록할 것')
    if not isinstance(_etss.get('usage_saver'), bool):
        out.append('meta.source_status.everytime.usage_saver 없음 — 사용량 절약 모드 여부(true/false)를 기록할 것')
    if str(_etss.get('reason') or '').strip():
        out.append('meta.source_status.everytime.reason이 평문에 남아 있음 — 단계 이유는 et_enc 안으로 옮겨 잠금 해제 뒤에만 보일 것')
    for _k in ('collected_at', 'last_check'):
        if not re.match(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}$', str(_etss.get(_k) or '')):
            out.append(f'meta.source_status.everytime.{_k} 없음/형식 오류 — 기준 시각(collected_at)과 마지막 점검(last_check)을 분리 기록할 것')
    if not str(_etss.get('last_check_note') or '').strip():
        out.append('meta.source_status.everytime.last_check_note 없음 — 마지막 점검 결과(예: 변동 없음)를 기록할 것')
    if not isinstance(_etss.get('checked_count'), int) or isinstance(_etss.get('checked_count'), bool) or _etss.get('checked_count') < 0:
        out.append('meta.source_status.everytime.checked_count 없음/오류 — 이번 점검에서 확인한 글 수(0 이상 정수)를 기록할 것')
    if not isinstance(_etss.get('new_related_posts'), int) or isinstance(_etss.get('new_related_posts'), bool) or _etss.get('new_related_posts') < 0:
        out.append('meta.source_status.everytime.new_related_posts 없음/오류 — 이번 점검에서 새로 반영한 관련 글 수(0 이상 정수)를 기록할 것')
    elif _etss.get('new_related_posts') > 0 and '변동 없음' in str(_etss.get('last_check_note') or ''):
        out.append(f"meta.source_status.everytime.new_related_posts {_etss.get('new_related_posts')}건인데 last_check_note에 '변동 없음'이 들어감 — 새 관련 글이 0건일 때만 변동 없음으로 쓸 것")
    elif _etss.get('new_related_posts') == 0 and '변동 없음' not in str(_etss.get('last_check_note') or ''):
        out.append('meta.source_status.everytime.new_related_posts가 0건이면 last_check_note에 "변동 없음"을 기록할 것')
    if _etss.get('last_check') and _etss.get('last_check') != str(o.get('meta', {}).get('updated_et') or ''):
        out.append(f"meta.source_status.everytime.last_check {_etss.get('last_check')} ≠ meta.updated_et {o.get('meta', {}).get('updated_et')} — 같은 값으로 맞출 것")
_se57 = o_pub.get('staff_enc')
if not isinstance(_se57, dict) or not _se57.get('ct'):
    out.append('data.js: 관계자 잠금 통합 암호문(staff_enc) 없음 — 특별 보고·업무 참고·규정 판정·카카오톡 재료를 staff_enc로 잠글 것')
elif _se57.get('kdf') != 'argon2id':
    out.append('staff_enc.kdf가 "argon2id"가 아님 — Argon2id(메모리 64MiB·반복 3회·병렬 1·salt 16B·32바이트 키)로 암호화할 것')
if isinstance(_se57, dict) and _se57.get('ct') and _se57.get('z') != 'gzip':
    out.append('staff_enc에 "z":"gzip" 없음 — 암호화 전 gzip 압축(2026-12-25 3차 최적화)으로 다시 잠글 것')
if isinstance(STAFF_PAYLOAD, dict):
    _ss_et = (_SS or {}).get('everytime') or {}
    # 복호화한 everytime.mode 와 source_status.everytime.level 이 같은지 본다(아래 check_everytime 에서도 대조).
    if isinstance(o.get('everytime'), dict) and o['everytime'].get('mode') and _ss_et.get('level') and _ss_et.get('level') != o['everytime'].get('mode'):
        out.append(f'meta.source_status.everytime.level "{_ss_et.get("level")}" ≠ everytime.mode "{o["everytime"].get("mode")}" — 같은 값으로 맞출 것')

# @@SEG 3


# ── 2026-12-20 #11641 4단계(평시·관심·주의·긴급) 규칙 검사 ────────────────────
STAGES4 = ('평시', '관심', '주의', '긴급')
STAGE_RANK4 = {'평시': 0, '관심': 1, '주의': 2, '긴급': 3}
STAGE_DEF4 = {'평시': '평소 상태', '관심': '지켜볼 동향 있음', '주의': '집단행동이 준비되는 중', '긴급': '실제 행동·사고 발생'}
URGENT_FACT_RE = re.compile(r'점거|수업\s*거부|안전\s*사고|항의\s*방문|농성|천막|집회[^\n]{0,24}(?:실제|진행|개최|열림|열려|중)|실제\s*(?:행동|집회)')
STAGE_FACT_RE = re.compile(r'시국선언|성명|언론|보도|집회|총회|총의조사|투표|서명|갈등|사고|점거|수업\s*거부|항의|요구|안전|공식\s*공지|학칙|학교')


def _et_num_stage(t):
    """커뮤니티 숫자(최근 24시간 새 글·최고 공감·HOT)만으로 볼 수 있는 단계."""
    sp7 = t.get('spark7') if isinstance(t.get('spark7'), list) else []
    today = 0
    if sp7:
        try:
            today = int(sp7[-1] or 0)
        except (TypeError, ValueError):
            today = 0
    m = t.get('metrics') if isinstance(t.get('metrics'), dict) else {}
    likes = m.get('top_likes')
    try:
        likes = float(likes) if likes is not None else 0.0
    except (TypeError, ValueError):
        likes = 0.0
    hot = str(m.get('hot') or '')
    hot_on = bool(hot) and ('제외' not in hot) and (('면' in hot) or ('진입' in hot) or ('위' in hot))
    if today >= 50 or hot_on:
        return 2
    if today >= 10 or likes >= 50:
        return 1
    return 0


def check_stage_rules():
    """4단계 규칙(WRITING-GUIDE 31장) 검사 — 오류는 out, 경고는 WARN으로 돌려준다."""
    errs, warns = [], []
    ss = (o.get('meta') or {}).get('source_status') or {}
    # ① 출처별 단계 — 4단계 가운데 하나 + stage_reason
    for src in ('instagram', 'press', 'everytime', 'special'):
        x = ss.get(src) if isinstance(ss, dict) else None
        if not isinstance(x, dict):
            errs.append(f'meta.source_status.{src} 없음 — 출처별 단계와 stage_reason을 기록할 것')
            continue
        lv = x.get('level')
        if lv not in STAGES4:
            errs.append(f'meta.source_status.{src}.level "{lv}" — 4단계(평시·관심·주의·긴급) 가운데 하나만 쓸 것(주요·참고·경계 폐지)')
        if not str(x.get('stage_reason') or '').strip():
            errs.append(f'meta.source_status.{src}.stage_reason 없음 — 단계 이유 한 줄을 기록할 것')
    # ② 특별 보고 사안 — level·stage_reason
    sp_topics = (((o.get('meta') or {}).get('special') or {}).get('topics') or [])
    sp_lv = []
    for t in sp_topics:
        if not isinstance(t, dict):
            continue
        k = str(t.get('key') or t.get('title') or '')[:24]
        lv = t.get('level')
        if lv not in STAGES4:
            errs.append(f'특별보고 {k}: level "{lv}" — 4단계(평시·관심·주의·긴급) 가운데 하나만 쓸 것(주요·참고·경계 폐지)')
        else:
            sp_lv.append(lv)
        if not str(t.get('stage_reason') or '').strip():
            errs.append(f'특별보고 {k}: stage_reason 없음 — 단계를 바꾼 이유 한 줄을 기록할 것')
    if sp_lv:
        exp_sp = max(sp_lv, key=lambda v: STAGE_RANK4[v])
        sssp = (ss.get('special') or {}).get('level') if isinstance(ss.get('special'), dict) else None
        if sssp and sssp != exp_sp:
            errs.append(f'meta.source_status.special.level "{sssp}" ≠ 특별 보고 사안 최고 단계 "{exp_sp}" — 사안 최고 단계로 맞출 것')
    # ③ 업무 참고 사안 — level·stage_reason, 탭 단계 = 사안 최고 단계
    if isinstance(ET, dict):
        if str(ET.get('mode') or '') not in STAGES4:
            errs.append(f'everytime.mode "{ET.get("mode")}" — 4단계(평시·관심·주의·긴급) 가운데 하나만 쓸 것')
        et_lv = []
        for t in (ET.get('topics') or []):
            if not isinstance(t, dict):
                continue
            k = str(t.get('key') or t.get('title') or '')[:24]
            lv = str(t.get('level') or '')
            if lv not in STAGES4:
                errs.append(f'everytime {k}: level "{lv}" — 4단계(평시·관심·주의·긴급) 가운데 하나만 쓸 것(경계·참고·주목 폐지)')
            else:
                et_lv.append(lv)
            if not str(t.get('stage_reason') or '').strip():
                errs.append(f'everytime {k}: stage_reason 없음 — 단계를 바꾼 이유 한 줄을 기록할 것')
        if et_lv:
            exp_et = max(et_lv, key=lambda v: STAGE_RANK4[v])
            if str(ET.get('mode') or '') != exp_et:
                errs.append(f'everytime.mode "{ET.get("mode")}" ≠ 사안 최고 단계 "{exp_et}" — 사안 최고 단계로 맞출 것(이미 check_everytime에서도 검사)')
        # ⑤ 커뮤니티 숫자만으로 두 단계 이상 올렸으면 경고
        for t in (ET.get('topics') or []):
            if not isinstance(t, dict):
                continue
            lv = str(t.get('level') or '')
            if lv not in STAGE_RANK4:
                continue
            key = str(t.get('key') or t.get('title') or '')[:24]
            num_lv = _et_num_stage(t)
            rs = str(t.get('stage_reason') or '')
            if STAGE_RANK4[lv] - num_lv >= 2 and not STAGE_FACT_RE.search(rs):
                warns.append(f'everytime 사안 {key} 단계 {lv} — 커뮤니티 숫자만으로 두 단계 이상 올림(숫자 기준 {STAGES4[num_lv]}, 이유에 사실 근거 없음)')
            if lv == '긴급' and not STAGE_FACT_RE.search(rs):
                warns.append(f'everytime 사안 {key} 단계 긴급 — 커뮤니티 숫자만으로는 긴급이 될 수 없음')
            # ⑥ 72시간(3일) 새 동향 없는데 평시가 아니면 경고
            to = str(t.get('to') or '')[:10]
            try:
                td = datetime.date.fromisoformat(to)
            except ValueError:
                td = None
            if lv != '평시' and td and (REFD - td).days >= 3:
                warns.append(f'everytime 사안 {key} 단계 {lv} — 마지막 글({to}) 뒤 72시간 새 동향 없음. 평시로 내릴 것(예정 날짜 남으면 보류)')
    # ⑥ 특별 보고 사안: 72시간 새 동향 없는데 평시가 아니면 경고 (예정 날짜 남으면 제외)
    for t in sp_topics:
        if not isinstance(t, dict) or t.get('closed'):
            continue
        lv = t.get('level')
        if lv not in STAGE_RANK4 or lv == '평시':
            continue
        last = str(t.get('last') or '')[:10]
        try:
            ld = datetime.date.fromisoformat(last)
        except ValueError:
            continue
        if (REFD - ld).days < 3:
            continue
        R = t.get('report') if isinstance(t.get('report'), dict) else {}
        future = False
        for d in (R.get('deadlines') or []):
            if isinstance(d, dict) and re.match(r'^\d{4}-\d{2}-\d{2}$', str(d.get('date') or '')):
                try:
                    if datetime.date.fromisoformat(str(d['date'])[:10]) >= REFD:
                        future = True
                except ValueError:
                    pass
        if not future:
            warns.append(f"특별보고 {str(t.get('key') or '')[:24]} 단계 {lv} — 마지막 소식({last}) 뒤 72시간 새 동향 없고 예정 날짜도 없음. 평시로 내릴 것")
    # ④ 4단계 외 이름(주요·참고·경계)을 단계 자리에 쓰면 오류 — app.js의 단계 목록 확인
    app = globals().get('_app', '') or open(os.path.join(HERE, 'app.js'), encoding='utf8').read()
    for _var in ('LV', 'SPLV', 'ETLV', 'SEVC', 'TIP_STAGE'):
        m = re.search(r'(?:const\s+|[,;]\s*)' + _var + r'=(\[[^\]]*\]|\{[^}]*\})', app)
        if not m:
            errs.append(f'app.js: 단계 목록 {_var} 없음 — 4단계(평시·관심·주의·긴급)만 쓸 것')
            continue
        _lit = m.group(1)
        keys = re.findall(r"'([^']+)'", _lit) if _lit.startswith('[') else re.findall(r"'([^']+)'\s*:", _lit)
        bad = [x for x in keys if x not in STAGES4]
        if bad:
            errs.append(f'app.js: {_var}에 4단계 밖 이름({", ".join(bad)})이 있음 — 주요·참고·경계 폐지')
        missing = [x for x in STAGES4 if x not in keys]
        if missing and _var in ('LV', 'SPLV', 'ETLV', 'SEVC', 'TIP_STAGE'):
            errs.append(f'app.js: {_var}에 4단계 가운데 빠진 단계({", ".join(missing)}) — 평시·관심·주의·긴급을 모두 둘 것')
    # ⑤ 긴급인데 [2]의 긴급 사실(집회·점거·수업 거부 진행, 안전사고, 항의 방문)이 자료에 없으면 경고
    all_lv = []
    for _src in ('instagram', 'press', 'everytime', 'special'):
        if isinstance(ss.get(_src), dict) and ss[_src].get('level') in STAGES4:
            all_lv.append(ss[_src]['level'])
    all_lv += sp_lv
    if isinstance(ET, dict):
        all_lv += [str(t.get('level')) for t in (ET.get('topics') or []) if isinstance(t, dict) and t.get('level') in STAGES4]
    if '긴급' in all_lv:
        blob = json.dumps({'_sp': sp_topics, '_et': ET if isinstance(ET, dict) else {}}, ensure_ascii=False)
        if not URGENT_FACT_RE.search(blob):
            warns.append('긴급 단계 사안이 있으나 실제 행동·사고(집회·점거·수업 거부 진행, 안전사고, 학교 대상 공식 요구·항의 방문) 사실이 자료에 없음')
    return errs, warns
