# -*- coding: utf-8 -*-
"""죽전 학생자치 브리핑 검사 공통 모듈 (2026-12-25 4차 최적화).

- 공통 함수: 자료 읽기·관계자 잠금 암호문 복호화·기준일·공통 도구(문체·개인정보·날짜) + 실행/태그/출력 도우미.
- 검사 규칙은 장별 파일 `checks/chXX.py`(자료 검사)와 `checks/ch_code.py`·`checks/ch25.py`(화면·코드 검사, full 전용)에 있다.
- `check_data.py`는 자료 검사 장만, `check_full.py`는 모든 장을 불러와 실행한다.
- 실패 줄 끝에는 `해당 파일: checks/chXX.py`가 붙는다(어느 파일을 열어 고칠지).
"""
import json, os, re, sys, datetime
import base64 as _b64
# 공개 파일 업무 참고 누출 검사용 키워드(2026-12-19) — 검사기 자체에 낱말이 남지 않게 base64로 둡니다.
_LEAK = json.loads(_b64.b64decode('eyJhbGwiOiBbIuqzoOugpOuMgCDstJ3tmowiLCAi6rOg66Ck64yAIO2VmeyDney0ne2ajCIsICLsnITsnqUg7Y+s6rWQIiwgIuyghOyghCBBSSIsICLsoITsnpDsoITquLDqs7XtlZnqs7wgQUkiLCAi6rWt7KCc6riw7JeF7ZmY6rK966GgIiwgIu2VmeyDne2ajOu5hCAyMOunjCIsICLsl7Trnozsi6Qg7JOw66CI6riw7Ya1IiwgIu2DhO2VteyGjOy2lCDrhbzsn4EiLCAi7KO86rCEIOy1nOuLpCDrjJPquIAiLCAi64+E7ISc6rSAIOyVsSDqsJzshKAg7KeA7JewIiwgImXrn6zri50g7KCR7IaNIOyepeyVoCJdLCAiZmlsZXMiOiBbIuqzoOugpOuMgCIsICLsnITsnqUg7Y+s6rWQIiwgIuq1reygnOq4sOyXhe2ZmOqyveuhoCIsICLtlZnsg53tmozruYQiLCAi7Jew7ZWp64+Z7JWE66asIiwgIuyXtOuejOyLpCIsICLsoITsoIQiXSwgIm9sZCI6IFsi7KCE6riw7KCE7J6Q6rO17ZWZ6rO8IiwgIuyghOyghCBBSSIsICLso7zqsIQg7LWc64ukIOuMk+q4gCJdfQ==').decode('utf-8'))

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # checks/engine.py → dku-student-briefing/
# 2026-12-25 천안캠퍼스 1단계: 공개 자료 정본은 캠퍼스별 `data-jukjeon.js` / `data-cheonan.js`,
# 잠금 암호문 정본은 `staff-jukjeon.enc.json` / `staff-cheonan.enc.json`이다(옛 data.js·staff.enc.json은 읽기 폴백).
_J_DATA = os.path.join(HERE, 'data-jukjeon.js')
if not os.path.exists(_J_DATA):
    _J_DATA = os.path.join(HERE, 'data.js')
D = open(_J_DATA, encoding='utf8').read()
o_pub = json.loads(D[D.index('=') + 1:].strip().rstrip(';'))
# 2026-12-25 2차 최적화: 관계자 잠금 암호문(staff_enc)은 공개 자료 밖 `staff-jukjeon.enc.json`으로 분리했다.
# 기존 검사 로직을 그대로 쓰기 위해 분리 파일을 읽어 o_pub['staff_enc']로 넣어 두고, 공개 평문 검사는 이 키를 빼고 본다.
_STAFF_ENC_FILE = os.path.join(HERE, 'staff-jukjeon.enc.json')
if not os.path.exists(_STAFF_ENC_FILE):
    _STAFF_ENC_FILE = os.path.join(HERE, 'staff.enc.json')
_STAFF_ENC_EXT = None
_STAFF_ENC_ERR = None
if not (isinstance(o_pub.get('staff_enc'), dict) and o_pub['staff_enc'].get('ct')):
    if os.path.exists(_STAFF_ENC_FILE):
        try:
            _j = json.load(open(_STAFF_ENC_FILE, encoding='utf-8'))
            if isinstance(_j, dict) and _j.get('ct'):
                _STAFF_ENC_EXT = _j
                o_pub['staff_enc'] = _j
            else:
                _STAFF_ENC_ERR = 'staff.enc.json: 암호문(ct) 없음 — work/dku/encrypt_et.py로 다시 잠글 것'
        except Exception as _exc:  # noqa: BLE001
            _STAFF_ENC_ERR = f'staff.enc.json 읽기 실패: {_exc}'
import copy as _cp
o = _cp.deepcopy(o_pub)   # 검사용 논리 자료(평문 + staff_enc 복호화 결과를 합친 것)


def _guide_text():
    """WRITING-GUIDE.md(장 목차) + guide/*.md(장별 본문) + CHANGELOG.md를 합쳐 읽는다(2026-12-25 2차 최적화)."""
    _parts = []
    for _g in ('WRITING-GUIDE.md', 'CHANGELOG.md', 'CHANGELOG-archive.md'):
        _p = os.path.join(HERE, _g)
        if os.path.exists(_p):
            _parts.append(open(_p, encoding='utf8').read())
    _gd = os.path.join(HERE, 'guide')
    if os.path.isdir(_gd):
        for _gf in sorted(os.listdir(_gd)):
            if _gf.endswith('.md'):
                _parts.append(open(os.path.join(_gd, _gf), encoding='utf8').read())
    return '\n'.join(_parts)
class _MsgList(list):
    """검사 실패·경고 목록 — append 한 코드가 어느 검사 파일에서 나왔는지 함께 기록한다."""

    def __init__(self, *a):
        super().__init__(*a)
        self.orig = []

    def append(self, item):
        super().append(item)
        try:
            fn = os.path.basename(sys._getframe(1).f_code.co_filename)
        except Exception:  # noqa: BLE001
            fn = ''
        self.orig.append(fn)
        return self


def _push_from(msgs, funcname, target=None):
    """함수가 돌려준 실패·경고 목록을 target(out/_WARNS)에 넣고, 그 함수의 장 파일을 출처로 기록한다."""
    tgt = out if target is None else target
    srcf = _FUNC_FILE.get(funcname, '')
    for m in (msgs or []):
        list.append(tgt, m)
        tgt.orig.append(srcf)
    return tgt


out = _MsgList()
_WARNS = _MsgList()
_FONT_REPORT = ''
_CHECK_MODE = os.environ.get('BRIEFING_CHECK_MODE') or ('data' if '--data' in sys.argv else 'full')
_DATA_ONLY = (_CHECK_MODE == 'data')   # 2026-12-25 3차: 자료 검사 모드(화면·코드 검사 생략)
if _STAFF_ENC_ERR:
    out.append(_STAFF_ENC_ERR)

# ── 2026-12-20 관계자 잠금 통합 페이로드(staff_enc) 복호화 ─────────────────────
# 공개 data.js에는 특별 보고·업무 참고·게시물 규정 판정·카카오톡 보고 재료가 staff_enc 안에만 있다.
# 기존 검사들이 그대로 돌도록 복호화 결과를 논리 자료 o에 합치고, 평문 누출 검사는 o_pub로 따로 한다.
STAFF_PAYLOAD = None
STAFF_SRC = None
def _dec_staff(enc):
    import base64 as _b64x
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    salt = _b64x.b64decode(enc['s']); iv = _b64x.b64decode(enc['iv']); ct = _b64x.b64decode(enc['ct'])
    if enc.get('kdf') == 'argon2id':
        try:
            from argon2.low_level import Type, hash_secret_raw
            key = hash_secret_raw(secret=_pw.encode('utf-8'), salt=salt, time_cost=3, memory_cost=65536,
                                  parallelism=1, hash_len=32, type=Type.ID)
        except ImportError:
            from cryptography.hazmat.primitives.kdf.argon2 import Argon2id
            key = Argon2id(salt=salt, length=32, iterations=3, lanes=1, memory_cost=65536).derive(_pw.encode('utf-8'))
    elif not enc.get('kdf'):
        from cryptography.hazmat.primitives import hashes
        from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=100000).derive(_pw.encode('utf-8'))
    else:
        raise ValueError(f"알 수 없는 kdf: {enc.get('kdf')!r}")
    raw = AESGCM(key).decrypt(iv, ct, None)
    if enc.get('z') == 'gzip':   # 2026-12-25 3차 최적화: 암호화 전 gzip 압축
        import gzip as _gz
        raw = _gz.decompress(raw)
    return json.loads(raw)

_pw = os.environ.get('EVERYTIME_TAB_PASSWORD')
_enc57 = o_pub.get('staff_enc') if isinstance(o_pub.get('staff_enc'), dict) else None
if _enc57 and _enc57.get('ct'):
    if _pw:
        try:
            STAFF_PAYLOAD = _dec_staff(_enc57); STAFF_SRC = 'staff.enc.json(복호화)' if _STAFF_ENC_EXT else 'data.js staff_enc(복호화)'
        except Exception as _exc:  # noqa: BLE001
            out.append(f'staff_enc 복호화 실패: {_exc}')
    else:
        out.append('data.js: staff_enc가 있으나 EVERYTIME_TAB_PASSWORD가 없어 복호화하지 못했습니다.')
elif isinstance(o_pub.get('et_enc'), dict) and o_pub['et_enc'].get('ct'):
    # 옛 구조(업무 참고 단독 암호문) — 새 통합 구조가 아니므로 아래 누출 검사에서도 실패한다.
    if _pw:
        try:
            STAFF_PAYLOAD = {'v': 1, 'meta': {}, 'everytime': _dec_staff(o_pub['et_enc']), 'posts': {}}
            STAFF_SRC = 'data.js et_enc(legacy 복호화)'
        except Exception as _exc:  # noqa: BLE001
            out.append(f'et_enc 복호화 실패: {_exc}')
if STAFF_PAYLOAD is None and not any('복호화 실패' in x for x in out):
    _spf = os.path.join(HERE, '..', 'work', 'dku', 'staff_current.json')
    if os.path.exists(_spf):
        try:
            STAFF_PAYLOAD = json.load(open(_spf, encoding='utf-8')); STAFF_SRC = os.path.normpath(_spf)
        except Exception:  # noqa: BLE001
            pass
if isinstance(STAFF_PAYLOAD, dict):
    _sm = STAFF_PAYLOAD.get('meta') if isinstance(STAFF_PAYLOAD.get('meta'), dict) else {}
    for _k in ('updated_special', 'updated_et'):
        if _k in _sm: o.setdefault('meta', {})[_k] = _sm[_k]
    if isinstance(_sm.get('source_status'), dict):
        for _sk in ('everytime', 'special'):
            if _sk in _sm['source_status']:
                o.setdefault('meta', {}).setdefault('source_status', {})[_sk] = _sm['source_status'][_sk]
    if isinstance(STAFF_PAYLOAD.get('special'), dict):
        o.setdefault('meta', {})['special'] = STAFF_PAYLOAD['special']
    if isinstance(STAFF_PAYLOAD.get('everytime'), dict):
        o['everytime'] = STAFF_PAYLOAD['everytime']
    _pr = STAFF_PAYLOAD.get('posts') if isinstance(STAFF_PAYLOAD.get('posts'), dict) else {}
    for _p in o.get('posts') or []:
        _r = _pr.get(str(_p.get('id')))
        if not isinstance(_r, dict): continue
        for _k in ('rule_short', 'rule_point', 'rule_detail', 'rule_dup_of'):
            if _k in _r: _p[_k] = _r[_k]
        if isinstance(_r.get('rule_facts'), list):
            _p.setdefault('facts', []).extend([['회칙 준수', _x] for _x in _r['rule_facts']])
        if _r.get('rule_sum'):
            _p['sum'] = (str(_p.get('sum') or '') + ' ' + str(_r['rule_sum'])).strip()

# ── 2026-12-25 3차 최적화: 확인 시각·자료 버전(status.json) ──
# 시각은 data-*.js·staff meta가 아니라 status.json 한 파일에 캠퍼스별로 둡니다(공개해도 되는 시각만).
STATUS_PATH = os.path.join(HERE, 'status.json')
STATUS = None
try:
    STATUS = json.load(open(STATUS_PATH, encoding='utf-8'))
except Exception as _exc:  # noqa: BLE001
    out.append(f'status.json 없음/읽기 실패: {_exc} — 확인 시각·자료 버전을 status.json 한 파일로 둘 것')
_STATUS_J = (((STATUS or {}).get('campus') or {}).get('jukjeon') or {}) if isinstance(STATUS, dict) else {}
_STATUS_C = (((STATUS or {}).get('campus') or {}).get('cheonan') or {}) if isinstance(STATUS, dict) else {}
if isinstance(_STATUS_J, dict) and _STATUS_J:
    _m = o.setdefault('meta', {})
    for _k in ('updated', 'updated_ig', 'updated_press', 'updated_et', 'updated_special'):
        if _STATUS_J.get(_k): _m[_k] = _STATUS_J[_k]
    if _STATUS_J.get('checked_at') and isinstance(_m.get('collection_status'), dict):
        _m['collection_status']['checked_at'] = _STATUS_J['checked_at']
    _lc = _STATUS_J.get('last_check') or {}
    _ssm = _m.setdefault('source_status', {})
    if _lc.get('instagram'): _ssm.setdefault('instagram', {})['last_check'] = _lc['instagram']
    if _lc.get('press'): _ssm.setdefault('press', {})['last_check'] = _lc['press']
    if _lc.get('everytime'): _ssm.setdefault('everytime', {})['last_check'] = _lc['everytime']
    if _STATUS_J.get('status_asof'):
        _m['status_asof'] = _STATUS_J['status_asof']
        for _t in (((_m.get('special') or {}).get('topics')) or []):
            if isinstance(_t, dict) and not _t.get('status_asof'): _t['status_asof'] = _STATUS_J['status_asof']

# ── 기준일 ──────────────────────────────────────────────
# 자료 기준일(REF)과 보고서 작성일(REPORT)을 구분한다. 단순 수정 시각을 자료 확인 시각으로 쓰지 않는다.
REF = str(o.get('meta', {}).get('updated', ''))[:10]
try:
    REFD = datetime.date.fromisoformat(REF)
except ValueError:
    REFD = datetime.date(2026, 12, 17)
    REF = REFD.isoformat()
REPORT = str(o.get('meta', {}).get('report_date') or REF)[:10]
try:
    REPORTD = datetime.date.fromisoformat(REPORT)
except ValueError:
    REPORTD, REPORT = REFD, REF
RY, RM = REFD.year, REFD.month

def md_year(mo, da):
    """월·일만 적은 날짜의 해 — 기준일(REFD)에 가장 가까운 해를 고른다(해 넘어감 경계 대응)."""
    opts = []
    for _yy in (RY - 1, RY, RY + 1):
        try:
            opts.append(datetime.date(_yy, mo, da))
        except ValueError:
            pass
    if not opts:
        return RY
    return min(opts, key=lambda _d: abs((_d - REFD).days)).year
WD = '월화수목금토일'

# ── 공통 도구 ────────────────────────────────────────────
QUOTE = re.compile(r'「[^」]*」|『[^』]*』|“[^”]*”|‘[^’]*’|"[^"]*"|\'[^\']*\'')
def unq(s):
    """따옴표 안 글(행사명·선언문 제목·인용 발언)은 검사에서 뺀다."""
    return QUOTE.sub(' ', str(s or ''))

BANNED = [
    '추이 지속 확인 필요', '지속 확인 필요', '추이 확인 필요',
    '영향을 줄 수 있음', '가능성이 있음',
    '예측하지 않음', '확대 해석하지 않음', '구분해 해석해야 함',
    '지켜보면', '참고하면', '대응 사안은 아님', '대응할 사안은 아님',
    '공감이 확산', '초기 확산 단계', '에 그침', '크지 않', '반응이 크지 않',
]
SLANG = ['사과대', '미커학부', 'ㄹㅇ', 'ㅋㅋ', 'ㅎㅎ', '가즈아', '레전드', '인싸', '아싸',
         '학식충', '과탑', '빡침', '솔까말', '얼죽아']
# 정식 명칭이 있는 줄임말: 정식 명칭의 앞부분만 쓴 경우를 잡는다(예: 총학생회 → 총학).
ABBR = [
    ('중운위', '중앙운영위원회', re.compile(r'중운위')),
    ('중비대', '중앙비상대책위원회', re.compile(r'중비대')),
    ('총학', '총학생회', re.compile(r'총학(?!생회|생운)')),  # 총학생운영위원회는 정식 명칭
    ('사회대', '사회과학대학', re.compile(r'사회대(?!학)')),
    ('헌재', '헌법재판소', re.compile(r'헌재(?!판)')),
]
LOC = ('회의록', '원문', '공지', '규정', '게시물', '보도', '기사', '자료', '홈페이지',
       '문서', '회칙', '안내', '영상', '발표문', '공고', '목록', '사실표', '공문', '기록')
PAST = re.compile(r'(개최|진행|배부|개방|모집|접수)(함|했|했다)|(개최|진행|배부|개방)(?=\s*[.])')
FUTW = re.compile(r'예정|진행 중|모집 중|접수 중|개최 중')

def sents(s):
    """개조식 문장 나누기. 날짜(12.17.)는 문장 경계로 보지 않는다."""
    parts = re.split(r'(?<=[다음함임됨])\.\s+|(?<=[)\]])\.\s+|(?<=[?!])\s+', str(s or ''))
    return [p.strip() for p in parts if p and p.strip()]

def norm(s):
    return re.sub(r'[\s.,·:;()\[\]{}「」『』"\'‘’“”\-–—~%]', '', str(s or ''))

def look(where, s):
    t = unq(s)
    for b in BANNED:
        if b in t:
            out.append(f'{where}: 금지 표현 "{b}"')
    for b in SLANG:
        if b in t:
            out.append(f'{where}: 줄임말·은어 "{b}"')
    for ab, full, pat in ABBR:
        if pat.search(t):
            out.append(f'{where}: 줄임말 "{ab}" — 정식 명칭 "{full}"으로')
    if re.search(r'니다(?=[.!?)\s]|$)', t):
        out.append(f'{where}: "~습니다" 문체')
    if re.search(r'\d(\.\d)?천(?=[)\s·,.]|$)', t):
        out.append(f'{where}: "4.3천" 식 숫자')
    # '확인 필요'는 규정 판정 딱지([확인 필요])에만 쓴다. 그 밖의 자리에는 쓰지 않는다(2026-12-18 밤 14차).
    for x in sents(s):
        xq = re.sub(r'\[(?:이상 없음|확인 필요|기한 초과 의심)\]', '', x)
        if re.search(r'확인\s*필요', xq):
            out.append(f'{where}: 규정 판정 딱지([확인 필요]) 밖의 "확인 필요" — 내용이 다르면 "내용 불일치:", 그 밖에는 "추가 확인"·"대조 필요" 등으로 쓸 것')

def private(where, s):
    x = re.sub(r'https?://\S+', '', str(s or ''))
    if re.search(r'01\d[- ]?\d{3,4}[- ]?\d{4}', x) or re.search(r'\b0\d{1,2}-\d{3,4}-\d{4}\b', x):
        out.append(f'{where}: 전화번호로 보이는 숫자')
    if re.search(r'\b\d{10,16}\b', x) or re.search(r'\b\d{3,6}-\d{2,6}-\d{4,8}\b', x):
        out.append(f'{where}: 계좌번호로 보이는 숫자')
    if re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', x):
        out.append(f'{where}: 이메일 주소')

# 공개 특별보고의 개인 직책·실명
# 2026-12-18 지시: 언론 보도로 확인된 직위는 실명 없이 적을 수 있다(단국대학교 사회과학대학 학생회장(○○ 보도)).
# 직위만 있고 확인 출처(보도·신문·게시물 등)가 없거나, 이름으로 보이는 표기가 붙으면 실패로 처리한다.
PTITLE = re.compile(r'학생회장|부회장|위원장|부위원장|단장|국장|팀장')
CITE = ('보도', '신문', '기사', '게시물', '공문', '자료', '발표문', '회의록')
NAME_ORG = re.compile(r'(?:^|[\s,·(])([가-힣]{2,4})\s+(?:단국대학교|단국대)\s*[가-힣\s]{0,12}?(?:학생회장|부회장|위원장)')
NAME_STOP = ('된', '한', '는', '인', '들', '교', '부', '의', '에', '로', '서', '와', '과', '도', '만', '및', '보도', '기사', '자료')
def person(where, s):
    t = unq(s)
    for m in PTITLE.finditer(t):
        ctx = t[max(0, m.start() - 45):m.end() + 25]
        if any(k in ctx for k in CITE):
            continue
        out.append(f'{where}: 직위 표기에 확인 출처 없음("{m.group(0)}") — "○○대학 학생회장(○○ 보도)" 형식으로')
    for m in NAME_ORG.finditer(t):
        nm = m.group(1)
        if nm.endswith(NAME_STOP) or nm in ('단국대', '단국대학교', '본교', '소속', '학생', '참석', '발언', '해당'):
            continue
        out.append(f'{where}: 개인 실명으로 보이는 표기("{nm}") — 이름은 싣지 않는다')

def weekday_check(where, s):
    for m in re.finditer(r'(\d{1,2})\.\s*(\d{1,2})\.\s*\(([월화수목금토])\)', str(s or '')):
        mo, da, w = int(m.group(1)), int(m.group(2)), m.group(3)
        try:
            d = datetime.date(md_year(mo, da), mo, da)
        except ValueError:
            out.append(f'{where}: 없는 날짜 {m.group(0)}')
            continue
        if WD[d.weekday()] != w:
            out.append(f'{where}: 요일 불일치 {m.group(0)} — 실제 {WD[d.weekday()]}요일')
    for m in re.finditer(r'(\d{1,2})월\s*(\d{1,2})일\s*\(([월화수목금토])\)', str(s or '')):
        mo, da, w = int(m.group(1)), int(m.group(2)), m.group(3)
        try:
            d = datetime.date(md_year(mo, da), mo, da)
        except ValueError:
            out.append(f'{where}: 없는 날짜 {m.group(0)}')
            continue
        if WD[d.weekday()] != w:
            out.append(f'{where}: 요일 불일치 {m.group(0)} — 실제 {WD[d.weekday()]}요일')

def text_dates(s):
    """글 속 날짜(12.18. / 2026.12.18.)를 기준일과 같은 해로 맞춰 뽑는다."""
    ds = set()
    for m in re.finditer(r'(?:20(\d{2})[.\s]*)?(\d{1,2})\.\s*(\d{1,2})\.', str(s or '')):
        mm, dd = int(m.group(2)), int(m.group(3))
        if not (1 <= mm <= 12 and 1 <= dd <= 31):
            continue
        yy = 2000 + int(m.group(1)) if m.group(1) else md_year(mm, dd)
        ds.add(f'{yy}-{mm:02d}-{dd:02d}')
    return ds

def all_dates(s):
    """'12.18.'과 '12월 18일' 두 표기를 모두 날짜로 뽑는다(사실표 대조용)."""
    ds = set(text_dates(s))
    for m in re.finditer(r'(\d{1,2})\s*월\s*(\d{1,2})\s*일', str(s or '')):
        mm, dd = int(m.group(1)), int(m.group(2))
        if not (1 <= mm <= 12 and 1 <= dd <= 31):
            continue
        ds.add(f'{md_year(mm, dd)}-{mm:02d}-{dd:02d}')
    return ds

# ── 일반 소식(posts) ─────────────────────────────────────
NAMES = {a['h']: a['n'] for a in o.get('meta', {}).get('accounts', []) if a.get('h') and a.get('n')}
ids = {p['id'] for p in o['posts']}

def sched_dates(p):
    ds = set()
    for e in p.get('ev', []):
        for k in ('s', 'e'):
            v = str(e.get(k) or '')[:10]
            if re.match(r'^\d{4}-\d{2}-\d{2}$', v):
                ds.add(v)
    for pair in p.get('facts', []):
        v = str(pair[1]) if isinstance(pair, (list, tuple)) and len(pair) > 1 else ''
        for m in re.finditer(r'(?:(\d{4})[.\s]*)?(\d{1,2})\s*[월.]\s*(\d{1,2})\s*일?[.]?\s*(?=[\s(~,·]|$)', v):
            mm, dd = int(m.group(2)), int(m.group(3))
            if not (1 <= mm <= 12 and 1 <= dd <= 31):
                continue
            yy = int(m.group(1)) if m.group(1) else md_year(mm, dd)
            ds.add(f'{yy}-{mm:02d}-{dd:02d}')
    return ds



# ── 장별 실행·출력 (2026-12-25 4차 최적화) ────────────────────────────────────
import ast as _ast
from pathlib import Path as _Path

CH_DIR = os.path.dirname(os.path.abspath(__file__))
FULL_ONLY_CHAPTERS = ['ch_code', 'ch25']
# 장 파일 안 구획(# @@SEG)을 원래 순서대로 실행하기 위한 목록 — (장 파일, 구획 번호)
SEGMENT_ORDER = [('ch11', 1), ('ch28', 1), ('ch30', 1), ('ch28', 2), ('ch30', 2), ('ch28', 3), ('ch15', 1), ('ch28', 4), ('ch17', 1), ('ch22', 1), ('ch19', 1), ('ch03', 1), ('ch31', 1), ('ch28', 5), ('ch17', 2), ('ch19', 2), ('ch14', 1), ('ch31', 2), ('ch14', 2), ('ch28', 6), ('ch19', 3), ('ch22', 2), ('ch20', 1), ('ch19', 4), ('ch22', 3), ('ch19', 5), ('ch03', 2), ('ch07', 1), ('ch24', 1), ('ch30', 3), ('ch_code', 1), ('ch27', 1), ('ch_code', 2), ('ch31', 3), ('ch_code', 3), ('ch29', 1), ('ch28', 7), ('ch_code', 4), ('ch25', 1), ('ch32', 1), ('ch_code', 5), ('ch33', 1), ('ch_code', 6), ('ch14', 3)]

# 함수 이름 → 장 파일(함수가 돌려준 실패·경고에 `해당 파일`을 붙이는 데 씁니다)
_FUNC_FILE = {
    '_campus_switch_scenarios': 'ch33.py',
    '_cheonan_navy_bg_check': 'ch33.py',
    '_csw_toggle_check': 'ch33.py',
    '_detail_dup_check': 'ch28.py',
    '_detail_rule_refs': 'ch28.py',
    '_enr_active': 'ch32.py',
    '_enr_basis_of': 'ch32.py',
    '_enr_label': 'ch32.py',
    '_enr_meta': 'ch32.py',
    '_enr_pct': 'ch32.py',
    '_enr_quorum_expected': 'ch32.py',
    '_enr_scan_text': 'ch32.py',
    '_enr_stamp': 'ch32.py',
    '_enr_topic_fields': 'ch32.py',
    '_et_chart_check': 'ch33.py',
    '_et_num_stage': 'ch31.py',
    '_first_md': 'ch03.py',
    '_font_is_text': 'ch_code.py',
    '_font_screen_text': 'ch_code.py',
    '_igq_harness': 'ch_code.py',
    '_joint_ratio_scan': 'ch32.py',
    '_ov_anchor_times': 'ch30.py',
    '_ov_attendance_nums': 'ch30.py',
    '_ov_official_hint': 'ch30.py',
    '_post_dates': 'ch03.py',
    '_ref_dup_check': 'ch28.py',
    '_rep_num_tokens': 'ch28.py',
    '_report_above_fields': 'ch28.py',
    '_report_prose_fields': 'ch28.py',
    '_rule_facts_mini': 'ch28.py',
    '_share_link_check': 'ch33.py',
    '_story_dom_check': 'ch29.py',
    '_story_dom_enc': 'ch29.py',
    '_story_refs_check': 'ch29.py',
    '_story_walk': 'ch29.py',
    '_strings_of': 'ch03.py',
    '_walk_keys': 'ch27.py',
    '_walk_vals': 'ch14.py',
    'active_topics': 'ch22.py',
    'check_about_split': 'ch_code.py',
    'check_badge_redesign': 'ch_code.py',
    'check_campus': 'ch33.py',
    'check_enrollment_ratio': 'ch32.py',
    'check_everytime': 'ch24.py',
    'check_font_fixed': 'ch_code.py',
    'check_ig_quick_schedule': 'ch_code.py',
    'check_joint_ratio': 'ch32.py',
    'check_pc3_layout': 'ch25.py',
    'check_pc_align': 'ch25.py',
    'check_report_detail': 'ch28.py',
    'check_rule_refs': 'ch20.py',
    'check_site_name': 'ch_code.py',
    'check_special_section_ui': 'ch_code.py',
    'check_special_source_labels': 'ch28.py',
    'check_staff_lock_plaintext': 'ch27.py',
    'check_staff_lock_ui': 'ch_code.py',
    'check_staff_size': 'ch14.py',
    'check_staff_theme': 'ch_code.py',
    'check_stage_rules': 'ch31.py',
    'check_status_file': 'ch14.py',
    'check_story_trial': 'ch29.py',
    'check_webauthn_prf': 'ch_code.py',
    'cn_strip': 'ch07.py',
    'date_fact_check': 'ch03.py',
    'date_spans': 'ch03.py',
    'deadline_check': 'ch20.py',
    'deep_check': 'ch28.py',
    'deep_texts': 'ch28.py',
    'detail_urls': 'ch19.py',
    'dup_clauses': 'ch28.py',
    'dup_links': 'ch19.py',
    'dup_sentences': 'ch28.py',
    'elapsed_check': 'ch03.py',
    'et_expected_direction': 'ch24.py',
    'et_likes_growth': 'ch24.py',
    'et_load': 'ch24.py',
    'et_md_dt': 'ch24.py',
    'et_norm': 'ch24.py',
    'et_official_sync_check': 'ch24.py',
    'et_post_date': 'ch24.py',
    'et_topic_center_warnings': 'ch24.py',
    'et_walk': 'ch24.py',
    'et_when': 'ch24.py',
    'expand_dates': 'ch03.py',
    'fk_check': 'ch03.py',
    'iter_data_strings': 'ch20.py',
    'jsents': 'ch22.py',
    'judge_check': 'ch22.py',
    'kakao': 'ch17.py',
    'kakao_body_lines': 'ch17.py',
    'kakao_report': 'ch17.py',
    'label_dates': 'ch03.py',
    'loc_groups': 'ch19.py',
    'md_dates': 'ch20.py',
    'metric_check': 'ch03.py',
    'norm_num': 'ch20.py',
    'post_date_ctx': 'ch03.py',
    'post_rule_need': 'ch22.py',
    'pr_hit': 'ch28.py',
    'raw_urls': 'ch19.py',
    'rd_check': 'ch22.py',
    'rd_table_check': 'ch22.py',
    'report_strings': 'ch28.py',
    'rule_clamp': 'ch22.py',
    'rule_footer': 'ch22.py',
    'rule_issues': 'ch22.py',
    'rule_point': 'ch22.py',
    'rule_row': 'ch19.py',
    'rule_sent_spans': 'ch20.py',
    'rule_source_counts': 'ch22.py',
    'rule_where': 'ch22.py',
    'sp_conclusion': 'ch28.py',
    'sp_deadline_txt': 'ch28.py',
    'sp_deadlines': 'ch28.py',
    'sp_judge_label': 'ch28.py',
    'sp_new': 'ch15.py',
    'sp_overview_check': 'ch30.py',
    'sp_overview_parts': 'ch30.py',
    'sp_overview_sents': 'ch30.py',
    'sp_overview_text': 'ch30.py',
    'sp_overview_warnings': 'ch30.py',
    'sp_rule_items': 'ch22.py',
    'sp_rule_texts': 'ch22.py',
    'sp_sent_split': 'ch30.py',
    'sp_src_txt': 'ch28.py',
    'sp_status_label': 'ch15.py',
    'sp_trend_label': 'ch28.py',
    'topic_like_check': 'ch03.py',
    'topic_strings': 'ch03.py',
    'yt_links': 'ch19.py',
}


def chapter_names(mode):
    """모드별로 불러올 장 파일 — data 모드는 자료 검사 장만, full 은 화면·코드 장(ch_code·ch25)까지."""
    names = []
    for ch, _k in SEGMENT_ORDER:
        if mode == 'data' and ch in FULL_ONLY_CHAPTERS:
            continue
        if ch not in names:
            names.append(ch)
    return names


_SEG_CACHE = {}


def _segments_of(name):
    """장 파일을 구획(# @@SEG n)으로 나눠 {n: 코드문자열} 로 돌려준다."""
    if name in _SEG_CACHE:
        return _SEG_CACHE[name]
    path = os.path.join(CH_DIR, name + '.py')
    text = open(path, encoding='utf-8').read()
    segs = {}
    cur = None
    buf = []
    for ln in text.splitlines(keepends=True):
        if ln.startswith('# @@SEG '):
            if cur is not None:
                segs[cur] = ''.join(buf)
            cur = int(ln.split()[2])
            buf = []
        elif cur is not None:
            buf.append(ln)
    if cur is not None:
        segs[cur] = ''.join(buf)
    _SEG_CACHE[name] = (path, segs)
    return _SEG_CACHE[name]


def _load_chapters(mode):
    """장 파일 구획을 원래 engine.py 순서(SEGMENT_ORDER)대로 공유 이름 공간에서 실행한다."""
    for ch, k in SEGMENT_ORDER:
        if mode == 'data' and ch in FULL_ONLY_CHAPTERS:
            continue
        path, segs = _segments_of(ch)
        code_src = segs.get(k)
        if code_src is None:
            raise RuntimeError(f'checks/{ch}.py: 구획 {k} 없음')
        exec(compile(code_src, path, 'exec'), globals())   # noqa: S102


def _run_checks():
    """검사 실행 — 원래 engine.py 맨 아래 '검사 실행'과 같은 순서."""
    _push_from(check_staff_size(), 'check_staff_size')
    _push_from(check_status_file(), 'check_status_file')
    _sr_e, _sr_w = check_stage_rules()
    _push_from(_sr_e, 'check_stage_rules')
    _push_from(_sr_w, 'check_stage_rules', _WARNS)
    _enr_e, _enr_w = check_enrollment_ratio()
    _push_from(_enr_e, 'check_enrollment_ratio')
    _push_from(_enr_w, 'check_enrollment_ratio', _WARNS)
    _push_from(check_joint_ratio(), 'check_joint_ratio')
    _push_from(check_staff_lock_plaintext(), 'check_staff_lock_plaintext')
    _csl_e, _csl_w = check_special_source_labels()
    _push_from(_csl_e, 'check_special_source_labels')
    _push_from(_csl_w, 'check_special_source_labels', _WARNS)
    _push_from(check_campus(), 'check_campus')
    _push_from(check_story_trial(), 'check_story_trial')
    if not _DATA_ONLY:
        _push_from(check_ig_quick_schedule(), 'check_ig_quick_schedule')
        _push_from(check_staff_lock_ui(), 'check_staff_lock_ui')
        _push_from(check_about_split(), 'check_about_split')
        _push_from(check_staff_theme(), 'check_staff_theme')
        _push_from(check_site_name(), 'check_site_name')
        _push_from(check_font_fixed(), 'check_font_fixed')
        _push_from(check_webauthn_prf(), 'check_webauthn_prf')
        _push_from(check_pc3_layout(), 'check_pc3_layout')
        _push_from(check_pc_align(), 'check_pc_align')
        _push_from(check_special_section_ui(), 'check_special_section_ui')
        _push_from(check_badge_redesign(), 'check_badge_redesign')


# 장별 '고치는 법' 한 줄(2026-12-25 2차 최적화 — 실패·경고 한 줄마다 [장 번호]와 고치는 법을 붙임)


# 장별 '고치는 법' 한 줄(2026-12-25 2차 최적화 — 실패·경고 한 줄마다 [장 번호]와 고치는 법을 붙임)
_CHAP_RULES = [
    (r'(\d{1,2})장', 'num'),
    (r'PC 3단|PC 정렬|3단 시작|카드 제목 시작|--pc-gap|--card-pad|--card-radius|--card-line|--label-size|pc-mlabel|공통값 변수', 25),
    (r'스토리|story_refs|stories|원문 만료|하이라이트', 29),
    (r'enrollment|재학생|enrRef|ab-enr|_enr|비율', 32),
    (r'개요|overview', 30),
    (r'stage_reason|단계|level|LV\b|SPLV|ETLV|SEVC|평시|주의|긴급|관심', 31),
    (r'카카오톡|kakao|공유 문구|복사', 17),
    (r'everytime|업무 참고|et_|et-|etDrawGraph|etGraph|etSpark|etMini|spark7|cum\b|reaction|direction|확산', 24),
    (r'규정 확인|4건항목|시급도|소관|rule_point|rule_short|rule_detail|rule_facts|rule_sum|판정|회칙 준수|규정 쟁점|규정 상세|검토 의견', 22),
    (r'조문표|rule_facts\.json|조문', 20),
    (r'특별보고|특별 보고|special|spDetail|spRule|spov|sp3|spc4|spr|spx|report\.|3줄 결론|verdict|deep\.|심층|next_check', 28),
    (r'잠금|암호|staff_enc|staff\.enc|ENC|lock|etOpen|webauthn|지문|비밀번호|about|이용 안내|ab-', 27),
    (r'타이포|--fs-|font-size|font-family|7단계', 25),
    (r'GoatCounter|goatcounter|방문 통계|gcEvent|GC_|skipgc', 7),
    (r'문체|금지 표현|줄임말|은어', 9),
    (r'전화번호|계좌번호|이메일|실명|비속어|익명|개인정보', 4),
    (r'시제|게시 기간|만료|경과일|지난 일정|예정·진행', 6),
    (r'분량|자 이내|자 초과|상한|글자 수', 5),
    (r'source_status|collected_at|last_check|updated_et|updated_press|updated_special|collection_status|report_date|기준 시각|기준시각|\.tref|refLab|status\.json|data_v', 14),
    (r'변동|전일|신규|추가 동향|status_change', 15),
    (r'용어', 16),
    (r'링크|url|URL|http', 19),
    (r'사실표|facts|likes|좋아요|댓글|조회수|찬성률|합계|불일치|수치', 3),
    (r'알림', 8),
    (r'WRITING-GUIDE|guide', 7),
    (r'data\.js|index\.html|app\.js|styles\.css|check_writing|check_data|check_full|RUNBOOK|CHANGELOG|manifest|robots\.txt', 7),
    (r'게시물|일정|언론 보도|카테고리', 11),
]

_CHAP_FIX = {
    0: '공통 마무리 절차 ①검사 통과 ②배포 확인 ③GoatCounter 2줄 ④사용 링크를 순서대로 지킨다',
    1: '새 사실·수치·요구·학교 영향 가운데 하나가 드러나게 다시 쓴다',
    2: '무슨 일·언제·누구·어디·요구·영향을 빠짐없이 채운다',
    3: '사실표·원문·날짜와 대조해 수치와 날짜를 맞춘다',
    4: '학생 표기·공개 범위 규칙대로(실명·연락처·비공개 정보 금지) 고친다',
    5: '분량 상한 안으로 줄인다(요약·보고 문장 길이)',
    6: '게시 기간과 시제를 날짜·기준일에 맞게 고친다',
    7: '메시지대로 data·문구를 고친 뒤 check_data.py(자료)·check_full.py(코드)를 다시 실행한다(최대 3회, 그래도 걸리면 그 글만 이전 내용 유지)',
    8: '알림 규칙(긴급·갱신 실패·이틀 연속 검사 실패만 3줄 이내)을 맞춘다',
    9: '문체·표기 규칙(보고 문체 ~함·~임, 금지 표현·줄임말·비속어 금지)대로 고친다',
    10: 'meta.special.topics 표준 필드를 채운다',
    11: '자치 소식·일정·언론 보도 형식에 맞춘다',
    12: '예시 문안을 참고해 다시 쓴다',
    13: '올리기 전 확인 목록을 점검해 고친다',
    14: '자료 수집 상태·기준 시각(status.json·source_status·collection_status)을 기록한다',
    15: '전일 대비 변동 분류(신규·추가 동향·변동 없음)를 맞춘다',
    16: '대학 행정 용어 대장에 맞게 용어를 바꾼다',
    17: '보고 문장·공유 문구(카카오톡 보고) 형식을 맞춘다',
    18: '올리기 전 12개 점검을 통과시킨다',
    19: '조문 인용·원문 링크·회칙 준수 표시를 규정대로 고친다',
    20: 'rule_facts.json 조문표의 조문 번호·핵심 수치와 맞춘다',
    21: '확인 필요 재확인·기한 만료·3줄 결론·갱신 경고 규칙을 맞춘다',
    22: '규정 확인 4건항목(근거·소관·권장 대응·시급도)을 채운다',
    23: '업무 참고(everytime) 확산 현황 구조를 맞춘다',
    24: '업무 참고(everytime) 9대 개편 구조(제목·핵심 요약·사안 카드·그래프·지표)를 맞춘다',
    25: '5개 탭 공통 7단계 타이포그래피(--fs-*)와 PC 3단 공통값(--pc-gap·--card-pad·--card-radius·--card-line·--label-size)만 쓴다',
    26: '업무 참고와 공개 탭 대조·동기화 규칙을 맞춘다',
    27: '업무용 잠금·암호화 경계(staff.enc.json·공개 평문 누출 금지)를 지킨다',
    28: '특별 보고 표준 양식(1단계 보고자료·2단계 4개 펼침)에 맞춘다',
    29: '인스타그램 스토리·하이라이트 시험 규칙(1~15번)에 맞춘다',
    30: '특별 보고 개요를 신문 기사형으로 다시 쓴다(제목 30자 이내·첫 문장 90자 안팎·본문 2문장 이내, 바꾸면 prev_overview 보관)',
    31: '단계(평시·관심·주의·긴급)와 stage_reason을 기준에 맞춘다',
    32: '재학생 수 기준값(enrollment)과 재학생 대비 비율(%)을 함께 쓴다',
    33: '캠퍼스(죽전·천안) 분리·테마·전환 규칙을 맞춘다',
}



def _chap_of(_msg):
    _m = str(_msg or '')
    for _pat, _ch in _CHAP_RULES:
        _mm = re.search(_pat, _m)
        if _mm:
            if _ch == 'num':
                _n = int(_mm.group(1))
                return _n if _n in _CHAP_FIX else 7
            return _ch
    return 7



def tag_line(_cls, _msg):
    _ch = _chap_of(_msg)
    return f'{_cls} [{_ch}장] {_msg} → 고치는 법: {_CHAP_FIX.get(_ch, _CHAP_FIX[7])}'


# ── 검사 항목 수·결과 출력 (2026-12-25 3차 최적화 → 4차 최적화: 장 파일 합산) ──────
# data 모드에서 건너뛰는(화면·코드 전용) 검사 함수 — 통과 건수 계산에서 빼는 데 씁니다.
FULL_ONLY_FUNCS = {
    'check_ig_quick_schedule', '_igq_harness', 'check_badge_redesign', 'check_staff_lock_ui',
    'check_about_split', 'check_staff_theme', 'check_site_name', 'check_font_fixed',
    'check_webauthn_prf', 'check_pc3_layout', 'check_pc_align', 'check_special_section_ui',
    '_story_dom_check', '_cheonan_navy_bg_check', '_campus_switch_scenarios',
    '_csw_toggle_check', '_share_link_check', '_et_chart_check',
}
_APPEND_NAMES = ('out', 'errs', 'warns')


def _count_sites(src, exclude):
    """검사 항목 수 = 실패·경고를 기록하는 append 자리(검사 규칙) 수에서 제외 함수 안의 것을 뺀 값."""
    tree = _ast.parse(src)
    lines = src.splitlines(keepends=True)
    offs = [0]
    for ln in lines:
        offs.append(offs[-1] + len(ln))

    def pos(lineno, col):
        return offs[lineno - 1] + col

    spans = []
    for n in tree.body:
        if isinstance(n, _ast.FunctionDef) and n.name in exclude:
            spans.append((pos(n.lineno, n.col_offset), pos(n.end_lineno, n.end_col_offset)))

    def inside(lineno, col):
        p = pos(lineno, col)
        return any(a <= p < b for a, b in spans)

    total = 0
    for n in _ast.walk(tree):
        if (isinstance(n, _ast.Call) and isinstance(n.func, _ast.Attribute) and n.func.attr == 'append'
                and isinstance(n.func.value, _ast.Name) and n.func.value.id in _APPEND_NAMES):
            if not inside(n.lineno, n.col_offset):
                total += 1
    return total


def _site_sources(mode):
    """모드별 검사 항목을 세는 파일들 — common(공통) + 그 모드에서 불러오는 장 파일."""
    out_src = [(str(_Path(CH_DIR, 'common.py')), _Path(CH_DIR, 'common.py').read_text(encoding='utf-8'))]
    for name in chapter_names(mode):
        p = _Path(CH_DIR, name + '.py')
        out_src.append((str(p), p.read_text(encoding='utf-8')))
    return out_src


def sites_for_mode(mode):
    exclude = FULL_ONLY_FUNCS if mode == 'data' else set()
    return sum(_count_sites(src, exclude) for _p, src in _site_sources(mode))


def print_result(fail_lines, warn_lines, total_sites, mode, verbose=False, font_report='', extra=''):
    """실패 한 줄씩 + `통과 ○건` 한 줄. exit code = 실패 있으면 1, 없으면 0."""
    label = 'check_data' if mode == 'data' else 'check_full'
    passed = max(0, total_sites - len(fail_lines))
    for wl in warn_lines:
        print(wl)
    if fail_lines:
        print('\n'.join(fail_lines))
    if verbose:
        if font_report:
            print(font_report)
        print(f'[{label}] 검사 항목 {total_sites}건 · 실패 {len(fail_lines)}건 · 경고 {len(warn_lines)}건' + (f' · {extra}' if extra else ''))
    print(f'통과 {passed}건')
    sys.stdout.flush()
    return 1 if fail_lines else 0


def _file_hint(fn, msg):
    """실패·경고를 낸 코드가 들어 있는 검사 파일 경로."""
    if fn and fn.startswith('ch') and fn.endswith('.py'):
        return f'checks/{fn}'
    if fn == 'common.py':
        return 'checks/common.py'
    ch = _chap_of(msg)
    for name in (f'ch{ch:02d}', 'ch07'):
        if os.path.exists(os.path.join(CH_DIR, name + '.py')):
            return f'checks/{name}.py'
    return 'checks/common.py'


def _tag_lines(cls, msgs):
    res = []
    orig = getattr(msgs, 'orig', [])
    for i, m in enumerate(msgs):
        fn = orig[i] if i < len(orig) else ''
        res.append(tag_line(cls, m) + f' · 해당 파일: {_file_hint(fn, m)}')
    return res


FAIL_LINES = []
WARN_LINES = []
_STARTED = None


def start(mode=None):
    """장 파일을 불러와 검사를 실행하고 FAIL_LINES·WARN_LINES 를 채운다(한 프로세스에 한 번)."""
    global _STARTED, _CHECK_MODE, _DATA_ONLY, FAIL_LINES, WARN_LINES
    if _STARTED is not None:
        return
    _CHECK_MODE = mode or _CHECK_MODE
    _DATA_ONLY = (_CHECK_MODE == 'data')
    _load_chapters(_CHECK_MODE)
    _run_checks()
    FAIL_LINES = _tag_lines('FAIL', out)
    WARN_LINES = _tag_lines('WARN', _WARNS)
    _STARTED = _CHECK_MODE
