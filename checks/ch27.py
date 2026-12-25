# -*- coding: utf-8 -*-
"""27장 업무용 잠금·통합 암호화 · 평문 누출 검사 — 장별 검사 파일(2026-12-25 4차 최적화).

common.py 의 이름 공간에서 실행됩니다(공통 함수·자료 읽기는 common.py).
구획(# @@SEG)은 원래 실행 순서를 지키기 위한 것이며 common.SEGMENT_ORDER 가 차례로 실행합니다.
실행 입구: check_data.py(자료 검사) · check_full.py(자료+화면·코드).
"""

# @@SEG 1


# ── 2026-12-20 관계자 잠금 통합·평문 누출 검사 ───────────────────────────────
def _walk_keys(x, skip=('staff_enc', 'et_enc')):
    if isinstance(x, dict):
        for k, v in x.items():
            if k in skip and x is o_pub:
                continue
            yield k
            yield from _walk_keys(v, skip)
    elif isinstance(x, list):
        for v in x:
            yield from _walk_keys(v, skip)


def check_staff_lock_plaintext():
    errs = []
    # ① 공개 data.js 평문 영역(o_pub)에 민감 키·필드가 남아 있지 않아야 한다.
    forbidden_keys = {'special', 'updated_special', 'updated_et', 'rule_short', 'rule_point', 'rule_detail',
                      'rule_dup_of', 'rule_sum', 'rule_facts', 'et_keys', 'verdict', 'et_enc', 'everytime'}
    _keys = list(_walk_keys(o_pub))
    for _k in sorted(set(_keys) & forbidden_keys):
        errs.append(f'data.js 평문: 민감 키 "{_k}"가 남아 있음 — staff_enc 안으로 옮기고 키 자체를 지울 것')
    if not isinstance(o_pub.get('staff_enc'), dict) or not o_pub['staff_enc'].get('ct'):
        errs.append('staff.enc.json: 관계자 잠금 통합 암호문(staff_enc) 없음 — 특별 보고·업무 참고·규정 판정·카카오톡 재료를 staff_enc로 잠글 것')
    else:
        if o_pub['staff_enc'].get('kdf') != 'argon2id':
            errs.append('staff.enc.json: staff_enc.kdf가 argon2id가 아님 — Argon2id(메모리 64MiB·반복 3회·병렬 1·salt 16B·32바이트 키)로 암호화할 것')
    # 2026-12-25 2차 최적화: 암호문은 data.js 밖 staff.enc.json에만 둔다(잠금 전 공개 방문자는 내려받지 않는다).
    if '"staff_enc"' in D:
        errs.append('data.js: staff_enc 암호문이 아직 data.js 안에 있음 — staff.enc.json으로 분리할 것')
    if o_pub.get('staff_enc_url') != 'staff-jukjeon.enc.json':
        errs.append('data-jukjeon.js: staff_enc_url 포인터("staff-jukjeon.enc.json") 없음 — 잠금 해제 때 그 파일을 불러오도록 둘 것')
    if _STAFF_ENC_EXT is None and '"staff_enc"' not in D:
        errs.append('dku-student-briefing/staff-jukjeon.enc.json 없음 — data-jukjeon.js의 staff_enc를 분리해 둘 것')
    for _k in ('special', 'updated_special', 'updated_et'):
        if _k in (o_pub.get('meta') or {}):
            errs.append(f'data.js 평문 meta.{_k}가 남아 있음 — meta.special 전체를 staff_enc 안으로 옮길 것')
    if 'everytime' in ((o_pub.get('meta') or {}).get('source_status') or {}):
        errs.append('data.js 평문 meta.source_status.everytime이 남아 있음 — staff_enc 안으로 옮길 것')
    for _p in o_pub.get('posts') or []:
        if not isinstance(_p, dict):
            continue
        _pid = _p.get('id')
        for _k in _p:
            if _k.startswith('rule') or _k in ('rule_short', 'rule_point', 'rule_detail', 'rule_dup_of'):
                errs.append(f'data.js 평문 게시물 {_pid}: 규정 판정 키 "{_k}"가 남아 있음 — staff_enc 안으로 옮길 것')
        for _f in _p.get('facts') or []:
            if isinstance(_f, list) and _f and _f[0] == '회칙 준수':
                errs.append(f'data.js 평문 게시물 {_pid}: "회칙 준수" 판정 행이 남아 있음 — staff_enc 안으로 옮길 것')
        if re.search(r'\[(?:이상 없음|확인 필요|기한 초과 의심)\]', str(_p.get('sum') or '')):
            errs.append(f'data.js 평문 게시물 {_pid}: 요약에 규정 판정 문장이 남아 있음 — staff_enc 안으로 옮길 것')
    _pub_json = json.dumps({k: v for k, v in o_pub.items() if k not in ('staff_enc', 'et_enc')}, ensure_ascii=False)
    for _tok, _why in (('회칙 준수', '게시물 규정 판정'), ('[확인 필요]', '규정 판정'), ('[기한 초과 의심]', '규정 판정'),
                       ('[이상 없음]', '규정 판정'), ('"rule_short"', '규정 판정 필드'), ('"rule_point"', '규정 판정 필드'),
                       ('"rule_detail"', '규정 판정 필드'), ('"rule_dup_of"', '규정 판정 필드')):
        if _tok in _pub_json:
            errs.append(f'data.js 평문: {_why} 흔적 "{_tok}"이 남아 있음 — staff_enc 안으로 옮길 것')

    # ② 실제 민감 문자열(특별 보고 사안·내용, 규정 판정, 카카오톡 재료, 업무 참고)이 평문 자료·공개 문서에 새지 않았는지.
    sens = set()
    def _add(x, minlen=14):
        if isinstance(x, str):
            t = x.strip()
            if len(t) >= minlen and 'http' not in t and not re.fullmatch(r'[\d.\-:() T]+', t):
                sens.add(t)
        elif isinstance(x, list):
            for y in x:
                _add(y, minlen)
        elif isinstance(x, dict):
            for k, y in x.items():
                if k in ('facts_key', 'post_id', 'link', 'links', 'url', 'u'):
                    continue
                _add(y, minlen)
    if isinstance(STAFF_PAYLOAD, dict):
        sp = STAFF_PAYLOAD.get('special')
        if isinstance(sp, dict):
            for t in sp.get('topics') or []:
                if not isinstance(t, dict):
                    continue
                for k in ('title', 'short', 'rule_point', 'gist', 'spread', 'impact', 'change_detail', 'note'):
                    _add(t.get(k))
                _add(t.get('key'), 6)
                for k in ('brief', 'verdict', 'deep', 'legal', 'report'):
                    _add(t.get(k))
        pr = STAFF_PAYLOAD.get('posts')
        if isinstance(pr, dict):
            for _pid, r in pr.items():
                if not isinstance(r, dict):
                    continue
                # rule_short는 공개 게시물 제목에서 온 짧은 이름이라 공개 자료와 겹칠 수 있어 내용 검사에서 뺀다(키 검사로 잡음).
                for k in ('rule_point', 'rule_sum', 'rule_facts'):
                    _add(r.get(k), 10)
                _add(r.get('rule_detail') or {}, 10)
        et = STAFF_PAYLOAD.get('everytime')
        if isinstance(et, dict):
            _add(et.get('summary') or [])
            _add(et.get('summary_by_period') or {})
            _add(et.get('brief') or [])
            for t in et.get('topics') or []:
                if not isinstance(t, dict):
                    continue
                for k in ('key', 'title', 'short', 'gist'):
                    _add(t.get(k), 10)
                _add(t.get('picks') or [], 16)
    _jpub = json.dumps({k: v for k, v in o_pub.items() if k not in ('staff_enc', 'et_enc')}, ensure_ascii=False)
    _files_now = {}
    for _fn in ('index.html', 'app.js', 'styles.css', 'manifest.json'):
        _fp = os.path.join(HERE, _fn)
        _files_now[_fn] = open(_fp, encoding='utf8').read() if os.path.exists(_fp) else ''
    for _st in sorted(sens, key=len, reverse=True):
        # 너무 짧거나 공개 UI 문구와 겹칠 수 있는 보통명사는 제외(길이 8 이상만 이미 _add에서 걸름)
        if _st in _jpub:
            errs.append(f'data.js 평문: 민감 내용 "{_st[:36]}" 노출 — staff_enc 안으로 옮길 것')
        for _fn, _txt in _files_now.items():
            if _st in _txt:
                errs.append(f'{_fn}: 민감 내용 "{_st[:36]}" 노출 — 공개 문서에 평문으로 남기지 말 것')
    return errs
