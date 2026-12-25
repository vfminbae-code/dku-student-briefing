"""문장 작성 기준 점검: python3 check_writing.py
기준: WRITING-GUIDE.md (2026-12-18 완전 자동 운영 기준)
- 최소 항목 수·최소 글자 수 검사는 없다(2026-12-18 폐지).
- 금지 표현, 요약·심층 반복, 줄임말(정식 명칭 있음), 개인정보, 수치·날짜 불일치,
  지난 행사 시제, 복사문 중복 링크, 분량 상한을 검사한다.
- 보고 문안(카카오톡·상세 보고) 끝에 붙는 '규정 확인 필요 ○건' 블록을 data.js 판정 라벨에서
  재현해 건별 한 줄(`- [판정] 사안명: 문제 요지 → 확인할 곳`, 100자 이내), 정렬([기한 초과 의심] 먼저),
  사안 중복 합산을 점검한다(2026-12-18). 화면의 자치 소식 필터 버튼 숫자와 첫 화면 바로가기
  `규정 확인 필요 ○건`(휴대폰도 같은 문구)은 자치 소식 게시물 판정(`postRuleLabel`)만 세고 필터 연동·전체 펼침을 따르는지
  index.html에서 확인한다(2026-12-18 밤 9차: 버튼을 기구·기간 옆으로 옮기고 ✓·✕·부드러운 이동·목록 강조, 첫 화면 바로가기 휴대폰 한 줄 배치).
- 2026-12-19 15:2x(규정 확인 필요 통일·첫 화면 시각 중복 제거·단계 말풍선): '규정 확인' 집계 문구를 모두
  `규정 확인 필요 ○건`으로 통일하고(첫 화면 바로가기 `규정 확인 필요 4건 ›`·`12.20.(일) 일정 1건 ›`, 자치 소식 필터 버튼,
  특별 보고 머리, 카카오톡 보고 문구), 첫 화면 남색 상자 `.tref`는 기준 시각·다음 시각 없이 단계 딱지만 둔다.
  단계 딱지(평시·관심·주의·긴급)와 상태 딱지(추가 동향·변동 없음·종결·신규)는 `<button type="button">` +
  `aria-expanded` + `aria-controls="lv-tip"`로 누르면 한 줄 설명 말풍선(`#lv-tip`)이 뜨고, 바깥 클릭·재클릭·Escape로
  닫히며 360px에서도 잘리지 않게 위치를 자동 보정한다. 업무 참고 단계 설명은 잠금을 푼 화면에서만 보인다
  (잠긴 업무 참고 `.tref` 단계 딱지는 평범한 span).
- 사안마다 data.js에 저장한 사실표(facts_key)와 요약·심층 분석·meta.press·카카오톡 문구를
  교차 검증한다: 기준일, 건수, 채널 수(「이상」 포함), 요구 대상, 발언자별 발언, 한 번만 쓸 문구.
- 좋아요 수·댓글 수·조회수·찬성률·날짜를 사실표(likes/comments/facts/ev/at, facts_key.views·rates)와
  대조해 다르면 실패한다(2026-12-18 추가).
- 화면·스타일·스크립트는 index.html·styles.css·app.js로 분리되어 있고 세 파일을 합쳐 검사한다(2026-12-18 밤 10차).
- 조문표(rule_facts.json)와 대조한다(2026-12-18 저녁 추가): data.js가 인용한 조문 번호가 조문표에
  등록된 조문인지(제N조·항·호), 같은 문장의 핵심 수치(분수·일수·개월·월·퍼센트·인명)가 조문표와
  같은지, 기한 판정([기한 초과 의심] 등)이 회의일·게시일·투표일 자동 계산과 맞는지.
- 경과일 표현("N일 뒤/후/만에")을 사실표 기준일·게시일로 자동 계산해 다르면 실패한다(2026-12-18 저녁 추가).
- 좋아요 수(게시물·특별보고의 합계·기구별·단독 문구)는 연결 게시물 likes와, 회의·행사 날짜(총회일·
  개최일·투표일 등)와 게시일은 사실표(facts)·일정(ev)·게시 시각(at)과 대조한다(2026-12-18 저녁 추가).
- 업무 참고(everytime) 평문·et_enc를 검사한다(2026-12-19 9대 개편): 기간별 핵심 요약(summary_by_period: all·today·week)은 각 최대 3줄·170자 이내·숫자 금지·굵은 글씨(<strong>·<b>) 금지·게시글 제목 금지, 보고 문체(~함·~임·~됨, ~다. 종결 금지), 사안마다 핵심 제목(title)·현재 상황(situation: 확인된 사실·미확인 사항·커뮤니티 주장 항목 목록, 각 2줄 이내)·priority·from/to 필수, 주요 게시글(picks) 3개 초과 시 실패, 공감·댓글 0인 글 목록 제외, 업무상 확인사항(confirm) 최대 2개, 최근 7일 미니 꺾은선(spark7: 7일 합계 = 최근 7일 관련 글 수)·방향(direction: 확산·재점화·유지·진정 4기준 재계산 일치)·계단형 누적 꺾은선(cum: 끝 값 = 관련 글 수, 계기 시각 ≤ 첫 글 시각, 계기 시각 ≤ 종료일)·지표 줄 반응 변화(reaction)·옛 막대(bars) 금지 규칙, 최상위 spread 금지·사안 카드 topic.spread로 통합, 실명·비속어 제목 금지, 시각 뒤 마침표·축약 표기 금지, 옛 명칭(학내 여론 및 주요 이슈·주요 동향 요약·교내 커뮤니티 주요 동향·커뮤니티 동향·교내 커뮤니티·확인할 것·대표 글·기타 여론) 금지, 탭 제목 "에브리타임 동향"·제목 아래 설명 문구(p.et-sub)·하단 유의사항(p.et-caution, --fs-meta·var(--mute)·1.55)·자료 출처(ET_SRC)와 업데이트 시점 분리 확인. --et <파일>로 검사 대상을 지정할 수 있다.
- 2026-12-19 17개 항목 점검: et_enc는 Argon2id(64MiB·3회·병렬1·salt16B, kdf:"argon2id")만 허용하고, 공개 파일·data.js et_enc 바깥 영역에 업무 참고 사안 이름이 새면 실패한다. 특별 보고 until은 last+단계별 기간(긴급30·주요14·참고10일)과 같아야 하며, 기간이 지난 게시물 요약에 현재형(접수 중·배부 중·모집 중 등)이 남아도 실패한다.
- 2026-12-20 #11641 4단계 규칙 통일: 단계를 평시·관심·주의·긴급 4단계로만 쓴다(긴급·주요·참고 등급과 경계는 폐지). 단계 자리(meta.source_status · 특별 보고 topic.level · everytime topic.level·mode · app.js LV·SPLV·ETLV·SEVC·TIP_STAGE)에 주요·참고·경계가 있으면 exit 1. 출처·사안마다 stage_reason을 기록한다. 경고: ① 긴급인데 실제 행동·사고 사실이 자료에 없음 ② 커뮤니티 숫자만으로 두 단계 이상 올림 ③ 72시간 새 동향 없는데 평시가 아님(예정 날짜 남은 경우 제외).
- 2026-12-20 특별 보고 1단계 '보고자료' 형식(C-4 '판단 / 근거' 표, #11404): 표시 사안마다 report{background, trend, trend_subject?, change, conclusion{next, school}, situation·opinion·rule, deadlines, todos}를 검사한다(판단 next `<strong>`·앞으로+학교는 110자, 3줄 각 60자·출처 딱지, 날짜 딱지 1~3개·기준일 이후·'정기 갱신' 금지, 학교가 할 일 2~3개). 첫 화면 순서는 머리띠 → 딱지 줄(.sphd·.spchg) → 개요(.spov) → 개요 아래 옅은 점선 1px 하나(.spc4) → [판단] 앞으로·학교는 → 옅은 실선 1px + [근거] 상황·여론·규정 → 4개 독립 펼침(① 경과·② 규정·③ 경우별 대응·④ 참고 자료). 다섯 줄은 한 표(.sp3)로 묶어 이름 칸 48px·12.5px 굵게 #1d458f·칸 사이 10px에 맞추고, 옛 결론 문장(.spone)·다음 고비 상자(.spdue)·학교가 할 일 묶음(.sptodo)은 없앤다. 카카오톡 보고는 사안 머리 `[번호. 사안명] (추이 · 공식 변동)` 뒤 개요:·앞으로:(조건+날짜)·학교는:(요지+할 일 번호)·상황·여론(잠금 해제 시만)·규정 순으로 검사한다(본문 1,400자·한 줄 160자).
- '확인 필요'는 규정 판정 딱지([확인 필요])에만 쓴다(2026-12-18 밤 14차). data.js의 특별 보고 verdict.judgment·
  deep.sec 판정 라벨, 게시물 '회칙 준수' 사실표·요약 끝 한 줄의 맨 앞 판정 딱지 토큰 밖에 '확인 필요'가
  나오면 실패한다. 게시물 간·본문-이미지 내용 차이 메모에 '확인 필요:'가 쓰이면 실패하고 '내용 불일치:'를 쓰도록 안내한다.
- 2026-12-20 참고 자료(원문·출처) 정리(#10417): '원문·세부 자료'를 '참고 자료(원문·출처)'로 바꾸고, 위 칸(1단계·통합 경과·규정 쟁점 표·경우별 대응)과
  겹치는 옛 심층 절(발생 배경·보도 배경·주요 내용 및 쟁점 분석·학내 반응 및 확산 추이·확산 추이·대학 차원의 영향·대학 관련성·상황별 검토 및 대응사항 등)이
  다시 들어오면 exit 1. 참고 자료 산문이 위 칸 문장과 같아도 exit 1. 타 대학·전국 동향 3줄 이내, 기구별 선언 요지 4건(한 줄씩). 규정 판정 절은
  규정 상세(spRuleBoxes) 전용으로 참고 자료에는 그리지 않는다. spKakao는 T_와 잠금 해제 페이로드(STAFF.special.topics) 양쪽에서 report를 찾고
  비면 brief·gist로 채운다. 새로고침해도 같은 창(세션) 안에서는 sessionStorage(etSaved→etRestoreSession)로 잠금 해제 상태를 유지하고,
  '이 기기에서 기억하기'는 github.io에서만(ET_CAN_KEEP) etAuto로 유지한다.
- 2026-12-19 신규 배지 키 기준: 업무 참고 사안마다 고정 key(영문 소문자·숫자·하이픈 슬러그, 중복 금지)를 확인하고, 실제 app.js를 Playwright로 구동해 새 id·새 URL·새 key·새 관련 글·단계 상승 없이 ① 점검 시각만 변경 ② 조회수·숫자·문구(change_detail)만 변경 ③ 제목 표현만 수정 했을 때 신규 배지가 1건이라도 뜨면 exit 1로 실패한다(양성 대조: 새 게시물·새 일정·새 보도 URL·특별 보고 last/단계 상승·업무 참고 새 관련 글/단계 상승/새 key·일정 날짜 변경).
- 2026-12-19 GoatCounter 방문 통계 연동 검사: 외부 CDN(gc.zgo.at) 참조 금지와 count.js 직접 번들, 전송 주소 https://dku-briefing.goatcounter.com/count·no_onload:true·제목 'D:briefing' 고정, 환경 구분(웹 github.io=/web, 피클 미니앱 등 그 밖=/app) + 5개 탭 화이트리스트 경로, #nocount(localStorage.skipgc='t')·#count 해제·skipgc 차단, 이벤트 이름 4종(업무 참고 잠금 해제·카카오톡 보고 복사·링크 복사·이용 안내 열기)만 전송, 쿼리(q)·이전 주소(r) 삭제, 화면·이용 안내에 통계 관련 문구 금지 규칙이 지켜지는지 확인한다.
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
out = []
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
            d = datetime.date(RY + (1 if mo < RM - 6 else 0), mo, da)
        except ValueError:
            out.append(f'{where}: 없는 날짜 {m.group(0)}')
            continue
        if WD[d.weekday()] != w:
            out.append(f'{where}: 요일 불일치 {m.group(0)} — 실제 {WD[d.weekday()]}요일')
    for m in re.finditer(r'(\d{1,2})월\s*(\d{1,2})일\s*\(([월화수목금토])\)', str(s or '')):
        mo, da, w = int(m.group(1)), int(m.group(2)), m.group(3)
        try:
            d = datetime.date(RY, mo, da)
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
        yy = 2000 + int(m.group(1)) if m.group(1) else RY + (1 if mm < RM - 6 else 0)
        ds.add(f'{yy}-{mm:02d}-{dd:02d}')
    return ds

def all_dates(s):
    """'12.18.'과 '12월 18일' 두 표기를 모두 날짜로 뽑는다(사실표 대조용)."""
    ds = set(text_dates(s))
    for m in re.finditer(r'(\d{1,2})\s*월\s*(\d{1,2})\s*일', str(s or '')):
        mm, dd = int(m.group(1)), int(m.group(2))
        if not (1 <= mm <= 12 and 1 <= dd <= 31):
            continue
        ds.add(f'{RY + (1 if mm < RM - 6 else 0)}-{mm:02d}-{dd:02d}')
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
            yy = int(m.group(1)) if m.group(1) else RY + (1 if mm < RM - 6 else 0)
            ds.add(f'{yy}-{mm:02d}-{dd:02d}')
    return ds

for p in o['posts']:
    w = f"게시물 {p['id']} {p['title'][:20]}"
    look(w, p['sum'])
    private(w, json.dumps([p['title'], p['sum'], p['facts'], p['img']], ensure_ascii=False))
    ds = sched_dates(p) | text_dates(p['sum'])
    if ds and any(d > REF for d in ds) and PAST.search(p['sum']):
        out.append(f'{w}: 기준일({REF}) 뒤 일정인데 지난 일처럼 쓴 시제')
    if ds and all(d < REF for d in ds) and FUTW.search(p['sum']):
        out.append(f'{w}: 이미 지난 일정인데 "예정·진행 중" 시제')
    bases = set()
    for h in p['acc']:
        n = NAMES.get(h)
        if not n:
            continue
        bases.add(n)
        bases.add(n.split()[0])
    for b in bases:
        if p['sum'].startswith(b):
            out.append(f'{w}: 요약이 기구명 "{b}"으로 시작')
    for e in p.get('ev', []):
        if '확인 필요' in e['t']:
            out.append(f'{w}: 일정명에 작업 메모')
    weekday_check(w, p['sum'])
    # 좋아요·댓글·조회수·날짜를 구조화된 사실(likes/comments/facts/ev/at)과 대조한다(2026-12-18).
    blob = ' '.join([str(p.get('title') or ''), str(p.get('sum') or ''), str(p.get('img') or ''),
                     str(p.get('rule_point') or '')] +
                    [' '.join(str(x) for x in f) for f in (p.get('facts') or []) if isinstance(f, (list, tuple))] +
                    [str(e.get('t') or '') for e in (p.get('ev') or []) if isinstance(e, dict)])
    for m in re.finditer(r'좋아요\s*(?:약\s*)?(\d[\d,]*)\s*(?:건|개)', blob):
        n = int(m.group(1).replace(',', ''))
        if p.get('likes') is None:
            out.append(f'{w}: 글에 적은 좋아요 수("{m.group(0)}")의 기준값 likes 없음')
        elif n != p['likes']:
            out.append(f'{w}: 좋아요 수 "{m.group(0)}" — likes {p["likes"]}건과 불일치')
    for m in re.finditer(r'댓글\s*(\d[\d,]*)\s*건', blob):
        n = int(m.group(1).replace(',', ''))
        if n != int(p.get('comments') or 0):
            out.append(f'{w}: 댓글 수 "{m.group(0)}" — comments {int(p.get("comments") or 0)}건과 불일치')
    fv = [str(f[1]) for f in (p.get('facts') or [])
          if isinstance(f, (list, tuple)) and len(f) > 1 and '조회수' in str(f[0])]
    if fv:
        ref = {int(x.replace(',', '')) for x in re.findall(r'([\d,]+)\s*회', ' '.join(fv))}
        for m in re.finditer(r'조회수[^0-9]{0,6}([\d,]+)\s*회', str(p.get('sum') or '')):
            if ref and int(m.group(1).replace(',', '')) not in ref:
                out.append(f'{w}: 조회수 "{m.group(0)}" — 사실표 {"·".join(str(x) for x in sorted(ref))}회와 불일치')
    A = all_dates(p.get('sum'))
    B = sched_dates(p) | all_dates(' '.join(str(f[1]) for f in (p.get('facts') or [])
                                               if isinstance(f, (list, tuple)) and len(f) > 1))
    B.add(str(p.get('at') or '')[:10])
    B.discard('')
    extra = sorted(A - B)
    if extra:
        out.append(f'{w}: 요약의 날짜({", ".join(extra)})가 사실표 날짜({", ".join(sorted(B))})에 없음')
    # '게시' 사실에 적은 날짜는 게시 시각(at)과 같아야 한다(2026-12-18 추가).
    at_day = str(p.get('at') or '')[:10]
    if re.match(r'^\d{4}-\d{2}-\d{2}$', at_day):
        for f in (p.get('facts') or []):
            if not (isinstance(f, (list, tuple)) and len(f) > 1 and '게시' in str(f[0])):
                continue
            ds = all_dates(str(f[1]))
            if ds and at_day not in ds:
                out.append(f'{w}: 게시 사실 날짜({", ".join(sorted(ds))})가 '
                           f'게시 시각({at_day})과 불일치 — "{str(f[1])[:40]}"')

# ── 특별보고 심층 분석 도구 ──────────────────────────────
SEC_OK = {'발생 배경', '주요 경과', '주요 내용 및 쟁점 분석', '주요 내용 및 쟁점',
          '학내 반응 및 확산 추이', '타 대학 및 대외 동향', '대학에 미치는 영향',
          '대학 차원의 영향', '향후 전개 가능성', '상황별 검토 및 대응사항',
          '향후 전망', '검토 및 대응사항', '관련 근거 및 자료 출처',
          '보도 배경', '주요 논조 및 사실관계', '확산 추이', '대학 관련성',
          '성립 요건', '참여율 및 확인 한계', '안건별 내용',
          '의결 결과 및 후속 계획', '향후 확인사항', '개요',
          '기구별 선언 요지', '타 대학·전국 동향', '발언 내용 및 영상 표기', '규정 판정', '근거·출처'}
# ── 2026-12-20참고 자료(원문·출처) 정리 검사(#10417) ──
# 참고 자료 칸에는 위 칸(한 줄 결론·핵심 3줄·통합 경과·규정 쟁점 표·경우별 대응)에 없는 정보만 넣는다.
# 아래 옛 심층 분석 절은 위 칸과 겹쳐 지운 이름이라 다시 들어오면 실패한다.
# '규정 판정' 절은 규정 상세(spRuleBoxes)가 읽는 판정 항목 전용이라 참고 자료에는 그리지 않는다(dpInnerRaw가 걸러 냄).
REF_BANNED_SECTIONS = {'발생 배경', '보도 배경', '주요 경과', '주요 내용 및 쟁점 분석', '주요 내용 및 쟁점',
                       '주요 논조 및 사실관계', '학내 반응 및 확산 추이', '확산 추이',
                       '대학에 미치는 영향', '대학 차원의 영향', '대학 관련성',
                       '상황별 검토 및 대응사항', '검토 및 대응사항'}
REF_BANNED_PHRASES = ('설문 결과를 투명하게 공개', '총의조사 게시물은')
REF_MAX_LINES = {'타 대학·전국 동향': 3}
REF_GUIDE_RULE = '참고 자료 칸에는 위 칸에 없는 정보만 넣는다.'
REF_UNIFY_RULE = '참고 자료(원문·출처) 소제목은 위 칸 소제목(.spv2-h)과 같이 번호 없이 고딕 14px 굵게·왼쪽 세로 막대로 쓰고, 본문은 15px·행간 1.55로 맞춘다.'
# ── 2026-12-25 신문 기사형 '개요'(제목·첫 문장·본문, #14857) ──
OVERVIEW_GUIDE_RULES = (
    '개요 쓰는 규칙',
    '신문 기사형',
    '`overview = { head, lead, body, updated_at }`',
    '공백 포함 30자 이내',
    '90자 안팎',
    '2문장 이내',
    '결과 먼저, 경과는 뒤에',
    '분 단위 시각·중간 집계 금지',
    'HH:MM 숫자명',
    '숫자·시각은 공식 게시물 우선',
    '다시 쓰기 규칙',
    '덧붙이지 말고 전체 다시 쓰기',
    '시각·조회수만 변경 시 수정 금지',
    'prev_overview',
    '이전 개요(갱신 시각)',
    '`개요: 제목 — 첫 문장`',
)
# ── 2026-12-20 사안 카드 '판단 / 근거' 표(C-4) 규칙(#11404) ──
C4_GUIDE_RULES = (
    "'판단 / 근거' 표(C-4)",
    'report.conclusion = {next, school}',
    '이름 칸 48px·12.5px·굵게·`#1d458f`·칸 사이 10px',
    '개요와 표 사이 옅은 점선 1px 하나만',
    '판단 묶음',
    '근거 묶음',
    '앞으로:',
    '학교는:',
    '.spdue',
    '.sptodo',
)
def sp_overview_parts(t):
    """사안 개요(overview) 신문 기사형(#14857): t.overview(또는 report.overview) → {head, lead, body, updated_at}.
    예전 문자열 overview는 body로 읽는다(호환). 없으면 None."""
    if not isinstance(t, dict):
        return None
    v = t.get('overview')
    if v is None and isinstance(t.get('report'), dict):
        v = t['report'].get('overview')
    if not v:
        return None
    if isinstance(v, str):
        b = v.strip()
        return {'head': '', 'lead': '', 'body': b, 'updated_at': ''} if b else None
    if not isinstance(v, dict):
        return None
    d = {k: str(v.get(k) or '').strip() for k in ('head', 'lead', 'body')}
    d['updated_at'] = str(v.get('updated_at') or v.get('at') or '').strip()
    return d if (d['head'] or d['lead'] or d['body']) else None

def sp_overview_text(t):
    """사안 개요(overview) 글 전체: 신문 기사형 {head, lead, body}는 셋을 공백으로 이어 붙이고, 옛 문자열·{text}도 읽는다."""
    if not isinstance(t, dict):
        return ''
    v = t.get('overview')
    if v is None and isinstance(t.get('report'), dict):
        v = t['report'].get('overview')
    if isinstance(v, dict):
        if any(k in v for k in ('head', 'lead', 'body')):
            return ' '.join(str(v.get(k) or '').strip() for k in ('head', 'lead', 'body') if str(v.get(k) or '').strip())
        v = v.get('text')
    return str(v or '').strip()

def sp_overview_sents(s):
    """개요 문장 나누기(문장 끝 마침표를 남김). 날짜(12.10.)는 문장 경계로 보지 않는다."""
    t = str(s or '').strip()
    if not t:
        return []
    out, st = [], 0
    for i, c in enumerate(t):
        pv = t[i - 1] if i > 0 else ''
        nx = t[i + 1] if i + 1 < len(t) else ''
        bd = (c == '.' and bool(re.search(r'[다음함임됨)\]]', pv))) or (c in '?!' and i > 0)
        if bd and (nx == '' or nx.isspace()):
            out.append(t[st:i + 1].strip())
            st = i + 1
    tail = t[st:].strip()
    if tail:
        out.append(tail)
    return [x for x in out if x]

OVERVIEW_HEAD_MAX = 30          # #14857 제목(head) 공백 포함 30자 이내
OVERVIEW_BODY_MAX_SENTS = 2     # 본문(body) 2문장 이내
OV_MID_AGG_RE = re.compile(r'\d{1,2}:\d{2}\s*(?:기준\s*)?(?:정족수\s*)?[\d,]+\s*명')   # 'HH:MM 숫자명' 중간 집계

def sp_sent_split(s):
    """날짜(12.10.)를 문장 경계로 보지 않는 문장 나누기 — gist·report의 '폐회.' 같은 명사 끝 문장도 끊는다."""
    t = str(s or '').strip()
    out, st = [], 0
    for m in re.finditer(r'[.!?](?=\s|$)', t):
        i = m.start()
        if t[i] == '.' and i > 0 and t[i - 1].isdigit():
            continue
        out.append(t[st:i + 1].strip())
        st = i + 1
    tail = t[st:].strip()
    if tail:
        out.append(tail)
    return [x for x in out if x]

def _ov_anchor_times(text, anchor):
    """같은 문장에서 anchor(폐회·개회)에 가장 가까운 HH:MM 시각(앞 우선, 없으면 뒤)."""
    res = set()
    for s in sp_sent_split(text):
        for m in re.finditer(anchor, s):
            before = list(re.finditer(r'(?<!\d)(\d{1,2}:\d{2})(?!\d)', s[:m.start()]))
            after = list(re.finditer(r'(?<!\d)(\d{1,2}:\d{2})(?!\d)', s[m.end():]))
            if before:
                res.add(before[-1].group(1))
            elif after:
                res.add(after[0].group(1))
    return res

def _ov_attendance_nums(text):
    """최종 인원으로 읽히는 'N명'(최종·입장·참석·결과보고 맥락) — 참석 희망·소집 기준·중간 집계는 뺀다."""
    res = set()
    x = str(text or '')
    for m in re.finditer(r'(\d[\d,]*)\s*명', x):
        b4 = x[max(0, m.start() - 14):m.start()]
        af = x[m.end():m.end() + 10]
        if not re.search(r'(최종|입장|참석|결과보고)', b4 + ' ' + af):
            continue
        if re.search(r'(참석\s*희망|소집\s*기준|수요조사|기준)\s*$', b4) or re.search(r'\d{1,2}:\d{2}\s*(?:기준\s*)?(?:정족수\s*)?$', b4):
            continue
        res.add(m.group(1).replace(',', ''))
    return res

def _ov_official_hint(t, kw):
    """불일치 안내용 공식 게시물 값 기준 — 사안에 연결된 자치 소식 게시물 가운데 kw가 제목·요약에 있는 것."""
    hits = []
    for pid in (t.get('posts') or []):
        p = posts_by_id.get(str(pid)) or {}
        tx = str(p.get('title') or '') + ' ' + str(p.get('sum') or '')
        if kw in tx:
            hits.append(f'{p.get("id")} 「{str(p.get("title") or "")[:56]}」')
    return (' · 공식 게시물 값 기준: ' + ' ; '.join(hits[:2])) if hits else ' · 공식 게시물 값 기준으로 맞출 것'

def sp_overview_check(t, where=''):
    """신문 기사형 개요(#14857) 검사: head 30자 초과·lead 없음·body 3문장 이상·'HH:MM 숫자명' 중간 집계·시각·인원 불일치 → 실패(exit 1)."""
    errs = []
    if not isinstance(t, dict):
        return errs
    name = t.get('short') or t.get('title') or t.get('key') or '사안'
    ov = t.get('overview')
    if ov is None and isinstance(t.get('report'), dict):
        ov = t['report'].get('overview')
    if ov is None:
        return errs
    label = f'특별 보고 {"[" + where + "] " if where else ""}"{name}"'
    if isinstance(ov, str):
        errs.append(f'{label}: 개요(overview)가 옛 문자열 — {{head, lead, body, updated_at}} 객체로 바꿀 것(30장)')
        return errs
    if not isinstance(ov, dict):
        errs.append(f'{label}: 개요(overview)는 {{head, lead, body, updated_at}} 객체여야 함')
        return errs
    p = sp_overview_parts(t) or {'head': '', 'lead': '', 'body': '', 'updated_at': ''}
    head, lead, body = p['head'], p['lead'], p['body']
    if not head:
        errs.append(f'{label}: 개요 head(제목) 없음 — 한 줄 제목(30자 이내, 핵심 숫자·결과 1개)을 넣을 것')
    elif len(head) > OVERVIEW_HEAD_MAX:
        errs.append(f'{label}: 개요 head {len(head)}자(공백 포함 30자 이내) — "{head[:40]}"')
    if not lead:
        errs.append(f'{label}: 개요 lead(첫 문장) 없음 — 누가·언제·어디서·무엇을·결과를 한 문장(90자 안팎)으로 넣을 것')
    if body and len(sp_overview_sents(body)) > OVERVIEW_BODY_MAX_SENTS:
        errs.append(f'{label}: 개요 body {len(sp_overview_sents(body))}문장(2문장 이내) — 1문장 배경 + 1문장 지금 상황·다음 일로 줄일 것')
    for k, v in (('head', head), ('lead', lead), ('body', body)):
        m = OV_MID_AGG_RE.search(v)
        if m:
            errs.append(f'{label}: 개요 {k}에 중간 집계 "{m.group(0)}" — 분 단위 시각·중간 집계는 개요에 쓰지 말고 최종 수치만 쓸 것')
    R = t.get('report') if isinstance(t.get('report'), dict) else {}
    srcs = {'overview': ' '.join([head, lead, body]).strip(), 'gist': str(t.get('gist') or '').strip(),
            'report': ' '.join(report_strings(t) + [str(R.get('change_note') or ''), str(t.get('change_detail') or '')]).strip()}
    for anchor in ('폐회', '개회'):
        sets = {k: _ov_anchor_times(v, anchor) for k, v in srcs.items()}
        for src_k, ts in sets.items():
            others = set().union(*[sets[o] for o in sets if o != src_k])
            for tm in sorted(ts):
                if others and tm not in others:
                    errs.append(f'{label}: {anchor} 시각 불일치 — {src_k} {tm} ≠ 다른 자료 {"·".join(sorted(others))} ({src_k}: {"·".join(sorted(ts))}){_ov_official_hint(t, anchor)}')
    nsets = {k: _ov_attendance_nums(v) for k, v in srcs.items()}
    for src_k, ns_ in nsets.items():
        others = set().union(*[nsets[o] for o in nsets if o != src_k])
        for n in sorted(ns_):
            if others and n not in others:
                errs.append(f'{label}: 인원 불일치 — {src_k} {int(n):,}명 ≠ 다른 자료 {"·".join(f"{int(x):,}명" for x in sorted(others))} ({src_k}: {"·".join(f"{int(x):,}명" for x in sorted(ns_))}){_ov_official_hint(t, "결과보고")}')
    return errs

def sp_overview_warnings(topics):
    """활성 특별 보고 사안 개요 없음 경고(exit 0 유지) — 신문 기사형(head·lead·body) 개요를 넣을 것."""
    warns = []
    for i, t in enumerate(topics or []):
        if not isinstance(t, dict) or t.get('closed'):
            continue
        name = t.get('short') or t.get('title') or t.get('key') or f'사안 {i + 1}'
        if not sp_overview_parts(t):
            warns.append(f'특별 보고 "{name}": 개요(overview) 없음 — 신문 기사형 {{head, lead, body}} 개요를 넣을 것(WRITING-GUIDE 30장)')
    return warns
REF_OLD_NAME = '관련 근거 및 자료 출처'
_JUDGE_LEAD_RE = re.compile(r'^\s*\[(이상 없음|확인 필요|기한 초과 의심)\]')
DEEP_BAD = ['확률', '가능성이 높', '것으로 전망', '전망된다', '것으로 보인다', '에브리타임']
SUMMARY_MAX = 340   # 2026-12-21 #12266 인원 비율 표기로 300 → 340
KAKAO_MAX = 1500   # 2026-12-21 #12266 인원 비율 표기로 1400 → 1500
KAKAO_LINE_MAX = 190   # 2026-12-21 #12266 인원 비율 표기로 160 → 190
BRIEF_LINE_MAX = 90
FOOT_LINE_MAX = 100

def deep_texts(t):
    secs = [x for x in ((t.get('deep') or {}).get('sec') or []) if isinstance(x, dict)]
    res = []
    for s in secs:
        for x in (s.get('p') or []) + (s.get('li') or []):
            if isinstance(x, str) and x.strip():
                res.append((s.get('t'), x))
        for r in (s.get('tl') or []):
            if isinstance(r, (list, tuple)) and len(r) == 2:
                res.append((s.get('t'), str(r[0]) + ' ' + str(r[1])))
    return secs, res

def _report_above_fields(R, DET):
    """위 칸(1단계 보고자료 + 2단계 통합 경과·규정 쟁점 표·경우별 대응) 산문 전부."""
    F = _report_prose_fields(R, DET)
    for i, b in enumerate(DET.get('branches') or []):
        if isinstance(b, dict) and str(b.get('cond') or '').strip():
            F.append((f'경우별 대응 {i + 1} 조건', str(b.get('cond'))))
    return F

def _ref_dup_check(t, w):
    """참고 자료(원문·출처) 산문이 위 칸(1단계·2단계 본문)과 같은 문장이면 실패(#10417)."""
    R = t.get('report') if isinstance(t.get('report'), dict) else {}
    DET = R.get('detail') if isinstance(R.get('detail'), dict) else {}
    seen = {}
    for where, s in _report_above_fields(R, DET):
        for x in sents(s):
            n = norm(x)
            if len(n) >= 15:
                seen.setdefault(n, where)
    if not seen:
        return
    for sec in ((t.get('deep') or {}).get('sec') or []):
        if not isinstance(sec, dict):
            continue
        items = list(sec.get('p') or []) + list(sec.get('li') or [])
        items += [str(r[1]) for r in (sec.get('tl') or []) if isinstance(r, (list, tuple)) and len(r) == 2]
        for x in items:
            if _JUDGE_LEAD_RE.match(str(x or '').strip()):
                continue
            for st in sents(x):
                n = norm(st)
                if len(n) < 15:
                    continue
                for pn, pw in seen.items():
                    if n == pn or (len(n) >= 20 and (n in pn or pn in n)) or (len(pn) >= 20 and (pn in n)):
                        out.append(f'{w}: 참고 자료에 위 칸({pw})과 같은 문장 — "{st[:26]}…" (참고 자료 칸에는 위 칸에 없는 정보만 넣는다)')
                        break

def deep_check(t, w):
    d = t.get('deep') or {}
    if not d:
        return
    secs, texts = deep_texts(t)
    if not secs:
        out.append(f'{w}: deep.sec가 비어 있음(심층 분석을 넣을 거면 항목 필수)')
        return
    _has_rep = isinstance(t.get('report'), dict) and bool(t.get('report'))
    _open = (not t.get('closed')) and _has_rep
    for s in secs:
        name = s.get('t') or ''
        if name not in SEC_OK:
            out.append(f'{w}: 심층 항목명 "{name}"이(가) 허용 항목 목록에 없음')
        if re.match(r'^\s*\d+\s*[.)]\s*', name):
            out.append(f'{w}: 심층 항목명 "{name}"에 앞 번호가 붙음 — 번호 없이 쓸 것')
        if _open and name in REF_BANNED_SECTIONS:
            out.append(f'{w}: 참고 자료에 지운 옛 섹션 "{name}"이 남아 있음 — 위 칸과 겹쳐 참고 자료 칸에는 위 칸에 없는 정보만 넣는다')
        if _open and name in REF_MAX_LINES:
            _nl = len(s.get('p') or []) + len(s.get('li') or []) + len(s.get('tl') or [])
            if _nl > REF_MAX_LINES[name]:
                out.append(f'{w}/{name}: {_nl}줄(위 칸에 없는 것만, {REF_MAX_LINES[name]}줄 이내)')
        if _open and name == '기구별 선언 요지':
            _nl = len(s.get('li') or [])
            if _nl != 4:
                out.append(f'{w}/기구별 선언 요지: {_nl}개 항목(4건, 한 줄씩)')
        for x in (s.get('p') or []):
            if not isinstance(x, str) or not x.strip():
                out.append(f'{w}/{name}: 빈 문단')
        for x in (s.get('li') or []):
            if not isinstance(x, str) or not x.strip():
                out.append(f'{w}/{name}: 빈 항목')
        for r in (s.get('tl') or []):
            if not isinstance(r, (list, tuple)) or len(r) != 2 or not str(r[0]).strip() or not str(r[1]).strip():
                out.append(f'{w}/{name}: 경과 표는 [날짜, 내용] 두 칸이어야 함')
        for l in (s.get('link') or []):
            if not isinstance(l, (list, tuple)) or len(l) != 2 or not str(l[0]).strip():
                out.append(f'{w}/{name}: 링크는 [이름, 주소] 두 칸이어야 함')
            elif not re.match(r'^https?://\S+$', str(l[1])):
                out.append(f'{w}/{name}: 링크 주소 형식 오류 {str(l[1])[:40]}')
        if not (s.get('p') or s.get('li') or s.get('tl') or s.get('link')):
            out.append(f'{w}/{name}: 내용 없음')
        # 배경 설명은 두 문장 이내
        if name in ('발생 배경', '보도 배경'):
            n = 0
            for x in (s.get('p') or []) + (s.get('li') or []):
                n += len(sents(x))
            if n > 2:
                out.append(f'{w}/{name}: 배경 설명 {n}문장(두 문장 이내)')
    for _, x in texts:
        look(f'{w}/심층', x)
        private(f'{w}/심층', x)
        weekday_check(f'{w}/심층', x)
        person(f'{w}/심층', x)
        for b in DEEP_BAD:
            if b in x:
                out.append(f'{w}/심층: "{b}" 표현')
    note = d.get('note') or ''
    look(w, note)
    for b in DEEP_BAD:
        if b in note:
            out.append(f'{w}: "{b}" 표현')
    if len(sents(note)) > 1:
        out.append(f'{w}: deep.note는 확인 한계 한 줄로')
    if _open:
        for s in secs:
            for x in (s.get('p') or []) + (s.get('li') or []):
                if _JUDGE_LEAD_RE.match(str(x or '').strip()):
                    continue
                for ph in REF_BANNED_PHRASES:
                    if ph in str(x):
                        out.append(f'{w}/참고 자료: 위 칸과 겹치는 문구 "{ph}"가 남아 있음 — 참고 자료 칸에는 위 칸에 없는 정보만 넣는다')
        _ref_dup_check(t, w)
    else:
        # 옛 심층 분석(보고자료 형식 이전 사안)은 요약에 없는 사실 3개 이상일 때만
        summ = norm(t.get('gist', '') + t.get('spread', '') + t.get('impact', ''))
        fresh = 0
        for _, x in texts:
            n = norm(x)
            if n and n not in summ and (re.search(r'\d', x) or '「' in x):
                fresh += 1
        if fresh < 3:
            out.append(f'{w}: 심층 분석의 새 사실 {fresh}개(3개 이상일 때만 작성)')

def dup_sentences(t, w):
    """같은 문장을 요약과 심층, 또는 사안 안에서 두 번 쓰지 않는다."""
    seen = {}
    texts = [('요약', t.get(k, '')) for k in ('gist', 'spread', 'impact')]
    texts += [('심층', x) for _, x in deep_texts(t)[1]]
    texts += [('카톡', x) for x in (t.get('brief') or [])]
    for where, s in texts:
        for x in sents(s):
            n = norm(x)
            if len(n) < 15:
                continue
            hit = None
            for pn, pw in seen.items():
                if n == pn or (len(n) >= 20 and (n in pn or pn in n)):
                    hit = pw
                    break
            if hit:
                out.append(f'{w}: {hit}·{where}에 같은 문장 반복 — "{x[:26]}…"')
            else:
                seen[n] = where

def dup_clauses(t, w, locs):
    """같은 핵심 구절이 한 사안(요약+심층+카톡)에 두 번 넘게 나오면 실패(2026-12-18 기준)."""
    seen = {}
    for k in ('요약', '심층', '카카오톡'):
        for s in locs.get(k, []):
            for x in sents(s):
                for cl in re.split(r'[,·;]', x):
                    n = norm(cl)
                    if len(n) < 16:
                        continue
                    seen.setdefault(n, []).append((k, cl.strip()))
    for n, v in seen.items():
        if len(v) > 1:
            where = '/'.join(sorted({x[0] for x in v}))
            out.append(f'{w}: 같은 내용이 {len(v)}회 반복({where}) — "{v[0][1][:26]}…"')

# ── 카카오톡 보고 재현(화면 spKakao와 같은 규칙) ──────────
HOME = 'https://vfminbae-code.github.io/dku-student-briefing/'
PRESS = {x['title']: x for x in o.get('meta', {}).get('press', {}).get('items', [])}

def pr_hit(t):
    return [PRESS[k] for k in (t.get('press') or []) if k in PRESS]

STATUSES = ('신규', '추가 동향', '변동 없음', '종결', '확인 보류', '최초 확인')
def sp_new(t):
    """직전 정상 보고 스냅샷과 비교한 결과(status_change)를 우선 쓴다. 없으면 날짜로 추정."""
    if t.get('closed'):
        return '종결'
    if t.get('status_change') in STATUSES:
        return t['status_change']
    b = (REFD - datetime.timedelta(days=1)).isoformat()
    first = t.get('first') or ''
    up = max([t.get('last') or ''] + [x.get('date') or '' for x in pr_hit(t)] + [first])
    return '신규' if first >= b else ('추가 동향' if up >= b else '변동 없음')

def sp_status_label(t):
    """화면·복사 문구의 공식 변동 딱지(app.js spStatLabel과 같은 규칙, 2026-12-20): '공식 변동 없음'·'공식 추가 동향'."""
    st = '종결' if t.get('closed') else sp_new(t)
    return {'변동 없음': '공식 변동 없음', '추가 동향': '공식 추가 동향'}.get(st, st)

SPR_SRC_OK = {'자치 소식', '언론', '업무 참고', '규정', '스토리'}
SPR_TREND_OK = {'up': '↑ 여론 확산', 'flat': '→ 여론 유지', 'down': '↓ 여론 진정'}
SPR_TREND_AR = {'up': '↑', 'flat': '→', 'down': '↓'}
SPR_TREND_WORD = {'up': '확산', 'flat': '유지', 'down': '진정'}
SPR_TREND_SUBJ_OK = ('여론', '언론')
SPR_LABELS = (('situation', '상황'), ('opinion', '여론'), ('rule', '규정'))

def sp_trend_label(t):
    """추이 딱지(app.js sprTrend와 같은 규칙): '↑ 여론 확산'·'→ 언론 유지'·'↓ 여론 진정'. 전일 대비 정기 갱신은 빼고 실제 일정만."""
    R = t.get('report') if isinstance(t.get('report'), dict) else {}
    tr = R.get('trend')
    if tr not in SPR_TREND_WORD:
        return ''
    sub = str(R.get('trend_subject') or '여론').strip() or '여론'
    return f'{SPR_TREND_AR[tr]} {sub} {SPR_TREND_WORD[tr]}'

def sp_deadlines(t):
    """다음 고비: '정기 갱신' 같은 안내 일정은 넣지 않고 실제 일정만(app.js sprDeadlines와 같은 규칙)."""
    R = t.get('report') if isinstance(t.get('report'), dict) else {}
    return [x for x in (R.get('deadlines') or []) if isinstance(x, dict) and not re.search(r'정기\s*갱신', str(x.get('event') or ''))]

def sp_judge_label(t):
    """특별 보고 규정 판정 라벨: verdict.judgment 맨 앞 [이상 없음|확인 필요|기한 초과 의심]."""
    m = re.match(r'^\[(이상 없음|확인 필요|기한 초과 의심)\]', str(((t or {}).get('verdict') or {}).get('judgment') or ''))
    return m.group(1) if m else ''

def sp_conclusion(t):
    """report.conclusion → (next, school). {next, school} 객체 또는 옛 한 문장('→' 앞뒤, '학교는 ' 접두사 제거) — app.js sprConcl과 같은 규칙."""
    R = t.get('report') if isinstance(t.get('report'), dict) else {}
    c = R.get('conclusion')
    if isinstance(c, dict):
        return str(c.get('next') or '').strip(), str(c.get('school') or '').strip()
    s = str(c or '').strip()
    if not s:
        return '', ''
    if '→' in s:
        a, b = s.split('→', 1)
        b = re.sub(r'^학교는\s*', '', b.strip()).strip()
        return a.strip(), b
    return s, ''

def report_strings(t):
    """특별 보고 '보고자료' 형식(report)에 담긴 글 전부."""
    R = t.get('report') if isinstance(t.get('report'), dict) else {}
    _cn, _cs = sp_conclusion(t)
    res = [str(R.get('background') or ''), re.sub(r'</?strong>', '', _cn), re.sub(r'</?strong>', '', _cs), str(R.get('change') or '')]
    for k in ('situation', 'opinion', 'rule'):
        v = R.get(k) or {}
        res.append(str(v.get('text') or '') if isinstance(v, dict) else '')
    for x in (R.get('deadlines') or []):
        if isinstance(x, dict):
            res.append(str(x.get('event') or ''))
    res += [str(x) for x in (R.get('todos') or [])]
    return [x for x in res if x]

SPR_SRC_LABEL = {'자치 소식': '인스타그램', '업무 참고': '에브리타임', '스토리': '인스타그램 스토리'}

def sp_src_txt(src):
    """카카오톡 보고 [출처] 표기 — app.js srcLabel과 같은 규칙(자치 소식→인스타그램, 업무 참고→에브리타임, 스토리→인스타그램 스토리)."""
    return ' '.join(f'[{SPR_SRC_LABEL.get(x, x)}]' for x in (src or []) if x)

def sp_deadline_txt(x):
    d = str(x.get('date') or '')
    try:
        dd = datetime.date.fromisoformat(d[:10])
        ds = f'{dd.month}.{dd.day}.({WD[dd.weekday()]})'
    except ValueError:
        ds = d
    return (ds + ((' ' + str(x.get('time'))) if x.get('time') else '') + ' ' + str(x.get('event') or '')).strip()

SPR_JUDGE_OK = ('이상 없음', '확인 필요', '기한 초과 의심')
SPR_DETAIL_PUBLIC = ('자치 소식', '언론', '스토리')
SPR_DETAIL_ART = re.compile(r'제\s*(\d+)\s*조(?:\s*(?:제\s*)?(\d+)\s*호|\s*([①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳]))?')


def _rule_facts_mini():
    """report.detail.ruleTable 근거(조문) 대조용 조문표(rule_facts.json)."""
    try:
        rf = json.load(open(os.path.join(HERE, 'rule_facts.json'), encoding='utf8'))
    except Exception:
        return [], []
    ents = [e for e in (rf.get('entries') or []) if isinstance(e, dict)]
    names = sorted({str(r.get('name')) for r in (rf.get('rules') or []) if isinstance(r, dict) and r.get('name')}, key=len, reverse=True)
    return ents, names


def _detail_rule_refs(basis):
    """근거(조문) 문자열에서 규정명·조문을 뽑아 rule_facts.json에 실제 있는 조문인지 대조한다."""
    ents, names = _rule_facts_mini()
    s = str(basis or '')
    refs, errs = [], []
    for m in SPR_DETAIL_ART.finditer(s):
        no = int(m.group(1))
        sub = f'{m.group(2)}호' if m.group(2) else (m.group(3) if m.group(3) else None)
        cited = re.sub(r'\s+', '', m.group(0))
        prefix = s[:m.start()]
        rule = None
        pos = -1
        for nm in names:
            i = prefix.rfind(nm)
            if i > pos:
                pos, rule = i, nm
        if not rule:
            errs.append(f'조문 "{cited}" 앞에 규정명이 없음')
            continue
        cands = [e for e in ents if e.get('rule') == rule and e.get('article_no') == no]
        if sub is None:
            ok = bool(cands)
        else:
            ok = any(sub in (e.get('subs') or []) or str(e.get('article')) == f'제{no}조{sub}' for e in cands)
        if not ok:
            known = ', '.join(sorted(str(e.get('article')) for e in ents if e.get('rule') == rule)) or '없음'
            errs.append(f'조문표(rule_facts.json)에 없는 조문 — {rule} {cited} (등록된 조문: {known})')
        refs.append((rule, cited))
    return refs, errs


def _rep_num_tokens(s):
    """보고자료 글에서 같은 사실을 가리키는 숫자 토큰(명·건·회·곳·개·% 또는 100 이상 수)을 뽑는다.
    날짜(12.19.)·시각(16:00)·조문(제13조②)·% 와 함께 쓰인 단위는 토큰으로 만들고, 일수·개월 같은 기간 표기는 뺀다."""
    x = re.sub(r'</?\s*strong\s*>', '', str(s or ''))
    x = re.sub(r'제\s*\d+\s*조(?:[①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳]|\d+\s*호)*', ' ', x)
    x = re.sub(r'(?:20\d{2}\.)?\d{1,2}\.\s?\d{1,2}\.?', ' ', x)
    x = re.sub(r'\d{1,2}:\d{2}', ' ', x)
    toks = []
    for m in re.finditer(r'(\d[\d,]*(?:\.\d+)?)\s*(명|건|회|곳|개|%|퍼센트)', x):
        toks.append(m.group(1).replace(',', '') + m.group(2).replace('퍼센트', '%'))
    rest = re.sub(r'\d[\d,]*(?:\.\d+)?\s*(?:명|건|회|곳|개|%|퍼센트)', ' ', x)
    for m in re.finditer(r'(?<![\d.,])(\d{1,3}(?:,\d{3})+|\d{3,})(?![\d.,])', rest):
        toks.append(m.group(1).replace(',', ''))
    return toks


def _report_prose_fields(R, DET):
    """보고자료 1단계 + 2단계의 산문 칸. (경우별 대응 조건 cond는 1단계 결론의 기준을 가리키므로 숫자 검사에서 빼고 문장 검사에만 넣는다.)"""
    _cc = R.get('conclusion')
    if isinstance(_cc, dict):
        _cn, _cs = str(_cc.get('next') or ''), str(_cc.get('school') or '')
    else:
        _cc0 = str(_cc or '')
        if '→' in _cc0:
            _a, _b = _cc0.split('→', 1)
            _cn, _cs = _a.strip(), re.sub(r'^학교는\s*', '', _b.strip()).strip()
        else:
            _cn, _cs = _cc0.strip(), ''
    F = [('배경', R.get('background')), ('전일 대비', R.get('change')),
         ('앞으로', re.sub(r'</?\s*strong\s*>', '', _cn)), ('학교는', re.sub(r'</?\s*strong\s*>', '', _cs))]
    for key, lab in SPR_LABELS:
        v = R.get(key) or {}
        if isinstance(v, dict):
            F.append((f'{lab} 줄', v.get('text')))
    for i, x in enumerate(R.get('todos') or []):
        F.append((f'학교가 할 일 {i + 1}', x))
    for i, x in enumerate(DET.get('timeline') or []):
        if isinstance(x, dict):
            F.append((f'통합 경과 {i + 1}', x.get('text')))
    for i, x in enumerate(DET.get('ruleTable') or []):
        if isinstance(x, dict):
            F += [(f'규정 쟁점 {i + 1} 쟁점', x.get('issue')), (f'규정 쟁점 {i + 1} 근거', x.get('basis')),
                  (f'규정 쟁점 {i + 1} 상태', x.get('status'))]
    for i, x in enumerate(DET.get('branches') or []):
        if isinstance(x, dict):
            F += [(f'경우별 대응 {i + 1} 결과', x.get('then')), (f'경우별 대응 {i + 1} 대응', x.get('act'))]
    return [(k, str(v or '')) for k, v in F if str(v or '').strip()]


def _detail_dup_check(w, R, DET):
    """같은 사안 보고자료(1단계+2단계) 안에서 같은 문장·같은 숫자 사실이 두 번 나오면 실패."""
    F = _report_prose_fields(R, DET)
    S = list(F) + [(f'경우별 대응 {i + 1} 조건', (b or {}).get('cond')) for i, b in enumerate(DET.get('branches') or []) if isinstance(b, dict)]
    seen = {}
    for where, s in S:
        for x in sents(s):
            n = norm(x)
            if len(n) < 15:
                continue
            hit = None
            for pn, pw in seen.items():
                if n == pn or (len(n) >= 20 and (n in pn or pn in n)):
                    hit = pw
                    break
            if hit:
                out.append(f'{w}: 보고자료 {hit}·{where}에 같은 문장 반복 — "{x[:26]}…"')
            else:
                seen[n] = where
    num = {}
    for where, s in F:
        for tok in _rep_num_tokens(s):
            L = num.setdefault(tok, [])
            if where not in [x for x in L]:
                L.append(where)
    for tok, L in num.items():
        if len(L) > 1:
            out.append(f'{w}: 보고자료에 같은 숫자 "{tok}" 반복({", ".join(L)}) — 같은 사실은 한 번만 쓸 것')


def check_report_detail(t, w):
    """2026-12-20 특별 보고 2단계 상세 검사(2026-12-21 4개 독립 펼침): 1단계 필수 요소·통합 경과·규정 쟁점 표·경우별 대응·중복 금지."""
    R = t.get('report') if isinstance(t.get('report'), dict) else {}
    if not R:
        return
    # 1단계 필수: 판단(앞으로·학교는)·핵심 3줄·다음 고비
    _cn, _cs = sp_conclusion(t)
    if not (_cn or _cs):
        out.append(f'{w}: 1단계 판단(report.conclusion.next·school) 없음')
    elif not _cn or not _cs:
        out.append(f'{w}: report.conclusion은 {{next, school}} 모두 있어야 함 — next={bool(_cn)}, school={bool(_cs)}')
    for key, lab in SPR_LABELS:
        v = R.get(key)
        if not isinstance(v, dict) or not str(v.get('text') or '').strip():
            out.append(f'{w}: 1단계 핵심 3줄 가운데 {lab} 줄(report.{key}) 없음')
        else:
            src = v.get('src')
            if not isinstance(src, list) or not src or any(x not in SPR_SRC_OK for x in src):
                out.append(f'{w}: report.{key}.src 출처 딱지 없음 — 핵심 3줄 각 줄에 출처 딱지(자치 소식·언론·업무 참고·규정·스토리)가 필요하다')
    if not sp_deadlines(t):
        out.append(f'{w}: 다음 고비(report.deadlines) 없음')
    # 2단계(report.detail)
    DET = R.get('detail')
    if not isinstance(DET, dict) or not DET:
        out.append(f'{w}: 2단계 상세(report.detail) 없음 — 통합 경과·규정 쟁점 표·경우별 대응')
        return
    TL = DET.get('timeline')
    if not isinstance(TL, list) or len(TL) < 3:
        out.append(f'{w}: report.detail.timeline(통합 경과)은 3줄 이상 — {len(TL) if isinstance(TL, list) else 0}줄')
    else:
        prev_date = ''
        prev_hhmm = ''
        hot_idx = []
        pub_last = -1
        for i, x in enumerate(TL):
            if not isinstance(x, dict):
                out.append(f'{w}: 통합 경과 {i + 1}번째 항목은 객체여야 함')
                continue
            ds = str(x.get('date') or '')
            try:
                dd_ = datetime.date.fromisoformat(ds[:10])
            except ValueError:
                out.append(f'{w}: 통합 경과 {i + 1} 날짜 형식 오류 "{ds}"')
                continue
            if dd_ > REFD:
                out.append(f'{w}: 통합 경과 {i + 1} 날짜 {ds}가 기준일 {REF}보다 뒤 — 지난 경과만 적을 것')
            tm = str(x.get('time') or '')
            if tm and not re.match(r'^([01]?\d|2[0-3]):[0-5]\d$|^(오전|오후|밤|낮|새벽|아침|저녁)$', tm):
                out.append(f'{w}: 통합 경과 {i + 1} 시각 형식 오류 "{tm}"')
            hhmm = bool(re.match(r'^([01]?\d|2[0-3]):[0-5]\d$', tm))
            if prev_date and ds[:10] < prev_date:
                out.append(f'{w}: 통합 경과가 날짜순이 아님 — {i + 1}번째({ds[:10]})가 앞 항목({prev_date})보다 앞')
            elif ds[:10] == prev_date and hhmm and prev_hhmm and tm < prev_hhmm:
                out.append(f'{w}: 통합 경과 같은 날 시각 순서 오류 — {i + 1}번째 {tm}이 앞 항목 {prev_hhmm}보다 앞')
            prev_date = ds[:10]
            prev_hhmm = tm if hhmm else ''
            tx = str(x.get('text') or '').strip()
            if not tx:
                out.append(f'{w}: 통합 경과 {i + 1} 내용 없음')
            else:
                look(w + ' 통합 경과', tx); private(w + ' 통합 경과', tx); person(w + ' 통합 경과', tx)
                if len(tx) > 80:
                    out.append(f'{w}: 통합 경과 {i + 1} {len(tx)}자(한 줄 80자 이내)')
            src = x.get('src')
            if not isinstance(src, list) or not src or any(s_ not in SPR_SRC_OK for s_ in src):
                out.append(f'{w}: 통합 경과 {i + 1} 출처 딱지 없음/오류 — 자치 소식·언론·업무 참고·규정·스토리 가운데 하나 이상')
            elif any(s_ in SPR_DETAIL_PUBLIC for s_ in src):
                pub_last = i
            if x.get('hot'):
                hot_idx.append(i)
        if len(hot_idx) != 1:
            out.append(f'{w}: 통합 경과 최근 핵심 사건 빨간 점(hot)은 1개여야 함 — {len(hot_idx)}개')
        elif hot_idx[0] != pub_last:
            out.append(f'{w}: 통합 경과 빨간 점(hot)이 가장 최근 핵심 사건이 아님 — 마지막 공개 출처(자치 소식·언론) 항목({pub_last + 1}번째)에 둘 것')
    RT = DET.get('ruleTable')
    if not isinstance(RT, list) or not RT:
        out.append(f'{w}: report.detail.ruleTable(규정 쟁점 표) 없음')
    else:
        for i, r in enumerate(RT):
            if not isinstance(r, dict):
                out.append(f'{w}: 규정 쟁점 {i + 1}행은 객체여야 함')
                continue
            for k, lab in (('issue', '쟁점'), ('basis', '근거(조문)'), ('status', '현재 상태'), ('judge', '판정')):
                if not str(r.get(k) or '').strip():
                    out.append(f'{w}: 규정 쟁점 {i + 1} {lab} 없음')
            j = str(r.get('judge') or '').strip()
            if j and j not in SPR_JUDGE_OK:
                out.append(f'{w}: 규정 쟁점 {i + 1} 판정은 이상 없음·확인 필요·기한 초과 의심 가운데 하나 — "{j}"')
            bs = str(r.get('basis') or '').strip()
            if bs:
                refs, rerrs = _detail_rule_refs(bs)
                for e in rerrs:
                    out.append(f'{w}: 규정 쟁점 {i + 1} 근거(조문) — {e}')
                if not refs:
                    out.append(f'{w}: 규정 쟁점 {i + 1} 근거(조문)에 조문 번호(제N조) 없음 — "{bs}"')
            for k in ('issue', 'basis', 'status'):
                tx = str(r.get(k) or '').strip()
                if tx:
                    look(f'{w} 규정 쟁점', tx); private(f'{w} 규정 쟁점', tx); person(f'{w} 규정 쟁점', tx)
    BR = DET.get('branches')
    if not isinstance(BR, list) or not (2 <= len(BR) <= 3):
        out.append(f'{w}: report.detail.branches(경우별 대응)는 2~3개 — {len(BR) if isinstance(BR, list) else 0}개')
    else:
        for i, b in enumerate(BR):
            if not isinstance(b, dict):
                out.append(f'{w}: 경우별 대응 {i + 1}은 객체여야 함')
                continue
            for k, lab, cap in (('cond', '조건', 30), ('then', '결과', 50), ('act', '대응', 70)):
                tx = str(b.get(k) or '').strip()
                if not tx:
                    out.append(f'{w}: 경우별 대응 {i + 1} {lab} 없음')
                    continue
                look(f'{w} 경우별 대응', tx); private(f'{w} 경우별 대응', tx); person(f'{w} 경우별 대응', tx)
                if len(tx) > cap:
                    out.append(f'{w}: 경우별 대응 {i + 1} {lab} {len(tx)}자({cap}자 이내)')
            src = b.get('src')
            if not isinstance(src, list) or not src or any(s_ not in SPR_SRC_OK for s_ in src):
                out.append(f'{w}: 경우별 대응 {i + 1} 출처 딱지 없음/오류 — 자치 소식·언론·업무 참고·규정·스토리 가운데 하나 이상')
    _detail_dup_check(w, R, DET)


def kakao_body_lines(t):
    """카카오톡 보고 사안별 줄(app.js spKakao와 같은 규칙, C-4): 앞으로·학교는·상황·여론·규정."""
    R = t.get('report') or {}
    j = sp_judge_label(t)
    out = []
    nxt, sch = sp_conclusion(t)
    D = sp_deadlines(t)[:3]
    if nxt:
        ln = '- 앞으로: ' + re.sub(r'</?strong>', '', nxt)
        if D:
            ln += ' (' + ' · '.join(sp_deadline_txt(x) for x in D) + ')'
        out.append(ln)
    A = (R.get('todos') or [])[:3]
    if sch or A:
        out.append('- 학교는:' + ((' ' + sch) if sch else ''))
        for k, x in enumerate(A):
            out.append(f'  {k + 1}) {x}')
    for key, lab in (('situation', '상황'), ('opinion', '여론')):
        v = R.get(key) or {}
        if isinstance(v, dict) and v.get('text'):
            out.append(f'- {lab}: ' + str(v['text']) + ((' ' + sp_src_txt(v.get('src'))) if v.get('src') else ''))
    v = R.get('rule') or {}
    if isinstance(v, dict) and v.get('text'):
        out.append('- 규정: ' + (f'[{j}] ' if j else '') + str(v['text']) + ((' ' + sp_src_txt(v.get('src'))) if v.get('src') else ''))
    return out

def kakao(topics):
    y, m, dd = REPORT.split('-')
    res = ['[학생자치기구 주요 동향 보고]',
           f'{int(m)}. {int(dd)}.({WD[REPORTD.weekday()]}) 작성']
    counts = []
    for i, t in enumerate(topics):
        lines = kakao_body_lines(t)
        ovp = sp_overview_parts(t)
        if ovp and ovp.get('head') and ovp.get('lead'):
            lines = ['개요: ' + ovp['head'] + ' — ' + ovp['lead']] + lines
        elif ovp:
            ov = sp_overview_text(t)
            oss = sp_overview_sents(ov) if ov else []
            if oss:
                lines = ['개요: ' + (oss[0] if len(oss) <= 1 else oss[0] + ' ' + oss[-1])] + lines
        counts.append(len(lines))
        res.append('')
        _head = ' · '.join(x for x in (sp_trend_label(t), sp_status_label(t)) if x)
        res.append(f"[{i + 1}. {t.get('short') or t.get('title')}] ({_head})")
        res += lines
    res += ['', '※ 세부 내용', HOME + '#special']
    return '\n'.join(res) + '\n', counts

def kakao_report(topics):
    """카카오톡 보고 복사 문구 전체(app.js spKakao와 같은 순서): 본문 + 규정 확인 블록 + 세부 내용 링크."""
    body, counts = kakao(topics)
    lines = body.rstrip('\n').split('\n')
    tail = ['', '※ 세부 내용', HOME + '#special']
    head = lines[:-len(tail)] if lines[-len(tail):] == tail else lines
    return '\n'.join(head + rule_footer() + tail) + '\n', counts

# ── 규정 확인 필요 블록 재현(화면 ruleIssues·ruleFooter와 같은 규칙, 2026-12-18) ──
# 특별보고 심층 판정과 자치 소식 '회칙 준수' 판정 가운데 [확인 필요]·[기한 초과 의심]만 모은다.
# 특별보고 사안의 posts에 연결된 게시물은 같은 사안이므로 1건으로 합산한다.
# 2026-12-18 저녁: 보고 줄은 `- [판정] 사안명: 문제 요지 → 확인할 곳`, [기한 초과 의심]을 [확인 필요]보다 먼저 정렬.
# 2026-12-19: 규정 확인 집계는 현재 특별 보고 탭에 게시 중인 사안(종결·마감 지난 사안 제외)만 센다.
RULE_JUDGE = re.compile(r'^\s*\[(확인 필요|기한 초과 의심)\]')
RULE_RANK = {'기한 초과 의심': 0, '확인 필요': 1}
RULE_NEED_RE = re.compile(r'\[(확인 필요|기한 초과 의심)\]')

def rule_where(x):
    m = re.search(r'확인\s*:\s*([^\n]+)$', str(x or '').strip())
    return re.sub(r'[.\s]+$', '', m.group(1)) if m else ''

def rule_clamp(x, cap=70):
    """문제 요지가 cap자를 넘으면 문장 끝(마침표)을 우선 쓰고, 없으면 쉼표·절 경계나 어절 경계에서 자른다(app.js ruleClamp와 같은 규칙)."""
    t = re.sub(r'[.\s]+$', '', str(x or '').strip())
    if len(t) <= cap:
        return t
    acc = ''
    for q in re.split(r'(?<=[.!?])\s+', t):
        if acc and len(acc) + len(q) + 1 > cap:
            break
        if len(q) > cap:
            break
        acc += (' ' if acc else '') + q
    if acc:
        return re.sub(r'[.\s]+$', '', acc)
    c = t[:cap]
    i = max(c.rfind(', '), c.rfind('· '), c.rfind('; '), c.rfind(') '))
    if i >= 20:
        return re.sub(r'[.\s]+$', '', c[:i])
    sp = c.rfind(' ')
    return re.sub(r'[.\s]+$', '', c[:sp] if sp >= 20 else c)

def rule_point(x, ov=None):
    """문제 요지: data.js의 rule_point(짧은 한 줄)를 쓰고, 없으면 판정 이유 첫 문장에서 앞말을 덜어낸다."""
    o = str(ov or '').strip()
    if o:
        return rule_clamp(re.sub(r'[.\s]+$', '', o))
    t = re.sub(r'^\s*\[(확인 필요|기한 초과 의심)\]\s*', '', str(x or '').strip())
    t = re.sub(r'^규정\s*적용\s*:\s*', '', t)
    t = re.sub(r'확인\s*:[\s\S]*$', '', t).strip()
    t = re.split(r'(?<=[.])\s+', t)[0] if t else t
    return rule_clamp(re.sub(r'[.\s]+$', '', t))

def sp_rule_texts(t):
    xs = []
    for sec in ((t.get('deep') or {}).get('sec') or []):
        xs += [str(x) for x in (sec.get('p') or []) + (sec.get('li') or [])]
        xs += [str(r[1]) for r in (sec.get('tl') or []) if isinstance(r, (list, tuple)) and len(r) == 2]
    return [x for x in xs if RULE_JUDGE.match(x)]

def sp_rule_items(t):
    """특별 보고 규정 확인 항목(app.js spRuleItems와 같은 규칙, 2026-12-20 #10581): 보고자료 형식은 규정 쟁점 표
    (ruleTable)에서 판정이 '확인 필요'·'기한 초과 의심'인 행만. 문제 요지는 rule_point(확인 필요 칸 순서),
    확인할 곳은 규정 상세(rule_detail)의 권장 대응(response). 옛 형식은 deep.sec 판정 항목(rule_point·확인: 줄)."""
    R = t.get('report') if isinstance(t.get('report'), dict) else {}
    DET = R.get('detail') if isinstance(R.get('detail'), dict) else {}
    RT = DET.get('ruleTable')
    RD = t.get('rule_detail') if isinstance(t.get('rule_detail'), list) else []
    ov = t.get('rule_point')
    if isinstance(RT, list) and RT:
        needs = [(i, r) for i, r in enumerate(RT)
                 if isinstance(r, dict) and str(r.get('judge') or '').strip() in ('확인 필요', '기한 초과 의심')]
        items = []
        for k, (i, r) in enumerate(needs):
            d = RD[i] if i < len(RD) and isinstance(RD[i], dict) else {}
            pt = ov[k] if isinstance(ov, list) and k < len(ov) else (ov if isinstance(ov, str) else '')
            point = rule_clamp(re.sub(r'[.\s]+$', '', str(pt or d.get('reason') or '').strip()))
            where = re.sub(r'[.\s]+$', '', str(d.get('response') or '').strip())
            items.append({'label': str(r.get('judge')).strip(), 'point': point, 'where': where})
        return items
    xs = sp_rule_texts(t)
    return [{'label': RULE_JUDGE.match(x).group(1),
             'point': rule_point(x, ov[i] if isinstance(ov, list) else ov),
             'where': rule_where(x)} for i, x in enumerate(xs)]

def active_topics():
    """현재 특별 보고 탭에 게시 중인 사안: 종결(closed) 아님, from ≤ 기준일 ≤ until, 연결 게시물·보도 있음."""
    pids = {str(p.get('id')) for p in o.get('posts', [])}
    res = []
    for t in o['meta'].get('special', {}).get('topics', []):
        if t.get('closed'):
            continue
        frm, until = str(t.get('from') or '')[:10], str(t.get('until') or '')[:10]
        if frm and REF < frm:
            continue
        if until and REF > until:
            continue
        if not any(str(i) in pids for i in (t.get('posts') or [])) and not any(k in PRESS for k in (t.get('press') or [])):
            continue
        res.append(t)
    return res

def post_rule_need(p):
    """게시물의 '회칙 준수' 판정 또는 요약 끝 [확인 필요]·[기한 초과 의심] 라벨 유무(app.js ruleNeed와 같은 규칙)."""
    for f in (p.get('facts') or []):
        if isinstance(f, (list, tuple)) and len(f) > 1 and str(f[0]) == '회칙 준수' and RULE_NEED_RE.search(str(f[1] or '')):
            return True
    return bool(RULE_NEED_RE.search(str(p.get('sum') or '')))

def rule_issues():
    out, cov = [], set()
    for t in active_topics():
        items = sp_rule_items(t)
        if not items:
            continue
        items.sort(key=lambda it: RULE_RANK.get(it['label'], 9))
        out.append({'key': t.get('key') or t.get('short') or t.get('title'),
                    'name': str(t.get('rule_short') or t.get('short') or t.get('title') or ''),
                    'items': items})
        cov |= {str(i) for i in (t.get('posts') or [])}
    for p in o.get('posts', []):
        if str(p.get('id')) in cov:
            continue
        row = ''
        for f in (p.get('facts') or []):
            if isinstance(f, (list, tuple)) and len(f) > 1 and str(f[0]) == '회칙 준수' and RULE_JUDGE.match(str(f[1])):
                row = str(f[1]); break
        if row:
            out.append({'key': '', 'name': str(p.get('rule_short') or p.get('title') or ''),
                        'items': [{'label': RULE_JUDGE.match(row).group(1),
                                   'point': rule_point(row, p.get('rule_point')),
                                   'where': rule_where(row)}]})
    out.sort(key=lambda g: min(RULE_RANK.get(it['label'], 9) for it in g['items']))
    return out

def rule_source_counts():
    """규정 확인 건수의 출처별 내역(app.js ruleSourceCounts와 같은 규칙): 자치 소식·특별 보고 사안·중복."""
    sp = [t for t in active_topics() if sp_rule_items(t)]
    fd = [p for p in o.get('posts', []) if post_rule_need(p)]
    sp_ids = {str(i) for t in sp for i in (t.get('posts') or [])}
    ov = [p for p in fd if str(p.get('id')) in sp_ids]
    return {'feed': len(fd), 'sp': len(sp), 'ov': len(ov)}

def rule_footer(key=None):
    L = [g for g in rule_issues() if key is None or g['key'] == key]
    if not L:
        return []
    c = rule_source_counts() if key is None else None
    head = f'※ 규정 확인 필요 {len(L)}건' + (f" (인스타그램 {c['feed']}·특별 보고 {c['sp']}, 중복 {c['ov']})" if c else '')
    res = ['', head]
    for g in L:
        for it in g['items']:
            res.append(f"- [{it['label']}] {g['name']}: {it['point'] + ' ' if it['point'] else ''}→ {it['where']}")
    return res

# ── 상세 보고 재현: 같은 주소는 한 번만 ─────────────────
posts_by_id = {p['id']: p for p in o['posts']}

def detail_urls(t, used, L=None, PL=None):
    urls = []
    for s in ((t.get('deep') or {}).get('sec') or []):
        for l in (s.get('link') or []):
            u = str(l[1]) if isinstance(l, (list, tuple)) and len(l) > 1 else ''
            if u and u not in used:
                used.add(u)
                urls.append(u)
    for p in (L or []):
        u = 'https://www.instagram.com/p/' + p['id'] + '/'
        if u not in used:
            used.add(u)
            urls.append(u)
    for x in (PL or []):
        for l in (x.get('links') or []):
            u = str(l.get('url') or '')
            if u and u not in used:
                used.add(u)
                urls.append(u)
    return urls

def raw_urls(t):
    """복사문에 들어갈 수 있는 주소 전부(중복 제거 전)."""
    L = [posts_by_id[i] for i in (t.get('posts') or []) if i in posts_by_id]
    urls = []
    for s in ((t.get('deep') or {}).get('sec') or []):
        urls += [str(l[1]) for l in (s.get('link') or []) if isinstance(l, (list, tuple)) and len(l) > 1]
    urls += ['https://www.instagram.com/p/' + p['id'] + '/' for p in L]
    for x in pr_hit(t):
        urls += [str(l.get('url') or '') for l in (x.get('links') or []) if l.get('url')]
    return urls

def dup_links(t, w):
    L = [posts_by_id[i] for i in (t.get('posts') or []) if i in posts_by_id]
    used = set()
    d1 = detail_urls(t, used, L, pr_hit(t))
    if len(d1) != len(set(d1)):
        out.append(f'{w}: 이 사안 복사문에 중복 링크')
    # 화면의 중복 제거로도 걸리지 않는(표기만 다른) 같은 주소
    seen = {}
    for u in raw_urls(t):
        k = re.sub(r'^http://', 'https://', u).replace('https://www.', 'https://').rstrip('/')
        if k in seen and seen[k] != u:
            out.append(f'{w}: 표기만 다른 같은 링크 — {u}')
        seen[k] = u

# ── 사실표(facts_key) 교차 검증 ──────────────────────────
def loc_groups(t):
    """요약·심층·카카오톡·언론보도(meta.press)와 보고자료(report) 글을 모은다."""
    L = {'요약': [t.get(k, '') for k in ('gist', 'spread', 'impact')],
         '심층': [x for _, x in deep_texts(t)[1]],
         '카카오톡': [str(x) for x in (t.get('brief') or [])],
         '보고자료': report_strings(t),
         '언론보도': []}
    for x in pr_hit(t):
        L['언론보도'] += [str(x.get('title') or ''), str(x.get('summary') or '')]
        L['언론보도'] += [str(p) for p in (x.get('points') or [])]
    return L

def yt_links(t):
    """사안에서 실제 확인한 유튜브 주소(언론 보도 링크 + 심층 분석 출처)."""
    s = set()
    for x in pr_hit(t):
        for l in (x.get('links') or []):
            if 'youtube.com' in str(l.get('url') or '') or 'youtu.be' in str(l.get('url') or ''):
                s.add(str(l['url']))
    for sec in ((t.get('deep') or {}).get('sec') or []):
        for l in (sec.get('link') or []):
            if len(l) > 1 and ('youtube.com' in str(l[1]) or 'youtu.be' in str(l[1])):
                s.add(str(l[1]))
    return s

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
# ── 특별 보고 3줄 결론(판단 / 조치 / 다음 확인일) 검사 (2026-12-18 저녁 추가) ──
# 모든 특별 보고 사안은 verdict{judgment, action, next_check}를 빠짐없이 갖고, 다음 확인일은
# 정기 업데이트 시각표(07:10·09:10·16:40·22:40·23:30) 가운데 하나를 적어야 한다.
VERDICT_KEYS = (('judgment', '판단'), ('action', '조치'), ('next_check', '다음 확인일'))
VERDICT_SLOTS = ('07:10', '09:10', '16:40', '22:40', '23:30')
# 2026-12-18 밤 13차: 판단(judgment)은 줄 맨 앞에 판정 딱지로 시작하고, 딱지 바로 뒤에 마침표(.)가 오면 실패.
VERDICT_LABEL_RE = re.compile(r'^\[(이상 없음|확인 필요|기한 초과 의심)\]')
VERDICT_LABEL_DOT_RE = re.compile(r'^\[(이상 없음|확인 필요|기한 초과 의심)\]\.')
for t in topics:
    wv = '특별보고 ' + str(t.get('title') or '')[:24]
    vv = t.get('verdict')
    if not isinstance(vv, dict):
        out.append(f'{wv}: 3줄 결론(verdict: 판단·조치·다음 확인일) 없음')
        continue
    for k, lab in VERDICT_KEYS:
        xx = vv.get(k)
        if not isinstance(xx, str) or not xx.strip():
            out.append(f'{wv}: 3줄 결론 "{lab}"({k}) 없음')
            continue
        look(f'{wv} {lab}', xx)
        private(f'{wv} {lab}', xx)
        weekday_check(f'{wv} {lab}', xx)
        person(f'{wv} {lab}', xx)
    nc = str(vv.get('next_check') or '')
    if nc.strip() and not any(sl in nc for sl in VERDICT_SLOTS):
        out.append(f'{wv}: 다음 확인일(next_check)에 정기 업데이트 시각 없음 — "{nc[:40]}"')
    jx = str(vv.get('judgment') or '').strip()
    if jx:
        if not VERDICT_LABEL_RE.match(jx):
            out.append(f'{wv}: 3줄 결론 판단(judgment)이 [판정] 딱지로 시작하지 않음 — "{jx[:30]}…"')
        elif VERDICT_LABEL_DOT_RE.match(jx):
            out.append(f'{wv}: 3줄 결론 판단(judgment) 딱지 바로 뒤에 마침표가 붙음 — "{jx[:30]}…"')
for t in topics:
    w = '특별보고 ' + (t.get('title') or '')[:24]
    for k in ('short', 'gist', 'spread', 'impact', 'brief', 'first', 'last', 'level', 'kind'):
        if not t.get(k):
            out.append(f'{w}: {k} 없음')
    for k in ('title', 'gist', 'spread', 'impact', 'note'):
        look(w, t.get(k, ''))
        private(w, t.get(k, ''))
        weekday_check(w, t.get(k, ''))
        person(w, t.get(k, ''))
    s3 = sum(len(t.get(k, '')) for k in ('gist', 'spread', 'impact'))
    if s3 > SUMMARY_MAX:
        out.append(f'{w}: 상단 요약 {s3}자(상한 {SUMMARY_MAX}자)')
    brief = t.get('brief') or []
    if not (2 <= len(brief) <= 3):
        out.append(f'{w}: 카카오톡 {len(brief)}줄(사안당 2~3줄)')
    for b in brief:
        look(w, b)
        private(w, b)
        weekday_check(w, b)
        person(w, b)
        if len(b) > BRIEF_LINE_MAX:
            out.append(f'{w}: 카카오톡 문구가 {len(b)}자(한 줄 {BRIEF_LINE_MAX}자 이내)')
    # ── 2026-12-20 특별 보고 1단계 '보고자료' 형식(report) 검사 ──
    if not t.get('closed'):
        R = t.get('report')
        if not isinstance(R, dict) or not R:
            out.append(f'{w}: 보고자료 형식(report) 없음 — 배경·추이·한 줄 결론·상황·여론·규정·다음 고비·학교가 할 일')
        else:
            bg = str(R.get('background') or '').strip()
            if not bg:
                out.append(f'{w}: report.background(배경 한 줄) 없음')
            else:
                look(w + ' 배경', bg); private(w + ' 배경', bg); weekday_check(w + ' 배경', bg); person(w + ' 배경', bg)
                if len(bg) > 60:
                    out.append(f'{w}: report.background {len(bg)}자(60자 이내 — 한 줄)')
            if R.get('trend') not in SPR_TREND_OK:
                out.append(f'{w}: report.trend는 up·flat·down 가운데 하나 — {R.get("trend")!r}')
            _sj = R.get('trend_subject')
            if _sj is not None and str(_sj).strip() not in SPR_TREND_SUBJ_OK:
                out.append(f'{w}: report.trend_subject는 여론·언론 가운데 하나 — {_sj!r}')
            if str(R.get('trend_subject') or '여론').strip() == '언론' and any(str(((R.get(k) or {}) if isinstance(R.get(k), dict) else {}).get('src') or []) == ['업무 참고'] for k in ('situation', 'opinion', 'rule')):
                out.append(f'{w}: report.trend_subject가 언론인데 출처가 업무 참고만임 — 데이터 성격에 맞게 여론으로 둘 것')
            _cobj = R.get('conclusion')
            _cn, _cs = sp_conclusion(t)
            if not (_cn or _cs):
                out.append(f'{w}: report.conclusion(판단: 앞으로·학교는) 없음')
            else:
                if not isinstance(_cobj, dict):
                    out.append(f'{w}: report.conclusion이 {{next, school}} 객체가 아님 — 화면은 "→" 앞뒤로 자동 분리하지만 자료는 객체로 나눠 저장할 것')
                if not _cn:
                    out.append(f'{w}: report.conclusion.next(앞으로 조건) 없음')
                else:
                    if '<strong>' not in _cn:
                        out.append(f'{w}: report.conclusion.next(앞으로)에 핵심 날짜 굵게(<strong>) 없음')
                    if re.search(r'<(?!\/?strong>)[a-zA-Z][^>]*>', _cn):
                        out.append(f'{w}: report.conclusion.next에 <strong> 밖의 HTML 태그 — 굵게만 허용')
                if not _cs:
                    out.append(f'{w}: report.conclusion.school(학교는 요지) 없음')
                if re.search(r'<(?!\/?strong>)[a-zA-Z][^>]*>', _cs):
                    out.append(f'{w}: report.conclusion.school에 <strong> 밖의 HTML 태그 — 굵게만 허용')
                plain = re.sub(r'</?strong>', '', (_cn + ' ' + _cs).strip())
                look(w + ' 판단', plain); private(w + ' 판단', plain); weekday_check(w + ' 판단', plain); person(w + ' 판단', plain)
                if len(plain) > 130:
                    out.append(f'{w}: report.conclusion(앞으로·학교는) {len(plain)}자(130자 이내 — 390px 첫 화면, 인원 비율 포함)')
            for key, lab in SPR_LABELS:
                v = R.get(key)
                if not isinstance(v, dict) or not str(v.get('text') or '').strip():
                    out.append(f'{w}: report.{key}({lab} 줄) 없음')
                    continue
                tx = str(v.get('text')).strip()
                look(f'{w} {lab}', tx); private(f'{w} {lab}', tx); weekday_check(f'{w} {lab}', tx); person(f'{w} {lab}', tx)
                if len(tx) > 85:
                    out.append(f'{w}: report.{key} {len(tx)}자(85자 이내 — 390px 첫 화면, 인원 비율 포함)')
                src = v.get('src')
                if not isinstance(src, list) or not src or any(x not in SPR_SRC_OK for x in src):
                    out.append(f'{w}: report.{key}.src 출처 딱지 없음/오류 — 자치 소식·언론·업무 참고·규정·스토리')
            D = R.get('deadlines')
            if not isinstance(D, list) or not (1 <= len(D) <= 3):
                out.append(f'{w}: report.deadlines(다음 고비)는 1~3개')
            else:
                for x in D:
                    if not isinstance(x, dict):
                        out.append(f'{w}: report.deadlines 항목은 객체'); continue
                    ds = str(x.get('date') or '')
                    try:
                        dd_ = datetime.date.fromisoformat(ds[:10])
                    except ValueError:
                        out.append(f'{w}: 다음 고비 날짜 형식 오류 "{ds}"'); continue
                    if dd_ < REFD:
                        out.append(f'{w}: 다음 고비 {ds}가 기준일 {REF}보다 지남 — 지난 일정을 "다음 고비"로 두지 말 것')
                    tm = str(x.get('time') or '')
                    if tm and not re.match(r'^([01]?\d|2[0-3]):[0-5]\d$', tm):
                        out.append(f'{w}: 다음 고비 시각 형식 오류 "{tm}"')
                    ev = str(x.get('event') or '').strip()
                    if not ev:
                        out.append(f'{w}: 다음 고비 {ds} 무슨 일(event) 없음')
                    else:
                        if re.search(r'정기\s*갱신', ev):
                            out.append(f'{w}: 다음 고비에 "정기 갱신"이 들어감 — 마감·개최·게시 종료 같은 실제 일정만 남길 것 ("{ev}")')
                        look(w + ' 다음 고비', ev); private(w + ' 다음 고비', ev); person(w + ' 다음 고비', ev)
            A = R.get('todos')
            if not isinstance(A, list) or not (2 <= len(A) <= 3):
                out.append(f'{w}: report.todos(학교가 할 일)는 2~3개')
            else:
                for x in A:
                    look(w + ' 학교가 할 일', str(x)); private(w + ' 학교가 할 일', str(x)); person(w + ' 학교가 할 일', str(x))
                    if len(str(x)) > 70:
                        out.append(f'{w}: report.todos 항목 {len(str(x))}자(70자 이내)')
        check_report_detail(t, w)
    deep_check(t, w)
    dup_sentences(t, w)
    dup_links(t, w)
    locs = loc_groups(t)
    fk_check(t, w, locs)
    metric_check(t, w, locs)
    topic_like_check(t, w, locs)
    dup_clauses(t, w, locs)
    # 앞뒤가 어긋나는 문장: 이 사안에 붙인 언론 보도를 근거로 쓰지 않겠다고 밝힌 경우
    allb = ' '.join([str(x) for k in locs for x in locs[k]])
    if re.search(r'(?:기사|보도)(?:로|에서)?\s*인용(?:한|된)?\s*(?:내용|부분|문구|사실)?[은는이가]?\s*확인(?:되지|하지 못)', unq(allb)) and pr_hit(t):
        out.append(f'{w}: "기사 인용은 확인되지 않음"과 연결된 언론 보도 {len(pr_hit(t))}건이 서로 어긋남 — 문장 삭제 또는 근거 정리')
    # 지난 일정인데 "예정·진행 중"으로 쓴 문장
    bodies = [t.get(k, '') for k in ('gist', 'spread', 'impact')] + \
             [x for _, x in deep_texts(t)[1]] + list(t.get('brief') or [])
    for b in bodies:
        for x in sents(b):
            if not FUTW.search(x):
                continue
            ds = text_dates(x)
            if ds and all(d < REF for d in ds):
                out.append(f'{w}: 지난 일정({min(ds)})인데 "예정·진행 중" 시제 — "{x[:24]}…"')
    # 발표 건수·채널 수 교차 검증
    alltext = ' '.join(bodies)
    for m in re.finditer(r'학생자치기구\s*(\d+)곳', alltext):
        if t.get('posts') and int(m.group(1)) != len(t['posts']):
            out.append(f'{w}: "학생자치기구 {m.group(1)}곳"인데 연결 게시물 {len(t["posts"])}건')
    for i in (t.get('posts') or []):
        if i not in ids:
            out.append(f'{w}: 없는 게시물 {i}')
    titles = list(PRESS)
    for k in (t.get('press') or []):
        if k not in titles:
            out.append(f'{w}: 없는 보도 제목 "{k}"')

text, counts = kakao(active_topics())
if len(text) > KAKAO_MAX:
    out.append(f'카카오톡 보고 본문 {len(text)}자(상한 {KAKAO_MAX}자 · 규정 확인 블록 제외)')
for i, n in enumerate(counts):
    if not (5 <= n <= 10):
        out.append(f'카카오톡 보고 {i + 1}번 사안 {n}줄(개요·앞으로·학교는·할 일·상황·여론·규정 5~10줄)')
KAKAO_TITLE_RE = re.compile(r'^\[(\d+)\. .+\] \((?:(?:↑|→|↓) [^·()]+ · )?(?:공식 변동 없음|공식 추가 동향|신규|종결|확인 보류|최초 확인)\)$')
for _ln in text.split('\n'):
    if _ln.startswith('- ') and len(_ln) > KAKAO_LINE_MAX:
        out.append(f'카카오톡 보고 줄 {len(_ln)}자(한 줄 {KAKAO_LINE_MAX}자 이내) — {_ln[:30]}…')
    if _ln.startswith('개요: ') and len(_ln) > KAKAO_LINE_MAX:
        out.append(f'카카오톡 보고 개요 줄 {len(_ln)}자(한 줄 {KAKAO_LINE_MAX}자 이내) — {_ln[:30]}…')
    if re.match(r'^\s+\d+\) ', _ln) and len(_ln) > KAKAO_LINE_MAX:
        out.append(f'카카오톡 보고 할 일 줄 {len(_ln)}자(한 줄 {KAKAO_LINE_MAX}자 이내) — {_ln[:30]}…')
    if _ln.startswith(('- 결론:', '- 다음 고비:', '- 학교가 할 일:')):
        out.append(f'카카오톡 보고에 옛 줄이 남아 있음(C-4는 - 앞으로:/ - 학교는:) — {_ln[:40]}')
    if _ln.startswith('[') and not _ln.startswith('[학생자치기구'):
        if not KAKAO_TITLE_RE.match(_ln):
            out.append(f'카카오톡 보고 사안 머리 형식 오류("[번호. 사안명] (추이 · 공식 변동)") — {_ln[:60]}')
    if _ln.startswith('- 앞으로:') and re.search(r'정기\s*갱신', _ln):
        out.append(f'카카오톡 보고 앞으로(날짜)에 "정기 갱신"이 들어감 — 실제 일정만 — {_ln[:50]}')
# 보고 문안 끝 '규정 확인 ○건' 블록: `- [판정] 사안명: 문제 요지 → 확인할 곳` 형식, 100자 이내, [기한 초과 의심] 먼저
RULE_ITEMS = rule_issues()
for g in RULE_ITEMS:
    for it in g['items']:
        if not it['where']:
            out.append(f"규정 확인 '{g['name']}': 확인할 곳(확인: …) 없음")
        if not it['point']:
            out.append(f"규정 확인 '{g['name']}': 문제 요지(rule_point) 없음")
RULE_LINE_RE = re.compile(r'^- \[(기한 초과 의심|확인 필요)\] .+: .+ → .+$')
_prev_rank = -1
for ln in [x for x in rule_footer() if x.startswith('- ')]:
    if len(ln) > FOOT_LINE_MAX:
        out.append(f'규정 확인 한 줄 {len(ln)}자(한 줄 {FOOT_LINE_MAX}자 이내) — {ln[:30]}…')
    m = RULE_LINE_RE.match(ln)
    if not m:
        out.append(f'규정 확인 한 줄 형식 오류("- [판정] 사안: 문제 요지 → 확인할 곳") — {ln[:40]}…')
    else:
        r = RULE_RANK[m.group(1)]
        if r < _prev_rank:
            out.append(f'규정 확인 줄 정렬 오류 — [기한 초과 의심]이 [확인 필요]보다 앞에 와야 함 — {ln[:40]}…')
        _prev_rank = r

# ── 카카오톡 보고 문구 검사 (2026-12-19 추가) ──
# 1) `규정 확인 N건 (인스타그램 A·특별 보고 B, 중복 C)`에서 A + B − C == N이고, B가 현재 게시 중인
#    특별 보고 사안의 규정 확인 건수와 같은지(raw 데이터에서 독립적으로 다시 센다).
# 2) 각 항목 줄이 문장 중간(→·…·미완결 조사 등)에서 잘려 끝나지 않는지.
KAKAO_FULL, _kcounts = kakao_report(active_topics())
_khead = re.compile(r'^※ 규정 확인 필요 (\d+)건 \(인스타그램 (\d+)·특별 보고 (\d+), 중복 (\d+)\)$')
_khl = [x for x in KAKAO_FULL.split('\n') if x.startswith('※ 규정 확인 필요 ')]
if RULE_ITEMS:
    if len(_khl) != 1:
        out.append(f'카카오톡 보고 문구: 규정 확인 건수 줄이 {len(_khl)}개(1개여야 함)')
    else:
        _hm = _khead.match(_khl[0])
        if not _hm:
            out.append(f'카카오톡 보고 문구: 규정 확인 건수 줄 형식 오류 — {_khl[0][:60]}')
        else:
            _n, _a, _b, _c = map(int, _hm.groups())
            if _a + _b - _c != _n:
                out.append(f'카카오톡 보고 문구: 규정 확인 {_n}건 ≠ 인스타그램 {_a} + 특별 보고 {_b} − 중복 {_c}')
            if _n != len(RULE_ITEMS):
                out.append(f'카카오톡 보고 문구: 규정 확인 {_n}건 ≠ 실제 규정 확인 항목 {len(RULE_ITEMS)}건')
            # 현재 게시 중인 특별 보고 사안(종결 아님·게시 기간 내·연결 게시물/보도 있음) 중 규정 확인 항목이 있는 사안 수
            _pids = {str(p.get('id')) for p in o.get('posts', [])}
            _posted = [t for t in o['meta'].get('special', {}).get('topics', [])
                       if not t.get('closed')
                       and (not t.get('from') or REF >= str(t['from'])[:10])
                       and (not t.get('until') or REF <= str(t['until'])[:10])
                       and (any(str(i) in _pids for i in (t.get('posts') or []))
                            or any(k in PRESS for k in (t.get('press') or [])))]
            _b_sp = [t for t in _posted if sp_rule_items(t)]
            if _b != len(_b_sp):
                out.append(f'카카오톡 보고 문구: 특별 보고 {_b}건 ≠ 현재 게시 중인 특별 보고 사안의 규정 확인 {len(_b_sp)}건(게시 사안 {len(_posted)}건)')
            if _b > len(_posted):
                out.append(f'카카오톡 보고 문구: 특별 보고 {_b}건이 현재 게시 중인 특별 보고 사안 {len(_posted)}건보다 많음 — 내려간 사안을 세고 있음')
CUT_END_RE = re.compile(r'(?:(?:→|…|\.\.\.)|[,;:·]|(?:[\d)\]}>A-Za-z.])\s?(?:이|가|은|는|을|를|의|에|와|과|도|로|만|부터|까지|에서|에게|으로)|(?:하며|하고|하여|이며|이나|지만|면서|어서|아서|여서))\s*$')
for _ln in KAKAO_FULL.split('\n'):
    if not re.match(r'^(?:\d+\. |- )', _ln):
        continue
    if re.search(r'(?:→|…|\.\.\.)\s*$', _ln):
        out.append(f'카카오톡 보고 문구: 줄이 문장 중간에서 잘림 — {_ln[:40]}')
        continue
    if _ln.startswith('- [') and re.match(r'^- \[(기한 초과 의심|확인 필요)\] ', _ln):
        _m = RULE_LINE_RE.match(_ln)
        if not _m:
            out.append(f'카카오톡 보고 문구: 규정 확인 줄 형식 오류 — {_ln[:40]}…')
        elif ' → ' in _ln and ': ' in _ln:
            _pt = _ln.split(': ', 1)[1].rsplit(' → ', 1)[0]
            if CUT_END_RE.search(_pt):
                out.append(f'카카오톡 보고 문구: 문제 요지가 문장 중간에서 끊김 — {_ln[:40]}…')
    elif CUT_END_RE.search(_ln):
        out.append(f'카카오톡 보고 문구: 줄이 문장 중간에서 끝남 — {_ln[:40]}…')

for x in o['meta'].get('press', {}).get('items', []):
    w = '언론 보도 ' + (x.get('title') or '')[:24]
    for s in [x.get('title', ''), x.get('summary', '')] + (x.get('points') or []):
        look(w, s)
        private(w, s)
        weekday_check(w, s)
    for l in (x.get('links') or []):
        if not re.match(r'^https?://\S+$', str(l.get('url') or '')):
            out.append(f'{w}: 링크 주소 형식 오류')

# ── 수집 상태·기준시각·변동 분류 (2·3·4번) ─────────────────
CS = o.get('meta', {}).get('collection_status')
if not isinstance(CS, dict):
    out.append('meta.collection_status 없음 — 계정별 실제 수집 상태를 기록할 것')
else:
    for k in ('checked_at', 'total', 'verified', 'partial', 'failed', 'has_log'):
        if k not in CS:
            out.append(f'meta.collection_status.{k} 없음')
    tot = CS.get('total')
    if tot != len(o.get('meta', {}).get('accounts', [])):
        out.append(f'meta.collection_status.total {tot} — 등록 계정 {len(o.get("meta", {}).get("accounts", []))}개와 불일치')
    n = sum(int(CS.get(k) or 0) for k in ('verified', 'partial', 'failed'))
    if CS.get('has_log'):
        if n != tot:
            out.append(f'meta.collection_status 확인 합계 {n} — 전체 {tot}개와 불일치')
        acc = CS.get('accounts') or {}
        if len(acc) != tot:
            out.append(f'meta.collection_status.accounts {len(acc)}개 — 전체 {tot}개 기록 필요')
        for h, a in list(acc.items()):
            if (a or {}).get('status') not in ('verified', 'partial', 'failed'):
                out.append(f'meta.collection_status.accounts.{h}.status 값 오류')
    else:
        if n:
            out.append('meta.collection_status: has_log=false인데 확인 건수를 기록함 — 임의 숫자를 만들지 말 것')
        if not CS.get('note'):
            out.append('meta.collection_status: has_log=false이면 확인 기록 없음 사유(note)를 남길 것')

SRC_T = ('updated_ig', 'updated_press', 'updated_special')
for k in SRC_T:
    v = str(o.get('meta', {}).get(k) or '')
    if not re.match(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}$', v):
        out.append(f'meta.{k} 없거나 형식 오류("{v}") — 자료별 최종 확인 시각(KST)을 분리 기록할 것')
if (isinstance(o_pub.get('staff_enc'), dict) or isinstance(o_pub.get('et_enc'), dict)) and not re.match(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}$', str(o.get('meta', {}).get('updated_et') or '')):
    out.append('meta.updated_et 없음 — 내부 참고 최종 확인 시각을 기록할 것')
# 2026-12-18 밤 13차: 언론 보도 갱신 시각은 meta.updated_press 한 곳에만 둔다(meta.press.updated 금지).
if isinstance(o.get('meta', {}).get('press'), dict) and 'updated' in o['meta']['press']:
    out.append('meta.press.updated 남아 있음 — 언론 보도 갱신 시각은 meta.updated_press 한 곳에만 기록할 것')
RD = str(o.get('meta', {}).get('report_date') or '')
if not re.match(r'^\d{4}-\d{2}-\d{2}$', RD):
    out.append('meta.report_date 없음 — 보고서 작성일(오늘 요약·카톡 기준일)을 기록할 것')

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
_VAC = o.get('meta', {}).get('vacation')
if _VAC is not None:
    if not isinstance(_VAC, dict):
        out.append('meta.vacation 형식 오류 — {from,to,weekday,weekend} 객체')
    else:
        for _k in ('weekday', 'weekend'):
            _a = _VAC.get(_k)
            if not isinstance(_a, list) or not _a or any(not re.match(r'^([01]?\d|2[0-3]):[0-5]\d$', str(t)) for t in _a):
                out.append(f'meta.vacation.{_k} 오류 — HH:MM 시각 목록(예 ["09:10","22:40"])')

term_hit = []
for t in topics:
    w = '특별보고 ' + (t.get('title') or '')[:20]
    st = t.get('status_change')
    if st and st not in STATUSES:
        out.append(f'{w}: status_change "{st}" 값 오류')
    if st in ('신규', '추가 동향'):
        cd = str(t.get('change_detail') or '').strip()
        if len(cd) < 15:
            out.append(f'{w}: {st}인데 change_detail이 없거나 짧음 — 무엇이 달라졌는지 구체적으로')
    if st and not t.get('prev_report'):
        out.append(f'{w}: prev_report(비교한 직전 보고 기준시각) 없음')

# ── 조문 인용·원문 링크·회칙 준수 표시 점검 (2026-12-18 추가) ──
ART_RE = re.compile(r'제\s*(\d+)\s*조')
DISTINCT = ('구분', '별개', '아님', '다름', '다르')
# 대학 규정 이름 → 현행 원문 URL의 seq·historySeq (work/dku/rules/INDEX.md 2026-12-18 확인분과 같은 값)
UNI_RULE_LINKS = [
    ('학칙 시행세칙', 'seq=8&historySeq=3573', r'학칙\s*시행세칙'),
    ('학칙', 'seq=7&historySeq=3599', r'(?<!시행\s)학칙(?!\s*시행세칙)'),
    ('학생생활 규정', 'seq=92&historySeq=400', r'학생생활\s*규정'),
    ('학생자치단체운영 규정', 'seq=93&historySeq=2621', r'학생자치단체운영\s*규정'),
    ('학생상벌 규정', 'seq=94&historySeq=3521', r'학생상벌\s*규정'),
    ('장학금 지급 규정', 'seq=96&historySeq=3551', r'장학금\s*지급\s*규정'),
    ('계약학과 운영에 관한 규정', 'seq=119&historySeq=3406', r'계약학과\s*운영에\s*관한\s*규정'),
    ('인권센터 운영규정', 'seq=336&historySeq=3441', r'인권센터\s*운영\s*규정'),
    ('학생지도위원회 규정', 'seq=211&historySeq=423', r'학생지도위원회\s*규정'),
    ('학생지원총괄위원회 규정', 'seq=482&historySeq=3572', r'학생지원총괄위원회\s*규정'),
    ('장학위원회 규정', 'seq=214&historySeq=2533', r'장학위원회\s*규정'),
    ('등록금심의위원회 규정', 'seq=241&historySeq=2229', r'등록금심의위원회\s*규정'),
    ('위원회 설치규정', 'seq=208&historySeq=3480', r'위원회\s*설치\s*규정'),
]

for t in topics:
    short = (t.get('title') or '')[:18]
    blob = ' '.join(str(t.get(k, '')) for k in ('gist', 'spread', 'impact')) + ' ' + \
           ' '.join(x for _, x in deep_texts(t)[1]) + ' ' + ' '.join(str(x) for x in (t.get('brief') or []))
    seen_distinction = False
    distinct_uses = 0
    for s in sents(blob):
        has_hak, has_council = '학칙' in s, '학생회칙' in s
        if has_hak and has_council and any(k in s for k in DISTINCT):
            seen_distinction = True
            if re.search(r'학생회칙[^.]{0,12}?(?:별개|구분|다른)[^.]{0,12}?학칙', s):
                distinct_uses += 1
        # 학칙/학생회칙 구분은 사안당 처음 한 번만 쓰고, 이후에는 '학칙 제○조'로 축약해 통과시킨다.
        if has_hak and not has_council and not any(k in s for k in DISTINCT):
            if not (seen_distinction and ART_RE.search(s)):
                out.append(f'특별보고 {short}: "학칙"과 "학생회칙" 혼동 — {s[:30]}…')
        if '부결' in s and any(k in s for k in ('총회', '안건', '정족수')):
            out.append(f'특별보고 {short}: "부결" 대신 "미의결"(정족수 미달) 확인 — {s[:30]}…')
        if '투표율' in s and '찬성률' in s:
            out.append(f'특별보고 {short}: 투표율·찬성률 혼용 — {s[:30]}…')
    if distinct_uses > 1:
        out.append(f'특별보고 {short}: "학생회칙과 별개인 학칙" 구분 표현 {distinct_uses}회 — 사안당 처음 한 번만 쓰고 이후에는 "학칙 제○조"로 축약')
    # 징계 조항(학생상벌 규정)은 실제 징계 검토 사안일 때만 — 시국선언 사안에는 넣지 않는다.
    if t.get('kind') in ('시국선언', '학생총회') and ('학생상벌' in blob or '징계' in blob):
        out.append(f'특별보고 {short}: 시국선언·학생총회 사안에 학생상벌 규정·징계 조항 인용 — 실제 징계 검토 사안일 때만 쓸 것')
    # 관심·평시 사안은 인용 조문을 2개 이하로 핵심만 남긴다.
    if t.get('level') in ('관심', '평시'):
        arts = sorted(set(ART_RE.findall(blob)), key=lambda x: int(x))
        if len(arts) > 2:
            out.append(f'특별보고 {short}: 관심 등급인데 조문 {len(arts)}개 인용({", ".join("제" + a + "조" for a in arts)}) — 2개 이하로 줄일 것')
    # 인용한 대학 규정마다 '근거·출처'에 rule.dankook.ac.kr 현행 원문 링크를 붙인다.
    link_urls = ' '.join(str(l[1]) for sec in ((t.get('deep') or {}).get('sec') or [])
                         for l in (sec.get('link') or []) if isinstance(l, (list, tuple)) and len(l) > 1)
    for name, token, pat in UNI_RULE_LINKS:
        if re.search(pat, blob) and token not in link_urls:
            out.append(f'특별보고 {short}: "{name}"을 인용했는데 근거·출처에 원문 링크 없음 — {token}')
    # 회칙은 확인 범위 밖이라는 note 금지(회칙 조문을 확인해 절차 요건을 적는다)
    note = (t.get('deep') or {}).get('note') or ''
    if '확인 범위 밖' in note and ('회칙' in note or '회의록' in note):
        out.append(f'특별보고 {short}: deep.note에 "회칙은 확인 범위 밖" 문구 — 회칙 조문으로 절차 요건을 확인해 기재할 것')
    _has_cnu = any('학생회칙' in str(a) for d in (t.get('rule_detail') or []) if isinstance(d, dict) for a in (d.get('articles') or []))
    if t.get('kind') in ('시국선언', '학생총회') and '학생회칙' not in blob and not _has_cnu:
        out.append(f'특별보고 {short}: 시국선언·학생총회 사안에 학생회칙상 절차 요건(연합 발의·결의, 회의록 공시 등) 기재 없음')

# ── 규정 판정 라벨·확인처·2문장 이내 점검 (2026-12-18 저녁 추가) ──
JUDGE_LABELS = ('이상 없음', '확인 필요', '기한 초과 의심')
JUDGE_RE = re.compile(r'^\[(이상 없음|확인 필요|기한 초과 의심)\]')

def jsents(s):
    """판정 항목 문장 나누기: 마침표·물음표·느낌표 뒤 공백에서 나누고 날짜(12.8.)는 나누지 않는다."""
    t = re.sub(r'(\d{1,4}\.\d{1,2}\.)(?=\s|$)', lambda m: m.group(1).replace('.', '\ue000'), str(s or '').strip())
    return [p.replace('\ue000', '.').strip() for p in re.split(r'(?<=[.!?])\s+', t) if p.strip()]

CONFIRM_WHERE = LOC + ('총학생회', '총대의원회', '총동아리연합회', '선거관리위원회', '학생팀', '학생처', '학생회',
                       '대의원회', '위원회', '부서', '홍보팀', '교학')

def judge_check(where, x):
    """규정 판정 항목: [라벨] + 이유·조문, 항목당 2문장 이내, 확인 필요/기한 초과 의심은 확인처 한 줄."""
    x = str(x or '').strip()
    m = JUDGE_RE.match(x)
    if not m:
        out.append(f'{where}: 규정 판정 항목은 [이상 없음]·[확인 필요]·[기한 초과 의심] 가운데 하나로 시작해야 함 — "{x[:30]}…"')
        return None
    label = m.group(1)
    ss = jsents(x)
    if len(ss) > 2:
        out.append(f'{where}: "{label}" 항목이 {len(ss)}문장(항목당 2문장 이내) — "{x[:30]}…"')
    if not re.search(r'제\s*\d+\s*조', x) and not re.search(r'(조항|규정)[^.]{0,24}(없음|확인되지 않|해당 없음|해당되지 않)', x):
        out.append(f'{where}: "{label}" 항목에 판단 근거 조문(제○조) 또는 해당 조항 없음 근거가 없음 — "{x[:30]}…"')
    if label in ('확인 필요', '기한 초과 의심'):
        cm = [s for s in ss if re.match(r'^확인\s*:', s)]
        if not cm:
            out.append(f'{where}: "{label}" 항목에 확인처 한 줄("확인: …") 없음 — "{x[:30]}…"')
        else:
            body = re.sub(r'^확인\s*:', '', cm[0]).strip()
            if len(body) < 8 or not any(k in body for k in CONFIRM_WHERE):
                out.append(f'{where}: 확인처가 구체적이지 않음 — 무엇을 어디서 확인할지 한 줄로("{cm[0][:30]}…")')
    return label

# ── 조문표(rule_facts.json) 교차 검증·기한 자동 계산 (2026-12-18 저녁 추가) ──
RF_PATH = os.path.join(HERE, 'rule_facts.json')
RULE_FACTS = {'rules': [], 'entries': []}
if not os.path.exists(RF_PATH):
    out.append('rule_facts.json 없음 — data.js가 인용한 조문과 핵심 수치를 대조할 조문표가 필요하다')
else:
    try:
        RULE_FACTS = json.load(open(RF_PATH, encoding='utf8'))
    except Exception as e:
        out.append(f'rule_facts.json 형식 오류 — {e}')
RF_ENTRIES = [e for e in (RULE_FACTS.get('entries') or []) if isinstance(e, dict)]

RULE_NAME_PATTERNS = [
    ('학생자치단체운영 규정', re.compile(r'학생자치단체운영\s*규정')),
    ('학생생활 규정', re.compile(r'학생생활\s*규정')),
    ('학생상벌 규정', re.compile(r'학생상벌\s*규정')),
    ('장학금 지급 규정', re.compile(r'장학금\s*지급\s*규정')),
    ('계약학과 운영에 관한 규정', re.compile(r'계약학과\s*운영에\s*관한\s*규정')),
    ('인권센터 운영규정', re.compile(r'인권센터\s*운영\s*규정')),
    ('학생지도위원회 규정', re.compile(r'학생지도위원회\s*규정')),
    ('학생지원총괄위원회 규정', re.compile(r'학생지원총괄위원회\s*규정')),
    ('학칙', re.compile(r'(?<!시행\s)학칙(?!\s*시행세칙)')),
    ('학생회칙', re.compile(r'(?<!총)학생회칙|(?<!학생)(?<!총)회칙')),
]
CIRCLED = '①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳'
ART_REF_RE = re.compile(r'제\s*(\d+)\s*조(?:\s*(?:제\s*)?(\d+)\s*호|\s*([' + CIRCLED + r'])|\s*제\s*(\d+)\s*항)?')

def iter_data_strings(x, path=''):
    """data.js의 모든 글(암호문 et_enc 제외)을 경로와 함께 돌려준다."""
    if isinstance(x, dict):
        for k, v in x.items():
            if k in ('et_enc', 'staff_enc'):
                continue
            yield from iter_data_strings(v, f'{path}.{k}' if path else f'.{k}')
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from iter_data_strings(v, f'{path}[{i}]')
    elif isinstance(x, str):
        yield path or '.', x

def rule_sent_spans(s):
    """날짜(12.8.) 뒤 공백은 문장 경계로 보지 않고 문장 구간을 돌려준다."""
    raw = str(s or '')
    masked = re.sub(r'(\d{1,4}\.\d{1,2}\.)(?=\s|$)', lambda m: m.group(1).replace('.', '\ue000'), raw)
    spans, st = [], 0
    for m in re.finditer(r'(?<=[.!?])\s+', masked):
        spans.append((st, m.start()))
        st = m.end()
    spans.append((st, len(raw)))
    return [(a, b) for a, b in spans if raw[a:b].strip()]

def norm_num(s):
    return re.sub(r'[^\d./]', '', str(s or ''))

def check_rule_refs():
    """인용 조문 번호가 조문표에 있는지, 같은 문장의 핵심 수치가 조문표와 같은지 본다."""
    if not RF_ENTRIES:
        return
    for path, s in iter_data_strings(o):
        for a, b in rule_sent_spans(s):
            sent = s[a:b]
            for m in ART_REF_RE.finditer(sent):
                no = int(m.group(1))
                sub = None
                if m.group(2):
                    sub = f'{m.group(2)}호'
                elif m.group(3):
                    sub = m.group(3)
                elif m.group(4):
                    n = int(m.group(4))
                    sub = CIRCLED[n - 1] if 1 <= n <= 20 else f'제{n}항'
                cited = re.sub(r'\s+', '', m.group(0))
                prefix = s[:a] + sent[:m.start()]
                best = None
                for name, pat in RULE_NAME_PATTERNS:
                    for mm in pat.finditer(prefix):
                        if best is None or mm.end() > best[0]:
                            best = (mm.end(), name)
                rule = best[1] if best else None

                def _match(e):
                    return e.get('article_no') == no and (sub is None or sub in (e.get('subs') or []))

                cands = [e for e in RF_ENTRIES if _match(e) and (rule is None or e.get('rule') == rule)]
                if not cands and rule is None:
                    cands = [e for e in RF_ENTRIES if _match(e)]
                if not cands:
                    if rule:
                        out.append(f'data.js {path}: 조문표(rule_facts.json)에 없는 조문 — {rule} {cited} (원문 확인 후 조문표에 등록할 것)')
                    else:
                        out.append(f'data.js {path}: 조문표(rule_facts.json)에 없는 조문 — {cited} (규정명을 함께 적거나 조문표에 등록할 것)')
                    continue
                names = sorted({str(e.get('rule')) for e in cands})
                if len(names) > 1:
                    out.append(f'data.js {path}: 조문의 규정명을 가릴 수 없음 — {cited} ({"/".join(names)})')
                for e in cands:
                    for nc in (e.get('numeric_checks') or []):
                        pat, expect = nc.get('pattern'), nc.get('expect')
                        if not pat or expect is None:
                            continue
                        try:
                            for mm in re.finditer(pat, sent):
                                got = next((g for g in mm.groups() if g is not None), None)
                                if got is None:
                                    continue
                                if norm_num(got) != norm_num(expect):
                                    msg = (f'data.js {path}: 조문 핵심 수치 불일치 — {e.get("rule")} {e.get("article")} '
                                           f'{nc.get("label") or "핵심 수치"}: "{mm.group(0)}"인데 조문표는 {expect}')
                                    if msg not in out:
                                        out.append(msg)
                        except re.error:
                            out.append(f'rule_facts.json: 정규식 오류 — {pat}')

check_rule_refs()

# 기한 판정 자동 계산: 회의일·게시일(제7조② 회의록 7일 이내 공시), 투표일(제105조 선거시기 11월)
MD_TOKEN_S = r'(?:20\d{2}\.\s*)?\d{1,2}\.\s*\d{1,2}\.|\d{1,2}\s*월\s*\d{1,2}\s*일'

def md_dates(s):
    """'11.11.'과 '11월 11일' 표기를 기준일과 같은 해 기준 날짜로 뽑는다."""
    res = set()
    raw = str(s or '')
    for m in re.finditer(r'(?:20(\d{2})[.\s]*)?(\d{1,2})\.\s*(\d{1,2})\.', raw):
        mo, da = int(m.group(2)), int(m.group(3))
        if not (1 <= mo <= 12 and 1 <= da <= 31):
            continue
        yy = 2000 + int(m.group(1)) if m.group(1) else RY + (1 if mo < RM - 6 else 0)
        try:
            res.add(datetime.date(yy, mo, da))
        except ValueError:
            pass
    for m in re.finditer(r'(\d{1,2})\s*월\s*(\d{1,2})\s*일', raw):
        mo, da = int(m.group(1)), int(m.group(2))
        if not (1 <= mo <= 12 and 1 <= da <= 31):
            continue
        yy = RY + (1 if mo < RM - 6 else 0)
        try:
            res.add(datetime.date(yy, mo, da))
        except ValueError:
            pass
    return sorted(res)

def deadline_check(where, text, label, post=None):
    """판정 라벨과 날짜 계산이 어긋나면 실패. 기준 날짜를 찾을 수 없으면 판단하지 않는다."""
    if not label:
        return
    text = str(text or '')
    # 1) 학생회칙 제7조② 회의록 7일 이내 공시
    if re.search(r'제\s*7\s*조\s*②', text) or ('회의록' in text and '7일' in text and '이내' in text):
        meet, pub = [], []
        for m in re.finditer(r'(?:총회일|회의일|총회\s*개최일|개최일)\s*\(?\s*(?:은|는|이|:)?\s*(' + MD_TOKEN_S + r')', text):
            meet += md_dates(m.group(1))
        for pat in (r'게시일\s*\(?\s*(?:은|는|이|:)?\s*(' + MD_TOKEN_S + r')',
                    r'(' + MD_TOKEN_S + r')\s*(?:에|\.)?\s*(?:게시|공개)',
                    r'(' + MD_TOKEN_S + r')\s*(?:이|가)?\s*게시(?:돼|됨|일|한|하)?'):
            for m in re.finditer(pat, text):
                pub += md_dates(m.group(1))
        if post is not None:
            for f in (post.get('facts') or []):
                if not (isinstance(f, (list, tuple)) and len(f) > 1):
                    continue
                k = str(f[0])
                if any(x in k for x in ('총회일', '회의일', '개최일')):
                    meet += md_dates(f[1])
                if '게시' in k:
                    pub += md_dates(f[1])
            if not pub:
                try:
                    pub = [datetime.date.fromisoformat(str(post.get('at') or '')[:10])]
                except ValueError:
                    pass
        meet, pub = sorted(set(meet)), sorted(set(pub))
        if meet and pub:
            overdue, ontime = [], []
            for md in meet:
                for pd in pub:
                    d = (pd - md).days
                    (overdue if d > 7 else ontime).append((md, pd, d))
            if label == '기한 초과 의심' and ontime:
                md, pd, d = ontime[0]
                msg = (f'{where}: 기한 자동 계산 — 회의일 {md.isoformat()} → 게시일 {pd.isoformat()} ({d}일, 7일 이내)인데 '
                       f'판정이 [기한 초과 의심] — [기한 초과 의심]이 아니어야 함')
                if msg not in out:
                    out.append(msg)
            elif label != '기한 초과 의심' and overdue:
                md, pd, d = overdue[0]
                msg = (f'{where}: 기한 자동 계산 — 회의일 {md.isoformat()} → 게시일 {pd.isoformat()} ({d}일, 7일 초과)인데 '
                       f'판정이 [{label}] — [기한 초과 의심]이어야 함')
                if msg not in out:
                    out.append(msg)
    # 2) 학생회칙 제105조 선거시기(임기년도 전년 11월 중)
    if re.search(r'제\s*105\s*조', text) or '선거시기' in text:
        ed = []
        for pat in (r'(' + MD_TOKEN_S + r')\s*(?:\([월화수목금토]\))?\s*(?:에|\.)?\s*(?:치러|실시|거행|투표)',
                    r'(?:선거|투표)[^.\n]{0,20}?(?:실시|치러|거행)[^.\n]{0,10}?(' + MD_TOKEN_S + r')',
                    r'(?:선거일|투표일)\s*\(?\s*(' + MD_TOKEN_S + r')'):
            for m in re.finditer(pat, text):
                ed += md_dates(m.group(1))
        terms = [int(x) for x in re.findall(r'(20\d{2})\s*학년도', text)]
        if post is not None:
            for f in (post.get('facts') or []):
                if not (isinstance(f, (list, tuple)) and len(f) > 1):
                    continue
                k = str(f[0])
                if any(x in k for x in ('투표', '선거일', '선거')):
                    ed += md_dates(f[1])
                terms += [int(x) for x in re.findall(r'(20\d{2})\s*학년도', str(f[1]))]
        ed = sorted(set(ed))
        if ed:
            term = max(terms) if terms else max(ed).year + (1 if max(ed).month >= 7 else 0)
            limit = datetime.date(term - 1, 11, 30)
            late = [d for d in ed if d > limit]
            ontime = [d for d in ed if d <= limit]
            if label == '기한 초과 의심' and ontime:
                d = ontime[-1]
                msg = (f'{where}: 선거시기 자동 계산 — {term}학년도 선거 기준 {term - 1}년 11월, 실제 투표일 {d.isoformat()}은 '
                       f'시기 안인데 판정이 [기한 초과 의심] — [기한 초과 의심]이 아니어야 함')
                if msg not in out:
                    out.append(msg)
            elif label != '기한 초과 의심' and late:
                d = late[0]
                msg = (f'{where}: 선거시기 자동 계산 — {term}학년도 선거 기준 {term - 1}년 11월을 넘긴 실제 투표일 {d.isoformat()}인데 '
                       f'판정이 [{label}] — [기한 초과 의심]이어야 함')
                if msg not in out:
                    out.append(msg)

# 특별보고 3건: 규정 적용 항목은 판정 라벨로 시작하고, 라벨 항목은 모두 형식·2문장 이내를 지킨다.
# 보고자료 형식 사안은 판정 라벨을 규정 쟁점 표(judge)와 규정 상세(rule_detail.judge)에만 두고, deep.sec에는 옛 규정 판정 절을 두지 않는다(#10581).
for t in topics:
    short = (t.get('title') or '')[:18]
    secs, _ = deep_texts(t)
    _R0 = t.get('report') if isinstance(t.get('report'), dict) else {}
    _D0 = _R0.get('detail') if isinstance(_R0.get('detail'), dict) else {}
    if isinstance(_D0.get('ruleTable'), list) and _D0.get('ruleTable'):
        _left = 0
        for s in secs:
            for x in (s.get('p') or []) + (s.get('li') or []):
                if JUDGE_RE.match(str(x or '').strip()):
                    _left += 1
            for r in (s.get('tl') or []):
                if isinstance(r, (list, tuple)) and len(r) == 2 and JUDGE_RE.match(str(r[1] or '').strip()):
                    _left += 1
        if _left or any((s.get('t') or '') == '규정 판정' for s in secs):
            out.append(f'특별보고 {short}: deep.sec에 옛 규정 판정 절/판정 라벨 항목이 남아 있음 — 규정 상세(rule_detail)로 옮기고 지울 것')
        continue
    items = []
    for s in secs:
        for x in (s.get('p') or []) + (s.get('li') or []):
            items.append((s.get('t'), str(x)))
        for r in (s.get('tl') or []):
            if isinstance(r, (list, tuple)) and len(r) == 2:
                items.append((s.get('t'), str(r[1])))
    n_label = 0
    has_apply = False
    for sname, x in items:
        xt = x.strip()
        if JUDGE_RE.match(xt):
            n_label += 1
            lb = judge_check(f'특별보고 {short}/{sname}', xt)
            deadline_check(f'특별보고 {short}/{sname}', xt, lb)
            if '규정 적용' in xt:
                has_apply = True
        elif '규정 적용' in xt:
            out.append(f'특별보고 {short}/{sname}: 규정 적용 항목이 판정 라벨로 시작하지 않음 — "{xt[:30]}…"')
    if not has_apply:
        out.append(f'특별보고 {short}: 판정 라벨이 붙은 "규정 적용" 항목 없음')
    if n_label == 0:
        out.append(f'특별보고 {short}: 규정 판정 라벨([이상 없음]·[확인 필요]·[기한 초과 의심]) 항목 없음')

# 게시물 회칙 준수 표시: 회계·결산·의결·선거·회의록 게시물에만, 판정 라벨·확인처·요약 끝 한 줄 형식.
# 같은 사안의 게시물이 여러 개면 공식 공고 등 대표 게시물 하나에만 판정을 붙이고, 나머지 게시물은 rule_dup_of에 대표 게시물 ID를 적는다(2026-12-18).
RULE_EVIDENCE = re.compile(r'회계|결산|의결|선거|회의록|당선|투표')

def rule_row(p):
    for f in (p.get('facts') or []):
        if isinstance(f, (list, tuple)) and len(f) > 1 and str(f[0]) == '회칙 준수':
            return f
    return None

posts_by_id = {str(p.get('id')): p for p in o.get('posts', [])}
for p in o.get('posts', []):
    pid = p.get('id')
    title = str(p.get('title') or '')
    cat = p.get('cat')
    has_row = rule_row(p) is not None
    dup_of = str(p.get('rule_dup_of') or '').strip()
    dark_zone = '인사' in title and not RULE_EVIDENCE.search(title + ' ' + str(p.get('sum') or ''))
    eligible = (cat in ('회계·의결', '선거') and not dark_zone) or (cat not in ('행사', '공간·생활', '모집', '학사', '시국선언') and bool(RULE_EVIDENCE.search(title)))
    if dup_of:
        target = posts_by_id.get(dup_of)
        if target is None or dup_of == str(pid):
            out.append(f"게시물 {pid} {title[:18]}: rule_dup_of({dup_of})가 가리키는 대표 게시물이 없음")
        elif rule_row(target) is None:
            out.append(f"게시물 {pid} {title[:18]}: 같은 사안 대표 게시물 {dup_of}에 '회칙 준수' 판정이 없음")
        elif str(target.get('rule_dup_of') or '').strip():
            out.append(f"게시물 {pid} {title[:18]}: rule_dup_of가 다른 중복 게시물 {dup_of}를 가리킴 — 대표 게시물을 지정할 것")
        if has_row:
            out.append(f"게시물 {pid} {title[:18]}: 같은 사안 대표 게시물({dup_of})이 있는데 중복 게시물에도 '회칙 준수' 판정이 있음 — 대표 게시물 하나에만")
    if has_row and not eligible:
        out.append(f"게시물 {pid} {title[:18]}: 회계·결산·의결·선거·회의록 게시물이 아닌데 '회칙 준수' 표시가 있음")
    if cat in ('회계·의결', '선거') and not dark_zone and not has_row and not dup_of:
        out.append(f"게시물 {pid} {title[:18]}: '{cat}' 게시물인데 회칙상 공시 기한·절차 준수 여부(사실표 '회칙 준수') 표시 없음")
    if has_row:
        row = rule_row(p)
        w2 = f'게시물 {pid} {title[:18]}/회칙 준수'
        label = judge_check(w2, row[1])
        deadline_check(w2, row[1], label, p)
        ss = jsents(p.get('sum') or '')
        last = ss[-1] if ss else ''
        m2 = JUDGE_RE.match(last.strip())
        if not m2:
            out.append(f'{w2}: 요약 끝 한 줄이 판정 라벨로 시작하지 않음 — "{last[:30]}…"')
        elif label and m2.group(1) != label:
            out.append(f'{w2}: 사실표 판정 "{label}"과 요약 끝 한 줄 판정 "{m2.group(1)}"이 다름')
        elif m2:
            deadline_check(w2 + ' 요약', last, m2.group(1), p)

# ── 규정 판정 4항목(근거·소관·권장 대응·시급도) + 시급도 이유 검사 (2026-12-18 밤 추가) ──
# 모든 규정 판정 항목(자치 소식 '회칙 준수' 게시물 + 특별 보고 심층 분석 판정 항목)에
# 근거·소관·권장 대응(공백 포함 70자 이내)·시급도·시급도 이유(공백 포함 50자 이내)를 두고,
# 학생회칙 사안에는 지시·조치·징계 표현을 금지한다.
RD_SCHOOL = '학교 규정 → 학생팀'
RD_COUNCIL_RE = re.compile(r'^학생회칙 → [가-힣A-Za-z0-9·\s()]+ 소관, 학교는 안내만$')
RD_URGENCIES = ('즉시', '이번 주 확인', '지켜보기')
RD_RESPONSE_MAX = 70
RD_REASON_MAX = 50
RD_SCHOOL_NAMES = ('학생생활 규정', '학칙', '학생자치단체운영 규정', '학생상벌 규정', '장학금 지급 규정',
                   '계약학과 운영에 관한 규정', '인권센터 운영규정', '학생지도위원회 규정',
                   '학생지원총괄위원회 규정', '장학위원회 규정', '등록금심의위원회 규정', '위원회 설치규정')
RD_BANNED_JUDGE = ('지시', '조치', '징계', '명령', '제출 강제', '학생상벌')
RD_BANNED_RESPONSE = ('지시', '조치', '징계', '요구', '명령', '제출 강제', '학생상벌')

def rd_check(where, d, judge_text):
    if not isinstance(d, dict):
        out.append(f'{where}: 규정 판정 4항목(근거·소관·권장 대응·시급도: rule_detail) 없음')
        return
    vals = {}
    for k, lab in (('basis', '근거'), ('owner', '소관'), ('response', '권장 대응'), ('urgency', '시급도')):
        v = d.get(k)
        if not isinstance(v, str) or not v.strip():
            out.append(f'{where}: 규정 판정 "{lab}" 없음')
            v = ''
        vals[k] = v.strip()
    basis, owner, resp, urg = vals['basis'], vals['owner'], vals['response'], vals['urgency']
    if basis and not re.search(r'제\s*\d+\s*조', basis):
        out.append(f'{where}: 근거에 규정명·조문(제○조) 없음 — "{basis[:40]}"')
    if owner:
        if owner == RD_SCHOOL:
            if not any(n in basis for n in RD_SCHOOL_NAMES):
                out.append(f'{where}: 소관이 "학교 규정 → 학생팀"인데 근거에 학교 규정명 없음 — "{basis[:40]}"')
        elif RD_COUNCIL_RE.match(owner):
            if '학생회칙' not in basis:
                out.append(f'{where}: 소관이 학생회칙인데 근거에 학생회칙 없음 — "{basis[:40]}"')
        else:
            out.append(f'{where}: 소관 형식 오류("{owner[:40]}") — "학교 규정 → 학생팀" 또는 "학생회칙 → ○○ 소관, 학교는 안내만" 형식이어야 함')
    if resp:
        if '\n' in resp:
            out.append(f'{where}: 권장 대응이 여러 줄 — 한 줄로')
        if len(resp) > RD_RESPONSE_MAX:
            out.append(f'{where}: 권장 대응 {len(resp)}자(공백 포함 {RD_RESPONSE_MAX}자 이내) — "{resp[:30]}…"')
    if urg and urg not in RD_URGENCIES:
        out.append(f'{where}: 시급도 "{urg}" 값 오류 — 즉시·이번 주 확인·지켜보기 가운데 하나')
    urs = d.get('urgency_reason')
    if not isinstance(urs, str) or not urs.strip():
        out.append(f'{where}: 규정 판정 "시급도 이유"(urgency_reason) 없음')
        urs = ''
    urs = urs.strip()
    if urs:
        if '\n' in urs:
            out.append(f'{where}: 시급도 이유가 여러 줄 — 한 줄로')
        if len(urs) > RD_REASON_MAX:
            out.append(f'{where}: 시급도 이유 {len(urs)}자(공백 포함 {RD_REASON_MAX}자 이내) — "{urs[:30]}…"')
    if owner.startswith('학생회칙 →'):
        if resp and not any(k in resp for k in ('문의', '안내', '권고')):
            out.append(f'{where}: 학생회칙 사안 권장 대응은 문의·안내·권고 표현으로 — "{resp[:30]}…"')
        for b in RD_BANNED_JUDGE:
            if b in str(judge_text or ''):
                out.append(f'{where}: 학생회칙 사안 판정 설명에 금지 표현 "{b}" — 학교가 지시·조치하는 표현 금지')
        for b in RD_BANNED_RESPONSE:
            if b in resp:
                out.append(f'{where}: 학생회칙 사안 권장 대응에 금지 표현 "{b}" — 문의·안내·권고까지만')

# ── 2026-12-20 특별 보고 '규정 상세'(rule_detail) 1:1·판정 모순 검사(#10581) ──
# 보고자료 형식 사안의 '규정 상세'는 규정 쟁점 표(report.detail.ruleTable)와 1:1(같은 수·순서·제목·판정)이다.
# 칸마다: 판단 이유(reason, 390px 두 줄 이내·조문 번호 금지) → 조문 요지(articles[], 조문별 한 줄·rule_facts 대조) → 소관(owner, 한 줄)
# → '확인 필요'·'기한 초과 의심' 칸만 검토 의견(response·urgency·urgency_reason). '이상 없음' 칸에는 검토 의견·시급도·타 쟁점 확인 문구를 두지 않는다.
RD_SYNC_RULE = "특별 보고 '규정 상세'(rule_detail)는 규정 쟁점 표(ruleTable)와 1:1로 같은 수·순서·제목·판정을 쓰고, '이상 없음' 칸에는 판단 이유만 두고 검토 의견을 생략한다."
RD_REASON_LINE_MAX = 46  # 390px 두 줄 이내(라이브 실측 후 확정)
RD_OTHER_CHECK_RE = re.compile(r'(?:확인\s*필요|확인\s*전|확인하기\s*전|확인하지\s*못|미확인|여부\s*확인|확인\s*사안|확인해야)')

def rd_table_check(t, w):
    """특별 보고 '규정 상세'(rule_detail)가 규정 쟁점 표(ruleTable)와 1:1로 일치하고,
    판정(이상 없음 ↔ 확인 필요·기한 초과 의심)과 시급도·검토 의견이 모순되지 않는지 검사한다."""
    R = t.get('report') if isinstance(t.get('report'), dict) else {}
    DET = R.get('detail') if isinstance(R.get('detail'), dict) else {}
    RT = DET.get('ruleTable')
    if not isinstance(RT, list) or not RT:
        return
    rows = [r for r in RT if isinstance(r, dict)]
    RD = t.get('rule_detail')
    if not isinstance(RD, list):
        out.append(f'{w}: 규정 상세(rule_detail) 없음 — 규정 쟁점 표 {len(rows)}줄과 1:1로 같은 수·순서·제목·판정')
        return
    if len(RD) != len(rows):
        out.append(f'{w}: 규정 상세 {len(RD)}칸 ≠ 규정 쟁점 표 {len(rows)}줄 — 1:1(같은 수·순서·제목·판정)로 맞출 것')
    for i, r in enumerate(rows):
        issue = str(r.get('issue') or '').strip()
        judge = str(r.get('judge') or '').strip()
        wi = f'{w}/규정 상세 {i + 1}'
        d = RD[i] if i < len(RD) and isinstance(RD[i], dict) else None
        if d is None:
            out.append(f'{wi}: 칸 없음 — 규정 쟁점 표 {i + 1}줄 "{issue}"에 맞는 상세가 필요하다')
            continue
        di = str(d.get('issue') or '').strip()
        if not di:
            out.append(f'{wi}: 쟁점 이름(issue) 없음 — 규정 쟁점 표 {i + 1}줄 "{issue}"와 같은 제목으로')
        elif di != issue:
            out.append(f'{wi}: 쟁점 이름 불일치 — 규정 쟁점 표 {i + 1}줄 "{issue}" ≠ 규정 상세 "{di}"')
        dj = str(d.get('judge') or '').strip()
        if not dj:
            out.append(f'{wi}: 판정(judge) 없음 — 규정 쟁점 표 {i + 1}줄 판정 "{judge}"와 같게')
        elif dj != judge:
            out.append(f'{wi}: 판정 불일치 — 규정 쟁점 표 {i + 1}줄 "{judge}" ≠ 규정 상세 "{dj}"')
        reason = str(d.get('reason') or '').strip()
        if not reason:
            out.append(f'{wi}: 판단 이유(reason) 없음')
        else:
            if '\n' in reason:
                out.append(f'{wi}: 판단 이유가 여러 줄 — 한 문단으로')
            if len(reason) > RD_REASON_LINE_MAX:
                out.append(f'{wi}: 판단 이유 {len(reason)}자(390px 두 줄 이내 {RD_REASON_LINE_MAX}자 이내) — "{reason[:30]}…"')
            if re.search(r'제\s*\d+\s*조', reason):
                out.append(f'{wi}: 판단 이유에 조문 번호 — 조문은 조문 요지 목록에 한 번만 쓸 것')
            look(f'{wi} 판단 이유', reason); private(f'{wi} 판단 이유', reason); person(f'{wi} 판단 이유', reason)
        arts = d.get('articles')
        seen_refs = []
        if not isinstance(arts, list) or not arts:
            out.append(f'{wi}: 조문 요지(articles) 목록 없음 — 조문별 한 줄 목록으로')
        else:
            for k, a in enumerate(arts):
                a = str(a or '').strip()
                if not a:
                    out.append(f'{wi}: 조문 요지 {k + 1}번째 빈 줄')
                    continue
                if '\n' in a:
                    out.append(f'{wi}: 조문 요지 {k + 1}번째가 여러 줄 — 조문별 한 줄로')
                refs, rerrs = _detail_rule_refs(a)
                for e in rerrs:
                    out.append(f'{wi}: 조문 요지 {k + 1} — {e}')
                if not refs:
                    out.append(f'{wi}: 조문 요지 {k + 1}번째에 조문(제N조) 없음 — "{a[:40]}"')
                for rf in refs:
                    if rf in seen_refs:
                        out.append(f'{wi}: 조문 요지에 같은 조문이 두 번 — {rf[0]} {rf[1]}')
                    seen_refs.append(rf)
                look(f'{wi} 조문 요지', a); private(f'{wi} 조문 요지', a); person(f'{wi} 조문 요지', a)
            brefs, _ = _detail_rule_refs(str(r.get('basis') or ''))
            if brefs and set(seen_refs) != set(brefs):
                out.append(f'{wi}: 조문 요지 조문 집합이 규정 쟁점 표 {i + 1}줄 근거(조문)와 다름 — '
                           f'표 {", ".join(a + " " + b for a, b in brefs)} / 상세 {", ".join(a + " " + b for a, b in seen_refs) if seen_refs else "없음"}')
        owner = str(d.get('owner') or '').strip()
        if not owner:
            out.append(f'{wi}: 소관(owner) 없음')
        elif '\n' in owner:
            out.append(f'{wi}: 소관이 여러 줄 — 한 줄로')
        elif owner != RD_SCHOOL and not RD_COUNCIL_RE.match(owner):
            out.append(f'{wi}: 소관 형식 오류("{owner[:40]}") — "학교 규정 → 학생팀" 또는 "학생회칙 → ○○ 소관, 학교는 안내만" 형식이어야 함')
        resp = str(d.get('response') or '').strip()
        urg = str(d.get('urgency') or '').strip()
        urs = str(d.get('urgency_reason') or '').strip()
        if judge == '이상 없음':
            for k, lab in (('response', '권장 대응'), ('urgency', '시급도'), ('urgency_reason', '시급도 이유')):
                if str(d.get(k) or '').strip():
                    out.append(f'{wi}: 판정 "이상 없음" 칸에 검토 의견({lab})이 있음 — 검토 의견은 "확인 필요"·"기한 초과 의심" 칸에만')
            if RD_OTHER_CHECK_RE.search(reason):
                out.append(f'{wi}: 판정 "이상 없음" 칸 판단 이유에 다른 쟁점 확인 문구 — "{reason[:40]}"')
            for j, ot in enumerate(rows):
                if j == i or not ot:
                    continue
                otx = str(ot.get('issue') or '').strip()
                if otx and otx != issue and otx in reason:
                    out.append(f'{wi}: 판정 "이상 없음" 칸 판단 이유에 다른 쟁점("{otx}") 언급 — 해당 쟁점 칸으로 옮길 것')
        else:
            if not resp:
                out.append(f'{wi}: "{judge}" 칸에 권장 대응(response) 없음 — 검토 의견을 넣을 것')
            elif '\n' in resp:
                out.append(f'{wi}: 권장 대응이 여러 줄 — 한 줄로')
            elif len(resp) > RD_RESPONSE_MAX:
                out.append(f'{wi}: 권장 대응 {len(resp)}자(공백 포함 {RD_RESPONSE_MAX}자 이내) — "{resp[:30]}…"')
            if not urg:
                out.append(f'{wi}: "{judge}" 칸에 시급도(urgency) 없음')
            elif urg not in RD_URGENCIES:
                out.append(f'{wi}: 시급도 "{urg}" 값 오류 — 즉시·이번 주 확인·지켜보기 가운데 하나')
            if not urs:
                out.append(f'{wi}: "{judge}" 칸에 시급도 이유(urgency_reason) 없음')
            else:
                if '\n' in urs:
                    out.append(f'{wi}: 시급도 이유가 여러 줄 — 한 줄로')
                if len(urs) > RD_REASON_MAX:
                    out.append(f'{wi}: 시급도 이유 {len(urs)}자(공백 포함 {RD_REASON_MAX}자 이내) — "{urs[:30]}…"')
            if re.search(r'이상\s*없음|위반\s*없음', reason):
                out.append(f'{wi}: 판정 "{judge}" 칸 판단 이유에 "이상 없음"·"위반 없음" — 판정과 모순')
            if owner.startswith('학생회칙 →') and resp and not any(k in resp for k in ('문의', '안내', '권고')):
                out.append(f'{wi}: 학생회칙 사안 권장 대응은 문의·안내·권고 표현으로 — "{resp[:30]}…"')
        for k, lab in (('response', '권장 대응'), ('urgency_reason', '시급도 이유')):
            tx = str(d.get(k) or '').strip()
            if tx:
                look(f'{wi} {lab}', tx); private(f'{wi} {lab}', tx); person(f'{wi} {lab}', tx)

for p in o.get('posts', []):
    row = rule_row(p)
    if row is None or not JUDGE_RE.match(str(row[1] or '').strip()):
        continue
    rd_check(f"게시물 {p.get('id')} {str(p.get('title') or '')[:18]}/규정 판정", p.get('rule_detail'), row[1])

for t in topics:
    _w_t = f"특별보고 {str(t.get('title') or '')[:18]}"
    _R_t = t.get('report') if isinstance(t.get('report'), dict) else {}
    _DET_t = _R_t.get('detail') if isinstance(_R_t.get('detail'), dict) else {}
    if isinstance(_DET_t.get('ruleTable'), list) and _DET_t.get('ruleTable'):
        rd_table_check(t, _w_t)
        continue
    labeled = []
    for sec in ((t.get('deep') or {}).get('sec') or []):
        for x in (sec.get('p') or []) + (sec.get('li') or []):
            if JUDGE_RE.match(str(x or '').strip()):
                labeled.append(str(x))
        for r in (sec.get('tl') or []):
            if isinstance(r, (list, tuple)) and len(r) == 2 and JUDGE_RE.match(str(r[1] or '').strip()):
                labeled.append(str(r[1]))
    if not labeled:
        continue
    dets = t.get('rule_detail')
    if not isinstance(dets, list) or len(dets) != len(labeled):
        out.append(f"특별보고 {str(t.get('title') or '')[:18]}: 규정 판정 {len(labeled)}항목에 맞는 rule_detail 배열({len(dets) if isinstance(dets, list) else '없음'})이 아님")
        dets = dets if isinstance(dets, list) else []
    for k, x in enumerate(labeled):
        rd_check(f"특별보고 {str(t.get('title') or '')[:18]}/규정 판정 {k + 1}", dets[k] if k < len(dets) else None, x)

# 언론 보도: 같은 주소를 두 항목에 중복 등록하지 않는다.
u_owner = {}
for x in o.get('meta', {}).get('press', {}).get('items', []):
    for l in (x.get('links') or []):
        u = str(l.get('url') or '')
        if not u:
            continue
        if u in u_owner and u_owner[u] != x.get('title'):
            out.append(f'언론 보도: 같은 링크를 두 항목에 중복 등록 — {u}')
        u_owner[u] = x.get('title')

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


# ── '확인 필요' 용어 분리·'내용 불일치:' 검사 (2026-12-18 밤 14차) ──
# '확인 필요'는 규정 판정 딱지([확인 필요])에만 쓴다. 허용되는 위치는 특별 보고 verdict.judgment와
# deep.sec 판정 라벨 항목, 게시물 '회칙 준수' 사실표·요약 끝 한 줄의 맨 앞 판정 딱지 토큰뿐이다.
# 그 밖의 일반 본문·사실표·요약·메모에 '확인 필요'가 나오면 실패한다.
# 게시물 간·본문-이미지 내용 차이 메모에 '확인 필요:'를 쓰면 실패하고 '내용 불일치:'를 쓰도록 안내한다.
CN_NEED_RE = re.compile(r'확인\s*필요')
CN_COLON_RE = re.compile(r'확인\s*필요\s*[:：]')
CN_TAG_RE = re.compile(r'^\s*\[(이상 없음|확인 필요|기한 초과 의심)\]')
CN_TOPIC_RE = re.compile(
    r'^\.meta\.special\.topics\[\d+\]\.(?:verdict\.judgment|deep\.sec\[\d+\]\.(?:p\[\d+\]|li\[\d+\]|tl\[\d+\]\[1\]))$')
CN_RD_LABEL_RE = re.compile(r'^\.(?:meta\.special\.topics\[\d+\]\.rule_detail\[\d+\]|posts\[\d+\]\.rule_detail)\.label$')
CN_RD_LABEL_ONLY_RE = re.compile(r'^\s*\[?(?:이상 없음|확인 필요|기한 초과 의심)\]?\s*$')

def cn_strip(path, s):
    """규정 판정 딱지로 허용되는 맨 앞 [확인 필요] 토큰만 떼어 낸 나머지 글."""
    if CN_TOPIC_RE.match(path) and CN_TAG_RE.match(s):
        return CN_TAG_RE.sub('', s, count=1)
    if CN_RD_LABEL_RE.match(path) and CN_RD_LABEL_ONLY_RE.match(s):
        return ''
    if re.match(r'^\.meta\.special\.topics\[\d+\]\.report\.detail\.ruleTable\[\d+\]\.judge$', path) and CN_RD_LABEL_ONLY_RE.match(s):
        return ''
    if re.match(r'^\.meta\.special\.topics\[\d+\]\.rule_detail\[\d+\]\.judge$', path) and CN_RD_LABEL_ONLY_RE.match(s):
        return ''
    m = re.match(r'^\.posts\[(\d+)\]\.sum$', path)
    if m:
        p = o['posts'][int(m.group(1))]
        if rule_row(p) is not None:
            parts = jsents(s)
            if parts and CN_TAG_RE.match(parts[-1]):
                parts[-1] = CN_TAG_RE.sub('', parts[-1], count=1)
            return ' '.join(parts)
        return s
    m = re.match(r'^\.posts\[(\d+)\]\.facts\[(\d+)\]\[1\]$', path)
    if m:
        p = o['posts'][int(m.group(1))]
        fs = p.get('facts') or []
        i = int(m.group(2))
        if i < len(fs) and isinstance(fs[i], (list, tuple)) and len(fs[i]) > 1 and str(fs[i][0]) == '회칙 준수':
            return CN_TAG_RE.sub('', s, count=1)
        return s
    return s

for _path, _s in iter_data_strings(o):
    if CN_COLON_RE.search(_s):
        out.append(f'data.js {_path}: 내용 차이 메모에 "확인 필요:"가 쓰임 — "내용 불일치:"를 쓸 것')
    if CN_NEED_RE.search(cn_strip(_path, _s)):
        out.append(f'data.js {_path}: 규정 판정 딱지([확인 필요]) 밖에 "확인 필요"가 쓰임 — '
                   f'내용이 다르면 "내용 불일치:", 그 밖에는 "추가 확인"·"대조 필요" 등으로 쓸 것')


H = os.path.join(HERE, 'index.html')
if os.path.exists(H):
    # 2026-12-18 밤 10차: 화면(index.html)·스타일(styles.css)·스크립트(app.js)를 나눈 구조라 세 파일을 합쳐 검사한다.
    _parts = []
    for _fn in ('index.html', 'styles.css', 'app.js'):
        _p = os.path.join(HERE, _fn)
        if os.path.exists(_p):
            _parts.append(open(_p, encoding='utf8').read())
        else:
            out.append(f'{_fn} 없음 — index.html·styles.css·app.js 분리 파일이 모두 있어야 한다')
    h = '\n'.join(_parts)
    _idx = open(H, encoding='utf8').read()
    if '<style' in _idx or re.search(r'<script(?![^>]*\bsrc=)', _idx):
        out.append('index.html: 분리한 CSS·JS가 아직 <style>·인라인 <script>로 남아 있음')
    _robots = os.path.join(HERE, 'robots.txt')
    if not os.path.exists(_robots) or 'Disallow: /' not in open(_robots, encoding='utf8').read():
        out.append('robots.txt 없음 — 검색 엔진 크롤링 차단(User-agent: * / Disallow: /) 파일이 필요하다')
    need = [
        ('spDetail(', '보고자료 상세 4개 독립 펼침 표시 함수(spDetail)'),
        ('class="dp spx-i spx-tl"', '① 경과 독립 펼침(details.dp.spx-i.spx-tl)'),
        ('class="dp spx-i spx-rl"', '② 규정 독립 펼침(details.dp.spx-i.spx-rl)'),
        ('class="dp spx-i spx-br"', '③ 경우별 대응 독립 펼침(details.dp.spx-i.spx-br)'),
        ('class="dp spx-i spx-ref"', '④ 참고 자료(원문·출처) 독립 펼침(details.dp.spx-i.spx-ref)'),
        ('data-lbl-open="경과 접기"', "① 경과 열림 문구('경과 접기')"),
        ('data-lbl-open="규정 접기"', "② 규정 열림 문구('규정 접기')"),
        ('data-lbl-open="경우별 대응 접기"', "③ 경우별 대응 열림 문구('경우별 대응 접기')"),
        ('if(put(l[1]))', '복사문 중복 링크 제거'),
        ('collection_status', '자료 출처 계정별 수집 상태 표시'),
        ('status_change', '전일 대비 변동(status_change) 표시'),
        ('report_date', '보고서 작성일과 자료 기준일 구분'),
        ('srcTimes', '자료별 최종 확인 시각 표시'),
        ('shareUrl', '현재 화면(탭·게시물·사안) 공유 링크'),
        ('spAnchor', '특별보고 사안 직접 연결 주소'),
        ('id="lead"', '첫 화면 요약 바로가기 목록'),
        ('leadItems', '첫 화면 요약 항목 계산(특별 보고·규정 확인·새 글·오늘 일정)'),
        ('data-lk=', '첫 화면 요약 바로가기 버튼'),
        ('white-space:nowrap', '첫 화면 바로가기 항목 중간 줄바꿈 방지'),
        ('data-lbl=', '접기·펼치기 문구 동적 변경'),
        ('id="sp-rc"', '특별 보고 첫 화면 규정 확인 건수 표시'),
        ('규정 확인 필요 ${rc}건', '특별 보고 첫 화면 건수 문구(규정 확인 필요 ○건)'),
        ('기한 초과 의심', '규정 판정 라벨 자동 집계'),
        ('id="rnb"', '자치 소식 규정 확인 필요 필터 버튼'),
        ('jd-ok', '규정 판정 색 딱지(이상 없음 회색)'),
        ('jd-warn', '규정 판정 색 딱지(확인 필요 노랑)'),
        ('내용 불일치:', '게시물 내용 차이 표시(내용 불일치:)'),
        ('<b>내용 불일치</b>', '게시물 상세 내용 차이 표시(내용 불일치)'),
        ('jd-bad', '규정 판정 색 딱지(기한 초과 의심 빨강)'),
        ('ruleIssues', '보고 문안 규정 확인 집계(특별보고 사안·자치 소식 게시물 중복 합산)'),
        ('ruleFooter', '카카오톡·상세 보고 문안 끝 규정 확인 블록'),
        ('postRuleLabel', '자치 소식 게시물 규정 판정 라벨(확인 필요·기한 초과 의심)'),
        ('const rc=B.filter(ruleNeed).length', '자치 소식 버튼 숫자의 필터 연동'),
        ('const F=ruleOnly?B.filter(ruleNeed):B;', '규정 확인 필터는 자치 소식 판정 게시물만 표시'),
        ('rule_short', '규정 확인 줄 짧은 사안명 필드'),
        ('rule_point', '규정 확인 줄 문제 요지 필드'),
        ('RULE_RANK', '규정 확인 줄 정렬([기한 초과 의심] 먼저)'),
        ('→ ${it.where}', '규정 확인 줄 형식(문제 요지 → 확인할 곳)'),
        ('※ 규정 확인 필요 ${L.length}건', '보고 문안 규정 확인 머리글(※ 규정 확인 필요 ○건)'),
        ('class="rnc"', '자치 소식 버튼 숫자 표시'),
        ('규정 확인 필요 <span class="rnc">', '자치 소식 규정 확인 버튼 표기(규정 확인 필요 ○건)'),
        ('<b>${rc}</b>건</span>', '자치 소식 규정 확인 버튼 건수 표기(규정 확인 필요 ○건)'),
        ('<span class="ls">${E(x.ls)} <b>${x.n}</b>건</span>', '첫 화면 요약 휴대폰 문구 건수 표기(○건)'),
        ('규정 확인이 필요한 게시물 모아 보기', '자치 소식 규정 확인 필요 버튼 설명(title)'),
        ('id="lv-tip"', '딱지 설명 말풍선(#lv-tip)'),
        ('role="tooltip"', '딱지 설명 말풍선 역할(tooltip)'),
        ('class="rnk"', '규정 판정 버튼 켜짐 표시(✓)'),
        ('class="rnx"', '규정 판정 버튼 해제 표시(✕)'),
        ("if(ruleOnly&&!(T.length||cat!='전체'||o||n))", '규정 확인 필터 단독일 때 상태줄 숨김(규정 확인 ○건 줄 없음)'),
        ('#list.hl::before', '목록 도착 시 잠깐 강조하는 CSS 애니메이션'),
        ("behavior:swReduce()?'auto':'smooth'", '목록 맨 위로 부드럽게 이동'),
        ('<b>${x.n}</b>건', '첫 화면 요약 숫자 굵게 표시'),
        ('#lead .lk b{font-weight:700', '첫 화면 요약 숫자만 굵게'),
        ('#lead .lk .ls{display:none}', '첫 화면 요약 휴대폰 짧은 라벨·전체 라벨 분기'),
        ('lf:\'규정 확인 필요\',ls:\'규정 확인 필요\'', '첫 화면 요약 문구(규정 확인 필요 ○건)'),
        ('leadItemFull', '첫 화면 요약 전체 문구(규정 확인 필요 ○건)'),
        ('STALE_MS=14*3600*1000', '갱신 중단 경고 14시간 기준'),
        ('sprJudge', '보고자료 규정 판정 표시 함수(sprJudge)'),
        ('다음 고비', '보고자료 다음 고비 제목'),
        ('학교가 할 일', '보고자료 학교가 할 일 제목'),
        ('verdict', '특별 보고 verdict 필드'),
        ('const nextSlot=', '기준 시각 이후 다음 정기 예정 시각 계산'),
        ('LATE_MS=30*60*1000', '업데이트 지연 판정 30분 기준'),
        ('const krHm=', '12시간제 시각 도우미(krHm: 오전/오후 H:MM)'),
        ('const dayLab=', '날짜 말 도우미(dayLab: 오늘·어제·M.D.(요일))'),
        ('const refLab=', '확인 시각 라벨(refLab: 오늘 <strong>오후 ○:○○</strong>)'),
        ("const TREF_WORD={schedule:'확인',press:'확인',special:'정리',everytime:'확인'}", '탭별 말(확인·정리)'),
        ("const TDESC={schedule:'학생자치기구 공식 계정에 올라온 행사·모집·마감 일정',press:'단국대 학생자치기구·재학생 관련 언론·학내 매체·유튜브 보도',special:'학생자치 주요 사안을 인스타그램·언론·에브리타임·규정과 함께 정리한 보고',everytime:'에브리타임 자유게시판·HOT 글로 본 학생 반응과 확산 흐름'}", '네 탭 설명 문구(TDESC)'),
        ('다음 ${nextLab(ns)}', '상단 머리말 다음 예정 시각(다음 오후 ○:○○)'),
        ("확인${nx?' · '+nx:''}", '상단 머리말 확인 시각 표기(오늘 오후 ○:○○ 확인)'),
        ('class="late">업데이트 지연', '예정 시각 30분 초과 시 업데이트 지연 표시'),
        ('text-underline-offset:3px', '헤더 이용 안내 밑줄 스타일'),
        ('class="ft"', '화면 하단 푸터'),
        ('rule.dankook.ac.kr', '자료 출처 단국대 규정관리시스템 표기'),
        ('2026.12.01. 개정', '자료 출처 학생회칙 개정일 표기'),
        ('rule_detail', '규정 판정 4항목(근거·소관·권장 대응·시급도) 데이터 표시'),
        ('rjHtml', '규정 판정 4항목 표시 함수(카드 상세·심층 분석)'),
        ('권장 대응', '규정 판정 권장 대응 라벨'),
        ('시급도', '규정 판정 시급도 라벨'),
        ('urgency_reason', '규정 판정 시급도 이유 데이터 표시'),
        ('검토 의견', '권장 대응·시급도 검토 의견 표시'),
        ('noindex,nofollow', '검색 엔진 차단 메타(noindex,nofollow)'),
        ('styles.css?v=', '분리된 스타일 파일 styles.css 캐시 버스팅'),
        ('app.js?v=', '분리된 스크립트 파일 app.js 캐시 버스팅'),
        ('header.compact', '휴대폰 스크롤 시 상단 접기(header.compact) 스타일'),
        ('hdCompact', '휴대폰 스크롤 시 상단 접기·펼치기 스크립트'),
        ("['언론·유튜브',M.updated_press]", '언론 보도 갱신 시각 단일 참조(meta.updated_press)'),
        ('NotoSerifKR-v1.woff2', '명조체 고정본 WOFF2 폰트(v1)'),
        ('class="nb" aria-hidden="true"', '초기 메뉴 배지 aria-hidden="true"'),
        ("s.setAttribute('aria-hidden',n>0?'false':'true')", '배지 개수에 따른 aria-hidden 전환'),
        ('자료를 불러오지 못했습니다. 새로고침해 주세요', '자료(data.js) 로드 실패 안내 문구'),
        ('hashwasm.argon2id', 'Argon2id(hash-wasm 번들) 잠금 해제'),
        ('ENC.kdf===ET_KDF', 'et_enc kdf:argon2id 확인'),
        ('ENC&&!etKdfOK()', 'kdf가 argon2id가 아닐 때 안내 문구'),
        ('popstate', '뒤로 가기(popstate)·pushState 연동'),
        ('evTitle', '여러 날 일정 끝나는 날 "종료" 표시'),
        ('이날 진행 중', '다른 날짜 일정 기준 목록(이날 진행 중)'),
        ('ruleSourceCounts', '규정 확인 출처별 건수·중복 계산'),
        (' (0)', '기구 선택 목록 0건 표시'),
    ]
    for s, what in need:
        if s not in h:
            out.append(f'index.html: {what} 없음')
    # 2026-12-21 특별 보고 상세 4개 독립 펼침(#12664): 옛 통합 펼침 문구가 남으면 실패.
    for _oldp in ('경과·근거·규정 자세히 보기', '경과·근거·규정 접기'):
        if _oldp in h:
            out.append(f'app.js·styles.css·index.html: 옛 통합 펼침 문구 "{_oldp}"가 남아 있음 — 경과·규정·경우별 대응·참고 자료 4개 독립 펼침으로 바꿀 것')
    # 2026-12-18 밤: 업무 참고(잠금 해제 화면) 요약 중심 압축 개편을 렌더링하는지 확인한다.
    _appp = os.path.join(HERE, 'app.js')
    _app = open(_appp, encoding='utf8').read() if os.path.exists(_appp) else ''
    # 2026-12-19 02:04 사용자 지시("확산현황 위 내용들이랑 겹친다 그냥 빼자"): 관련 글 목록과 겹치는 '확산 현황'(.et-sp) 화면 표시는 뺀다(데이터 spread는 유지).
    if re.search(r'etsp|(?<!세부 )확산 현황 보기', _app):
        out.append('app.js: 옛 확산 현황 접이식(etsp · 확산 현황 보기)이 남아 있음 — 확산 현황 화면 표시는 제거')
    if 'class="et-sp"' in _app or re.search(r'(?<!세부 )확산 현황(?! 보기)', _app):
        out.append('app.js: 사안 카드 확산 현황(.et-sp · 확산 현황) 화면 표시가 남아 있음 — 관련 글 목록과 겹치므로 표시를 뺄 것')
    for _need, _why in [
        ('etSpark', '최근 7일 미니 꺾은선(spark7) 렌더링 함수'),
        ('etCumSvg', '계단형 누적 꺾은선 SVG 렌더링 함수'),
        ('etMini', '상단 사안별 미니 추이 목록 렌더링 함수'),
        ('et-ct', '그래프 제목(날짜 포함) 표시'),
        ("class=\"et-mini-list\"", '상단 사안별 미니 추이 목록(et-mini-list)'),
        ('et-mini-row', '미니 추이 한 줄 클릭 버튼(et-mini-row)'),
        ('data-et-go', '미니 추이 클릭 시 사안 카드 이동(data-et-go)'),
        ('et-spark', '최근 7일 미니 꺾은선 SVG(et-spark)'),
        ('et-cum-svg', '계단형 누적 꺾은선 SVG(et-cum-svg)'),
        ('et-card-', '사안 카드 이동용 id(et-card-...)'),
        ('spark7', '최근 7일 날짜별 새 글 수(spark7) 연동'),
        ('t.direction', '방향 표시(t.direction) 연동'),
        ('et-dir', '방향 표시 색상 클래스(et-dir)'),
        ('etChips', '사안 카드 지표 회색 칩(etChips) 렌더링 함수'),
        ('etMetric', '복사 문안용 지표 한 줄(etMetric) 함수'),
        ("class=\"et-line\"", '제목 아래 한 줄(전체·오늘·최근 7일 필터 + 모두 읽음)'),
        ('et-right', '오른쪽 버튼 묶음(et-right)'),
        ('et-range', '최근 7일 집계 범위 표시(et-range)'),
        ('모니터링 단계', '모니터링 단계 라벨(하단 기준 안내)'),
        ('data-tref="${k}"', '탭 머리말 시각 줄(.tref) 표시'),
        ('data-tdesc="${k}"', '탭 머리말 설명 줄(.tdesc) 표시'),
        ('summary_by_period', '기간별 핵심 요약(summary_by_period) 연동'),
        ("tabHead('everytime','에브리타임 동향')", '업무 참고 탭 제목(에브리타임 동향)'),
        ('핵심 요약', '핵심 요약 제목'),
        ('업무상 확인사항', '업무상 확인사항 라벨'),
        ('주요 게시글 및 세부 확산 현황', '주요 게시글 및 세부 확산 현황 접이식'),
        ('주요 게시글', '주요 게시글 라벨'),
        ('기타 동향', '기타 동향 분류(et-tag)'),
        ('현재까지 업무상 별도 확인이 필요한 주요 동향은 없습니다.', '특이사항 없음 안내 문구'),
        ('수집에 실패해', '수집 실패와 특이사항 없음 구분 문구'),
        ('et-title', '핵심 제목(et-title) 표시'),
        ('et-sit', '현재 상황·주요 내용(et-sit) 표시'),
        ('et-det', '펼쳐보기 접이식(et-det)'),
        ('etSort', '주의 이상 먼저·반응 큰 순 정렬 함수(etSort)'),
        ('etScore', '사안 정렬 점수(최고 글 공감+댓글 합계) 함수(etScore)'),
        ('etLatestMs', '사안 최신 글 시각 함수(etLatestMs)'),
        ('etHiLv', '긴급·경계·주의 상위 묶음 판별(etHiLv)'),
        ('etLikeSvg', '점검 시각별 공감 꺾은선 SVG 렌더링 함수(etLikeSvg)'),
        ('et-like-svg', '점검 시각별 공감 꺾은선 SVG(et-like-svg)'),
        ('etGraphKind', '단계·건수에 따른 그래프 선택 함수(etGraphKind)'),
        ('· 반응 큰 순', '정렬 기준 표시(· 반응 큰 순)'),
        ('정렬 기준: 주의 이상 사안을 먼저 두고', '하단 정렬 기준 안내 문장'),
        ("class=\"et-tag\"", '분류 글자 회색 표시(et-tag)'),
        ("class=\"et-chips\"", '사안 카드 지표 회색 칩 묶음'),
        ("class=\"et-chip\"", '사안 카드 지표 회색 칩'),
        ('et-up', '증가량 ▲ 빨간색 표시'),
        ('자유게시판 1~4면·HOT 수집 범위 기준', '누적 꺾은선 아래 수집 범위 기준 문구'),
        ("class=\"et-interp\"", '그래프 오른쪽 위 한 줄 해석(et-interp)'),
        ('et-judge', '사안 카드 핵심 제목 표시'),
        ("class=\"et-pk\"", '사안 카드 주요 게시글 표시'),
        ("class=\"et-cf\"", '사안 카드 업무상 확인사항 표시'),
        ("class=\"et-mr\"", '나머지 관련 글 바로 펼침 목록(et-mr · 중첩 details 없음)'),
        ('<ul class=\"et-etc-list\">', '기타 동향 카드 목록(et-etc-list)'),
        ('.slice(0,3)', '핵심 요약 최대 3줄'),
    ]:
        if _need not in _app:
            out.append(f'app.js: 업무 참고 요약 중심 개편 요소 없음 — {_why}')
    if not re.search(r'const etSort=\(a,b\)=>\{[^\n]*etHiLv[^\n]*etScore\(b\)-etScore\(a\)[^\n]*etLatestMs\(b\)-etLatestMs\(a\)', _app):
        out.append('app.js: etSort가 주의 이상 먼저 → 최고 글 공감+댓글 합계 내림차순 → 최신 글 순으로 정렬하지 않음')
    if 'const so=[...T].sort(etSort)' not in _app or 'etMini(L,so)' not in _app:
        out.append('app.js: 사안 카드 목록과 미니 추이 목록이 같은 etSort 정렬 결과(so)를 쓰지 않음')
    if re.search(r'etMini=[^\n]*\.sort\(', _app) or re.search(r'const L=so\.filter\([^\n]*\.sort\(', _app):
        out.append('app.js: 사안 카드 목록이나 미니 추이 목록이 자체 정렬을 함 — 같은 정렬 결과(so)를 그대로 쓸 것')
    if not re.search(r"const etGraphKind=t=>\{[^\n]*etHiLv\(lv\)", _app) or 'etGraphBlock(t,ci,hm)' not in _app:
        out.append('app.js: 사안 카드 그래프가 단계·건수 기준(etGraphKind → etGraphBlock)으로 선택되지 않음')
    if 'etsp-g' in _app or 'et-bars' in _app:
        out.append('app.js: 옛 확산 현황 지표 그리드(etsp-g) 또는 옛 막대(et-bars)가 남아 있음')
    for _oldm in ('etBars', 'etReact', 'class=\"et-plot', 'class=\"et-axis', 'et-trigmark', 'et-trigline', 'et-bw', '.et-react', 'class=\"et-rw'):
        if _oldm in _app:
            out.append(f'app.js: 옛 막대그래프·반응 변화 블록("{_oldm}")이 남아 있음 — 미니 추이·계단형 누적 꺾은선으로 교체할 것')
    # 2026-12-19 9대 개편: 옛 명칭이 화면·안내에 남지 않았는지 확인한다.
    for _old in ('학내 여론 및 주요 이슈', '주요 동향 요약', '교내 커뮤니티 주요 동향', '커뮤니티 동향', '교내 커뮤니티', '확인할 것', '대표 글', '기타 여론'):
        if _old in _app:
            out.append(f'app.js: 옛 명칭 "{_old}"이 남아 있음 — 새 명칭으로 통일할 것')
        if _old in h:
            out.append(f'index.html: 옛 명칭 "{_old}"이 남아 있음 — 새 명칭으로 통일할 것')
    # 2026-12-20 이용 안내(#about) 공개판·업무용 안내 분리 검사:
    # 잠긴 상태의 #about과 공개 렌더(app.js about-public 구간)에는 금지 단어가 없어야 하고,
    # 업무용 안내의 제목·본문·표·시각은 staff_enc 페이로드(STAFF_PAYLOAD['about'])에만 둔다.
    _AB_BAN = ('특별 보고', '특별보고', '업무 참고', '업무참고', '에브리타임', '평시', '관심', '주의', '긴급',
               '검토 의견', '검토의견', '규정 판정', '규정판정', '비밀번호', '업무용', '단계')
    _AB_OLD_STORY = ('스토리는 포함하지', '24시간 뒤 사라지는 스토리', '스토리, 학생 개인 계정은 포함하지', '스토리, 개인 계정은 포함하지',
                     '24시간 뒤 사라지므로', '카드에 남은 시간을 표시하고', '만료되면 원문 링크 없이 요약만')
    _AB_STORY_NEED = (
        ('스토리와 하이라이트', '스토리·하이라이트 안내(주요 13개 공식 계정)'),
        ('주요 13개 공식 계정', '스토리 확인 대상(주요 13개 공식 계정)'),
        ('공지성 내용에 한해', '공지성 내용에 한해 요약 안내'),
        ('원문 문구와 사진은 옮기지 않고', '원문 문구·사진 미전송 안내'),
        ('요약·게시 시각·계정만', '요약·게시 시각·계정만 표시 안내'),
        ('스토리는 게시 후 24시간 동안만 자치 소식에 보이고', '스토리 24시간 동안만 자치 소식 표시 안내'),
        ('이후에는 사라집니다', '스토리 만료 뒤 사라짐 안내'),
        ('비공개 계정과 학생 개인 계정은 포함하지 않습니다', '비공개·학생 개인 계정 제외 안내'),
    )
    _ab_a = _idx.find('<dialog id="about"')
    _ab_b = _idx.find('</dialog>', _ab_a) if _ab_a >= 0 else -1
    _abm = _idx[_ab_a:_ab_b] if _ab_a >= 0 and _ab_b > _ab_a else ''
    if not _abm:
        out.append('index.html: 이용 안내(#about) 대화상자 없음')
    else:
        for _bw in _AB_BAN:
            if _bw in _abm:
                out.append(f'index.html: 이용 안내(#about) 공개판에 금지 단어 "{_bw}"가 들어 있음 — 업무용 안내는 staff_enc 안 STAFF.about으로 옮길 것')
        for _need, _why in (
            ('어떤 내용을 모으나요?', '이용 안내 "어떤 내용을 모으나요?" 항목'),
            ('<summary>업데이트 시간표</summary>', '이용 안내 "업데이트 시간표" 항목'),
            ('출처별 기본 주기', '이용 안내 출처별 기본 주기 표 제목'),
            ('언론 보도는 어떤 기준으로 싣나요?', '이용 안내 언론 보도 기준 항목'),
            ('내용은 정확한가요?', '이용 안내 내용 정확성 안내 항목'),
            ('자료 출처', '이용 안내 자료 출처 항목'),
            ('단국대학교 죽전캠퍼스 학생자치 공식 소식·일정과 외부 언론 보도를 한곳에 모아 정리한 학생팀 브리핑', '이용 안내 소개 문장'),
        ):
            if _need not in _abm:
                out.append(f'index.html: {_why} 없음 — {_need}')
        if _abm.count('<table') != 2:
            out.append(f'index.html: 이용 안내 공개판 표가 2개가 아님({_abm.count("<table")}개) — 출처별 기본 주기, 방학 시간표')
        if _abm.count('<table class="abt abt-nw">') != 1:
            out.append('index.html: 이용 안내 방학 시간표 표(table.abt-nw)가 1개가 아님')
        _abt1 = re.search(r'<table class="abt"><thead>.*?</thead><tbody>(.*?)</tbody></table>', _abm)
        _abt1rows = [x.strip() for x in re.findall(r'<tr><th>([^<]+)', _abt1.group(1))] if _abt1 else []
        if _abt1rows != ['자치 소식 · 일정', '언론 보도']:
            out.append('index.html: 이용 안내 공개 출처 표 행이 자치 소식·일정(인스타그램)·언론 보도 2개가 아님 — ' + ', '.join(_abt1rows or ['없음']))
        for _pubneed, _pubwhy in (('주요 13개 계정', '저녁 주요 13개 계정 중심 확인'), ('23:30', '심야 23:30 주요 현안 추가 확인'),
                                  ('오늘 오후', '머리말·탭 제목 옆 확인 시각 표기(오늘 오후 ○:○○ 확인)'), ('다음 오후', '다음 예정 시각 표기(다음 오후 ○:○○)'), ('업데이트 지연', '30분 초과 시 업데이트 지연 표시'),
                                  ('한국 시간(KST)', '한국 시간(KST) 자동 갱신 시작 시각 안내'),
                                  ('09:10 · 16:40 · 22:40', '방학 평일 시간표(09:10·16:40·22:40)')):
            if _pubneed not in _abm:
                out.append(f'index.html: 이용 안내 공개판에 {_pubwhy} 없음 — {_pubneed}')
        for _gone in ('규정 자료', '어떤 기준으로 작성하나요'):
            if _gone in _abm:
                out.append(f'index.html: 이용 안내 공개판에 "{_gone}"가 남아 있음 — 업무용 안내(staff_enc)로 옮길 것')
        # 2026-12-20 스토리·하이라이트 시험 운영: 옛 "스토리는 포함하지" 문구가 남지 않고 새 안내 3가지가 있어야 한다.
        for _oldst in _AB_OLD_STORY:
            if _oldst in _abm:
                out.append(f'index.html: 이용 안내 공개판에 옛 스토리 제외 문구 "{_oldst}"가 남아 있음 — 스토리·하이라이트 시험 운영에 맞게 고칠 것')
        for _stneed, _stwhy in _AB_STORY_NEED:
            if _stneed not in _abm:
                out.append(f'index.html: 이용 안내 공개판에 {_stwhy} 없음 — {_stneed}')
    _abps = _app.find('/* about-public:start */')
    _abpe = _app.find('/* about-public:end */')
    _abapp = _app[_abps:_abpe] if _abps >= 0 and _abpe > _abps else ''
    if not _abapp:
        out.append('app.js: 공개 이용 안내 렌더 구간(about-public) 표시 없음')
    else:
        for _bw in _AB_BAN:
            if _bw in _abapp:
                out.append(f'app.js: 공개 이용 안내 렌더 구간에 금지 단어 "{_bw}"가 있음 — staff_enc 안 데이터로만 표시할 것')
        for _oldst in _AB_OLD_STORY:
            if _oldst in _abapp:
                out.append(f'app.js: 공개 이용 안내 렌더 구간에 옛 스토리 제외 문구 "{_oldst}"가 남아 있음 — 스토리·하이라이트 시험 운영에 맞게 고칠 것')
        for _stneed, _stwhy in _AB_STORY_NEED:
            if _stneed not in _abapp:
                out.append(f'app.js: 공개 이용 안내 렌더 구간에 {_stwhy} 없음 — {_stneed}')
    if '업무용 안내' in _idx or '업무용 안내' in _app:
        out.append('index.html·app.js: "업무용 안내" 제목이 평문에 있음 — STAFF.about.title로 staff_enc 안에만 둘 것')
    if 'about' in o_pub or 'about' in (o_pub.get('meta') or {}) or 'about' in o:
        out.append('data.js 평문: about 데이터가 공개 영역에 있음 — 업무용 안내는 staff_enc 안 STAFF_PAYLOAD[about]으로만 둘 것')
    if '모니터링 단계' not in _app:
        out.append('app.js: "모니터링 단계" 라벨 없음')
    # 8~12번 그래프·표시 규칙(styles.css)
    _cssp = os.path.join(HERE, 'styles.css')
    _css = open(_cssp, encoding='utf8').read() if os.path.exists(_cssp) else ''
    if '규정 판정' in _app or '규정 판정' in _idx or '규정 판정' in _css:
        out.append('화면 문구에 "규정 판정"이 남아 있음 — "규정 확인 필요"로 통일할 것')
    # 2026-12-19 15:2x: 집계 문구는 "규정 확인 필요 ○건" 하나로 통일한다(옛 "규정 확인 ○건" 금지).
    for _oldrx, _why in [
        (r'id="sp-rc">\s*규정 확인 (?!필요)', '특별 보고 머리'),
        (r'※ 규정 확인 (?!필요)', '카카오톡·상세 보고 문구'),
        (r'규정 확인 <span class="rnc">', '자치 소식 필터 버튼'),
        (r"lf:'규정 확인',", '첫 화면 바로가기'),
        (r'규정 확인 [0-9]+건', '화면 문구'),
    ]:
        if re.search(_oldrx, h):
            out.append(f'화면 문구에 옛 표기 "규정 확인 ○건"가 남아 있음({_why}) — "규정 확인 필요 ○건"으로 통일할 것')
    # 2026-12-19 15:2x: 단계·상태 딱지 말풍선(버튼·aria-expanded·Escape·바깥 클릭 닫기·360px 위치 보정)과 잠금 보호 검사
    for _need, _why in [
        ('const TIP_STAGE=', '단계 딱지 설명 정의(TIP_STAGE: 평시·관심·주의·긴급)'),
        ('const TIP_STAGE_IV=', '단계별 확인 주기 문구(TIP_STAGE_IV)'),
        ('const TIP_STAT=', '상태 딱지 설명 정의(TIP_STAT: 추가 동향·변동 없음·종결·신규)'),
        ('const tipBtn=', '딱지 버튼 렌더러(tipBtn)'),
        ('class="lv ${cls} lvtip" aria-expanded="false" aria-controls="lv-tip" data-tip="${E(tip)}"', '딱지 버튼(type=button·aria-expanded·aria-controls·data-tip)'),
        ("b.setAttribute('aria-expanded','true')", '딱지 열림 시 aria-expanded=true'),
        ("tipOn.setAttribute('aria-expanded','false')", '딱지 닫힘 시 aria-expanded=false'),
        ("e.key==='Escape'&&tipOn", 'Escape 키로 말풍선 닫기'),
        ("e.target.closest('.lvtip')", '딱지 클릭 처리(같은 딱지 다시 누르면 닫기)'),
        ("e.target.closest('#lv-tip')", '바깥 클릭 시 말풍선 닫기(말풍선 안 클릭 제외)'),
        ("b.setAttribute('aria-describedby','lv-tip')", '열린 딱지와 말풍선 연결(aria-describedby)'),
        ("tipOn.focus()", 'Escape로 닫을 때 딱지로 초점 복귀'),
        ('Math.min(innerWidth-m-w,Math.round(cx-w/2))', '360px 화면에서 말풍선이 화면 밖으로 잘리지 않게 가로 위치 보정'),
        ('Math.max(m,innerHeight-m-h)', '말풍선 세로 위치 보정'),
        ("if(k==='feed'||!t||!t.ref)return '';", '자치 소식 .tref는 비움'),
        ("return `${rf} ${TREF_WORD[k]||''}${nx?' · '+nx:''}${rl}`};", '탭 시각 줄 형식(오늘 오후 ○:○○ 확인·정리 · 다음 ○:○○ · 지연 · 규정 확인 필요 ○건)'),
        ("const rl=k==='special'&&spRuleNeedN()>0?' · '+spRuleTxt():'';", '특별 보고 시각 줄 끝 규정 확인 필요 ○건 링크(0건이면 0건 표시를 그리지 않음)'),
        ("const tabHead=(k,title,right='')=>", '네 탭 3줄 머리말 렌더러(tabHead)'),
        ('${stgBadgeHtml(lv,TIP_STAGE_IV[lv],t.stage_reason)}', '업무 참고 사안 카드 단계 딱지 말풍선'),
        ('<li class="et-mini-li">${stgBadgeHtml(lv,TIP_STAGE_IV[lv],t.stage_reason)}', '업무 참고 미니 추이 단계 딱지 말풍선(중첩 버튼 없이 분리)'),
    ]:
        if _need not in _app:
            out.append(f'app.js: {_why} 없음 — {_need}')
    if 'tipBtn(c,spStatLabel(t),TIP_STAT[s])' not in _app:
        out.append('app.js: 특별 보고 상태 딱지(spBadge)가 말풍선 버튼(tipBtn)과 공식 변동 문구(spStatLabel)를 쓰지 않음')
    if 'tsubHtml' in _app or 'data-tsub' in _app or 'data-tsub' in _idx or '.tsub' in _css:
        out.append('app.js·index.html·styles.css: 옛 단계 설명 줄(.tsub·tsubHtml)이 남아 있음 — 탭 제목 주변 단계 딱지·설명 줄은 삭제(#11788)')
    if "if(t.level==='평시')return '';const tail=t.usage_saver?' (사용량 절약)':'';return `${t.reason?t.reason+' · ':''}${t.iv}${tail}`};" in _app:
        out.append('app.js: 공개 탭 설명 줄에 옛 점검 간격 꼬리(· 정기 갱신 때마다 확인)가 남아 있음 — 시간 줄과 겹치므로 삭제')
    if not re.search(r'\.lv-tip\{[^}]*max-width:min\(300px,calc\(100vw - 16px\)\)[^}]*font-size:var\(--fs-meta\)[^}]*line-height:1\.55', _css):
        out.append('styles.css: 딱지 설명 말풍선(.lv-tip: max-width calc(100vw - 16px)·--fs-meta 12.5px·line-height 1.55) 스타일 없음')
    if not re.search(r'\.lv-tip\.below::after\{[^}]*top:-5px', _css):
        out.append('styles.css: 말풍선이 위쪽에 자리가 없을 때 아래로 뒤집는 화살표(.lv-tip.below::after) 스타일 없음')
    if not re.search(r'button\.lv\.lvtip\{[^}]*appearance:none', _css):
        out.append('styles.css: 딱지 버튼 기본 모양 제거(button.lv.lvtip appearance:none) 없음')
    if '#v-everytime .et-mini-list li.et-mini-li{' not in _css or not re.search(r'#v-everytime \.et-mini-row\{[^}]*grid-template-columns:minmax\(0,1fr\) 96px auto', _css):
        out.append('styles.css: 미니 추이 한 줄(.et-mini-li·.et-mini-row)이 단계 딱지 버튼과 겹치지 않는 격자(딱지 + 이름·미니선·방향)가 아님')
    # ── 2026-12-19: 규정 확인 상자 '검토 의견' 두 칸 구조 검사 ──
    # 위 칸(근거·소관, #fafbfc) / 점선 구분선 한가운데 '검토 의견' 라벨 / 아래 칸(권장 대응·시급도, #fff).
    # 노란 '검토 의견' 딱지와 상자 밑 각주 문장은 없앤다. 게시물 상세 모달과 특별 보고 모두 같은 rjHtml을 쓴다.
    for _need, _why in [
        ('<dl class="rj rj-t">', '규정 확인 상자 위 칸(rj-t: 근거·소관)'),
        ('<div class="rj-div"><span class="rj-h">검토 의견</span></div>', '점선 한가운데 검토 의견 라벨(rj-div·rj-h)'),
        ('<p class="rj-s">확인 결과에 따라 달라질 수 있음</p>', '검토 의견 부제 문구(rj-s)'),
        ('<dl class="rj rj-o">', '규정 확인 상자 아래 칸(rj-o: 권장 대응·시급도)'),
        ('${rjHtml(p.rule_detail)}', '게시물 상세 모달의 규정 확인 상자'),
        ('return rjHtml(d)', '특별 보고 심층 분석의 규정 확인 상자'),
    ]:
        if _need not in _app:
            out.append(f'app.js: 규정 확인 상자 새 구조 없음 — {_why}')
    if 'class="rv"' in _app or 'class="rv"' in _idx or re.search(r'\.rv\b', _css):
        out.append('app.js·styles.css: 노란 검토 의견 딱지(.rv)가 남아 있음 — 점선 구분선의 검토 의견 라벨(.rj-h)로 바꿀 것')
    if '권장 대응과 시급도는 검토 의견이며' in _app or '권장 대응과 시급도는 검토 의견이며' in _idx or '권장 대응과 시급도는 검토 의견이며' in _css:
        out.append('app.js·index.html: 규정 확인 상자 밑 각주("권장 대응과 시급도는 검토 의견이며, 확인 결과에 따라 달라질 수 있습니다.")가 남아 있음 — 삭제할 것')
    for _rx, _why in [
        (r'\.rjw\{[^}]*border:1px solid var\(--line\)[^}]*background:#fff', '규정 확인 상자 바깥 테두리·흰 바탕(.rjw)'),
        (r'\.rj-t\{[^}]*background:#fafbfc', '위 칸 연회색 배경(.rj-t #fafbfc)'),
        (r'\.rj-o\{[^}]*background:#fff', '아래 칸 흰 배경(.rj-o #fff)'),
        (r'\.rj-div\{[^}]*border-top:1px dashed', '두 칸 사이 점선 구분선(.rj-div)'),
        (r'\.rj-h\{[^}]*font-size:var\(--fs-badge\)[^}]*font-weight:600[^}]*color:#6a7180[^}]*background:#fff[^}]*border:1px solid #dfe2e8[^}]*border-radius:', '검토 의견 라벨(.rj-h: 12px·600·#6a7180·#fff·#dfe2e8·둥근 모서리)'),
        (r'\.rj-s\{[^}]*text-align:center[^}]*font-size:var\(--fs-badge\)[^}]*color:#8a909c', '검토 의견 부제(.rj-s: 가운데 정렬·12px·#8a909c)'),
    ]:
        if not re.search(_rx, _css):
            out.append(f'styles.css: {_why} 스타일 없음')
    if not re.search(r'#v-everytime \.etx\{[^}]*background:#f5f6f8', _css):
        out.append('styles.css: 핵심 요약(.etx)이 연한 회색 상자(#f5f6f8)가 아님')
    _exms = list(re.finditer(r'#v-everytime \.etx\{([^}]*)\}', _css))
    _exm = _exms[-1] if _exms else None
    if not _exm:
        out.append('styles.css: 핵심 요약(.etx) 규칙 없음')
    else:
        _mt = re.search(r'margin-top:\s*([0-9.]+)px', _exm.group(1))
        _pt = re.search(r'padding:\s*([0-9.]+)px', _exm.group(1))
        # 2026-12-19 사용자 제공 통일 CSS 블록: margin-top:14px, padding:16px 16px 14px
        if not _mt or not _pt or float(_mt.group(1)) != 14 or float(_pt.group(1)) != 16:
            out.append('styles.css: 핵심 요약(.etx) 최종 통일 규칙(margin-top:14px, padding:16px 16px 14px)이 아님')
    if '/* ── 업무 참고' not in _css:
        out.append('styles.css: 업무 참고 통합 규칙 블록 헤더 없음')
    if '업무 참고를 다른 탭 규칙으로 통일 (2026-12-19)' in _css:
        out.append('styles.css: 맨 끝 et-unify 덮어쓰기 블록이 남아 있음 — 원래 #v-everytime 규칙에 병합할 것')
    _sec_css = _css[_css.find('/* ── 업무 참고'):] if '/* ── 업무 참고' in _css else ''
    _top_css = re.sub(r'@media[^{]*\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}', '', _sec_css)
    _sel_seen = set(); _sel_dups = []
    for _m in re.finditer(r'(?m)^([^\n@/][^{]*)\{', _top_css):
        _sl = _m.group(1).strip()
        if not _sl: continue
        if _sl in _sel_seen: _sel_dups.append(_sl)
        _sel_seen.add(_sl)
    if _sel_dups:
        out.append('styles.css: 업무 참고 최상위 규칙에 중복 선택자가 남아 있음 — ' + ', '.join(_sel_dups[:5]))
    if not re.search(r'\.et-fl button\[aria-pressed=true\]\{[^}]*border-bottom-color:var\(--ink\)', _css):
        out.append('styles.css: 업무 참고 기간 필터 활성 밑줄 스타일(병합본) 없음')
    if '#v-everytime .et-crit' not in _css:
        out.append('styles.css: 업무 참고 하단 모니터링 단계 기준(.et-crit) 스타일 없음')
    if '#v-everytime .et-fl button[aria-pressed=true]{color:var(--ink);font-weight:700;border-bottom-color:var(--ink)}' not in _css:
        out.append('styles.css: 업무 참고 기간 필터 활성 밑줄 스타일(et-unify) 없음')
    # 2026-12-19: et-unify 병합으로 핵심 요약(.etx)은 모든 폭에서 padding 16px·margin-top 14px 하나로 통일(위 최종 규칙 검사로 갈음).
    for _sel, _why in (('#v-everytime .et-right', '오른쪽 버튼 묶음'), ('#v-everytime .et-title', '핵심 제목'),
                       ('#v-everytime .et-sit', '현재 상황'), ('#v-everytime .et-det', '펼쳐보기 접이식'),
                       ('#v-everytime .et-none', '특이사항 없음 안내'), ('#v-everytime .etx-s', '핵심 요약 범위 표시')):
        if _sel not in _css:
            out.append(f'styles.css: {_why} 스타일({_sel}) 없음')
    for _oldc in ('et-plot', 'et-axis', 'et-trigmark', 'et-trigline', 'et-bw', '.et-react', '.et-rw', '.et-b{', '.et-b i', '.et-max'):
        if _oldc in _css:
            out.append(f'styles.css: 옛 막대그래프·반응 변화 스타일("{_oldc}")이 남아 있음 — 제거할 것')
    if not re.search(r'#v-everytime \.et-cum-svg\{[^}]*height:\s*130px', _css):
        out.append('styles.css: 계단형 누적 꺾은선(.et-cum-svg) 높이 130px 없음')
    if not re.search(r'#v-everytime \.et-mini-list\{', _css) or not re.search(r'#v-everytime \.et-mini-row\{', _css):
        out.append('styles.css: 상단 사안별 미니 추이 목록(.et-mini-list·.et-mini-row) 스타일 없음')
    if not re.search(r'#v-everytime \.et-spark\{[^}]*width:\s*96px[^}]*height:\s*22px', _css):
        out.append('styles.css: 미니 꺾은선(.et-spark) 폭 96px·높이 22px 지정 없음')
    for _dc, _col in (('up', '#b45309'), ('flat', 'var(--mute)'), ('down', '#1f6b60')):
        if not re.search(r'#v-everytime \.et-dir\.' + _dc + r'\{[^}]*color:' + re.escape(_col), _css):
            out.append(f'styles.css: 방향 표시(.et-dir.{_dc}) 색 {_col} 없음 — 단계 색과 다른 색')
    if not re.search(r"ET_SPARK_C=\{[^}]*up:'#b45309'[^}]*down:'#1f6b60'[^}]*flat:'#8a909b'", _app):
        out.append('app.js: 미니 꺾은선 방향별 색 매핑(확산·재점화 #b45309 · 진정 #1f6b60 · 유지·잠잠 #8a909b) 없음 — 단계 색과 분리')
    _sparkfn = _app[_app.find('const etSpark='):_app.find('const etSpark=') + 1200] if 'const etSpark=' in _app else ''
    if 'etDirCls(' not in _sparkfn or 'stroke="${col}"' not in _sparkfn or 'fill="${col}"' not in _sparkfn:
        out.append('app.js: 미니 꺾은선(etSpark) 선·끝점 색이 방향(direction)에 따라 바뀌지 않음')
    if '#1d458f' in _sparkfn:
        out.append('app.js: 미니 꺾은선(etSpark)에 고정 남색(#1d458f)이 남아 있음 — 방향별 색을 쓸 것')
    if not re.search(r'#v-everytime \.et-cum \.et-cum-end\{[^}]*fill:var\(--blue\)', _css):
        out.append('styles.css: 누적선 끝점 라벨(.et-cum-end) var(--blue) 없음')
    if '#v-everytime .et-cum .et-cum-trig' in _css:
        out.append('styles.css: 옛 그래프 계기 글자(.et-cum-trig)가 남아 있음 — 알약 이름표(.et-trig)를 쓸 것')
    if not re.search(r'#v-everytime \.et-trig\{[^}]*position:absolute[^}]*top:2px[^}]*height:22px[^}]*padding:0 8px[^}]*border:1px solid #e9b4ad[^}]*border-radius:999px[^}]*background:#fdf1ef[^}]*color:#b42a20[^}]*font-size:11px[^}]*font-weight:600', _css):
        out.append('styles.css: 계기 알약 이름표(.et-trig: absolute·top 2px·22px·좌우 8px·1px solid #e9b4ad·999px·#fdf1ef·#b42a20·11px·600) 스타일 없음')
    if not re.search(r'#v-everytime \.et-trig-notes\{[^}]*list-style:none', _css):
        out.append('styles.css: 계기 전체 문장 목록(.et-trig-notes) 스타일 없음')
    if not re.search(r'#v-everytime \.et-trig-note\{[^}]*font-size:var\(--fs-badge\)[^}]*color:var\(--mute\)', _css):
        out.append('styles.css: 계기 전체 문장 아래 줄(.et-trig-note: 12px·회색) 스타일 없음')
    if not re.search(r'#v-everytime \.et-cum-svg\{[^}]*height:\s*130px', _css):
        out.append('styles.css: 계단형 누적 꺾은선(.et-cum-svg) 기본 높이 130px 없음')
    _tpf = _app[_app.find('const etTrigParts='):_app.find('const etTrigParts=') + 1600] if 'const etTrigParts=' in _app else ''
    if not _tpf:
        out.append('app.js: 계기 알약 이름표(etTrigParts) 없음')
    else:
        if '▼' in _tpf:
            out.append('app.js: 계기 알약 이름표(etTrigParts)에 ▼ 기호가 있음 — 쓰지 말 것')
        if 'stroke-dasharray="3 3"' not in _tpf or 'ET_TRIG_TOP' not in _tpf or 'ET_TRIG_GAP' not in _tpf:
            out.append('app.js: 계기 점선(각 알약 아래 끝 ET_TRIG_TOP+행 간격에서 그래프 바닥까지) 렌더링 없음')
        if 'et-trig-note' not in _tpf or 'et-trig-notes' not in _tpf:
            out.append('app.js: 좁은 화면 축약 시 전체 문장 목록(et-trig-note·et-trig-notes) 처리 없음')
        if 'right:${(W-tx).toFixed(1)}px' not in _tpf or 'left:${tx.toFixed(1)}px' not in _tpf:
            out.append('app.js: 계기 알약 62% 우측 기준 정렬(왼쪽 끝/오른쪽 끝 맞춤) 없음')
        if 'data-row="${row}"' not in _tpf or 'top:${top}px' not in _tpf:
            out.append('app.js: 계기 이름표 2줄 배치(첫째 윗줄·둘째 아랫줄, data-row·top) 없음')
    if 'const etTrigKey=' not in _app or 'const etNormTrig=' not in _app or 'const etTrigs=' not in _app:
        out.append('app.js: 계기 triggers 배열·폴백(trigger 1개)·핵심 낱말 축약(etTrigKey·etNormTrig·etTrigs) 없음')
    else:
        if 'Array.isArray(t.triggers)' not in _app or 't.trigger' not in _app:
            out.append('app.js: 계기 triggers(최대 2개)와 기존 trigger 폴백이 함께 지원되지 않음')
        if 'ET_TRIG_MAX=2' not in _app or '.slice(0,ET_TRIG_MAX)' not in _app:
            out.append('app.js: 계기 최대 2개(ET_TRIG_MAX=2) 제한 없음')
        if 'a.sort((x,y)=>x.ms-y.ms)' not in _app:
            out.append('app.js: 계기 시간순 정렬(첫째 윗줄·둘째 아랫줄) 없음')
    if _app.count('etTrigParts(trigs,') < 2:
        out.append('app.js: 누적·공감 그래프 둘 다에 계기 알약(etTrigParts)이 적용되지 않음')
    if _app.count('etTrigs(t,') < 2:
        out.append('app.js: 누적·공감 그래프 둘 다에 triggers 정렬(etTrigs)이 적용되지 않음')
    if _app.count('trigs.length>=2?ET_TRIG_GAP:0') < 2:
        out.append('app.js: 계기 2개일 때만 이름표 줄 2칸(높이 +24px)으로 늘리는 분기 없음')
    if _app.count('H=130+sh') < 2 or _app.count('y0=40+sh,y1=104+sh') < 2:
        out.append('app.js: 그래프 본체 크기는 그대로 두고 위쪽 이름표 줄 높이만 늘리는 계산(130+sh·y0/y1+sh) 없음')
    if 'etGraphMetrics' not in _app or 'etDrawGraph' not in _app:
        out.append('app.js: 계기 알약·끝 값 겹침 검사(etGraphMetrics·etDrawGraph) 없음')
    _drw = _app[_app.find('const etDrawGraph='):_app.find('const etDrawGraph=') + 1600] if 'const etDrawGraph=' in _app else ''
    if 'innerWidth<500' not in _drw:
        out.append('app.js: 좁은 화면(폭 500px 미만) 계기 이름표 축약 분기(innerWidth<500) 없음')
    if 'et-end-low' not in _app or 'el.dataset.endlow' not in _drw:
        out.append('app.js: 끝 값 표시 겹침 시 점 아래로 내림(et-end-low·endlow) 없음')
    if not re.search(r'#v-everytime \.et-cum text\{[^}]*font-size:var\(--fs-meta\)', _css):
        out.append('styles.css: 그래프 글자 크기(--fs-meta) 없음')
    if 'Array.isArray(t.situation)' not in _app:
        out.append('app.js: situation 항목 목록(확인된 사실·미확인 사항·커뮤니티 주장) 렌더링 없음')
    if 'x.post_id' not in _app or 'et-sit-link' not in _app:
        out.append('app.js: situation 항목의 공식 자료 링크(post_id → 자치 소식 게시물 열기, .et-sit-link) 렌더링 없음')
    if '#v-everytime .et-sit dd a.et-sit-link' not in _css:
        out.append('styles.css: 공식 자료 링크(.et-sit-link) 스타일 없음')
    # 2026-12-19 02:49 지시: 제목 아래 gist 문단 제거, 카드 순서 top → 제목 → sit → 그래프 → 업무상 확인사항 → 관련 글(et-d7)
    if 'et-gist' in _app or 'et-gist' in _css:
        out.append('app.js/styles.css: 게시글 간추린 내용(.et-gist)이 남아 있음 — 제목 아래 문단 제거')
    # 2026-12-25 업무 참고 카드 정돈: 머리 → 3줄 요약 → 업무상 확인사항 → 확인된 사실 → 날짜별 글 흐름 → 수집 범위·관련 글 한 줄
    if '${top}${ttl}${b3}${cfB}${ftB}${sit}${flow}${f7}' not in _app:
        out.append('app.js: 사안 카드 순서(머리 → 제목 → 3줄 요약 → 업무상 확인사항 → 확인된 사실 → 날짜별 글 흐름 → 관련 글 et-d7)가 아님')
    for _need, _why in [
        ('class="et-b3"', '3줄 요약 상자(et-b3)'),
        ('facts_list', '확인된 사실 목록(facts_list) 연동'),
        ('daily_flow', '날짜별 글 흐름(daily_flow) 연동'),
        ('<p class="et-lab">확인된 사실</p>', '확인된 사실 소제목 한 번'),
        ('이전 사실 ${ftRest.length}건 더 보기', '이전 사실 ○건 더 보기 접기'),
        ('이전 날짜 ${dfRest.length}일 더 보기', '이전 날짜 ○일 더 보기 접기'),
        ('class="et-fact-ok"', '기준 충족 시점 초록 굵게 표시'),
        ('자유게시판 1~4면·HOT 수집 범위 기준', '수집 범위 문구'),
    ]:
        if _need not in _app:
            out.append(f'app.js: 2026-12-25 업무 참고 카드 정돈 요소 없음 — {_why}')
    if _app.count('<p class="et-lab">확인된 사실</p>') != 1:
        out.append('app.js: 업무 참고 "확인된 사실" 이름표(et-factsw)는 소제목으로 한 번만 — 줄마다 반복하지 말 것')
    for _rx, _why in [
        (r'#v-everytime \.et-b3\{[^}]*background:var\(--tint-4\)', '3줄 요약 상자(.et-b3) 옅은 바탕(var(--tint-4))'),
        (r'#v-everytime \.et-cf\{[^}]*border-left:3px solid #b42318', '업무상 확인사항(.et-cf) 빨간 왼쪽 선'),
        (r'#v-everytime \.et-fact\{[^}]*grid-template-columns:auto auto minmax\(0,1fr\)', '확인된 사실 한 줄(.et-fact: 날짜·딱지·내용)'),
        (r'#v-everytime \.et-flows>li\{[^}]*grid-template-columns:auto auto minmax\(0,1fr\)', '날짜별 줄(.et-flows: 날짜·건수·요약)'),
        (r'#v-everytime \.et-fact-ok\{[^}]*color:#0f7a3d[^}]*font-weight:700', '기준 충족 초록 굵게(.et-fact-ok)'),
    ]:
        if not re.search(_rx, _css):
            out.append(f'styles.css: {_why} 스타일 없음')
    for _oldfold in ('상세 내용 보기', '상세 내용 접기', '확산 추세·업무상 확인사항 보기', '확산 추세·업무상 확인사항 접기', '기타 동향 ${B.length}건 보기', '기타 동향 ${B.length}건 접기', 'if(mid){const dd='):
        if _oldfold in _app:
            out.append(f'app.js: 옛 차등 접힘("{_oldfold}")이 남아 있음 — 모든 사안 카드 기본 펼침·기타 동향 카드화로 통일할 것')
    if not re.search(r'#v-everytime \.et-ttl\{[^}]*font-weight:400', _css):
        out.append('styles.css: 주요 게시글 제목 보통 굵기(font-weight:400) 아님')
    if not re.search(r'#v-everytime \.et-pk li[^{]*\{[^}]*justify-content:space-between', _css):
        out.append('styles.css: 주요 게시글 공감·댓글 오른쪽 정렬(justify-content:space-between) 없음')
    if not re.search(r'#v-everytime \.et-tag\{[^}]*(?:color:var\(--mute\)|color:#545c6d)', _css):
        out.append('styles.css: 분류 글자(.et-tag) 회색 통일 아님')
    if not re.search(r'#v-everytime \.eth \.et-sorthint\{[^}]*font-size:var\(--fs-meta\)', _css):
        out.append('styles.css: 정렬 기준 표시(.et-sorthint) 12.5px 스타일 없음')
    if '#v-everytime .et-ct' not in _css:
        out.append('styles.css: 그래프 제목(.et-ct) 스타일 없음')
    if '#v-everytime .et-chip.et-rx b' not in _css:
        out.append('styles.css: 지표 줄 반응 변화(.et-rx b) 남색 굵게 스타일 없음')
    if not re.search(r'#v-everytime \.et-chip \.et-up\{[^}]*color:#d92d20', _css):
        out.append('styles.css: 증가량 ▲(.et-up) 빨간색 지정 없음')
    # 2026-12-19 02:xx: 지표 칩(.et-chips)을 제목 위 분류 줄(.et-top)로 옮기고, details.et-d7 summary는 '관련 글 ○건 보기'로 바꿈.
    if 'summary data-fixed>${ch}</summary>' in _app:
        out.append('app.js: 지표 칩이 details.et-d7 summary(data-fixed)에 남아 있음 — 제목 위 분류 줄(.et-top)로 옮길 것')
    _topline = next((_l for _l in _app.splitlines() if 'const top=`<div class="et-top"' in _l), '')
    if '${ch}</div>`' not in _topline:
        out.append('app.js: 사안 카드 제목 위 분류 줄(.et-top)에 지표 칩(${ch})이 없음')
    if re.search(r'\$\{sit\}\$\{ch\}', _app):
        out.append('app.js: 사안 카드 중간에 단독 지표 줄(${ch})이 남아 있음')
    if '관련 글 ${n7}건 보기' not in _app:
        out.append('app.js: details.et-d7 summary 문구가 "관련 글 ○건 보기"가 아님')
    if not re.search(r'#v-everytime \.et-top \.et-chips\{[^}]*display:\s*inline-flex', _css):
        out.append('styles.css: 제목 위 분류 줄(.et-top) 지표 칩(.et-chips) 인라인 배치 스타일 없음')
    if '.tabh' not in _css or 'tabh' not in _app:
        out.append('index.html·styles.css: 탭 머리말 한 줄 구조(.tabh) 없음')
    if '모니터링 단계 기준' not in _app:
        out.append('app.js: 업무 참고 하단 모니터링 단계 기준 문구 없음')
    if re.search(r"slice\(0,4\)\s*\+\s*'\.'", _app):
        out.append('app.js: 날짜 포매터에 연도(YYYY.)를 붙이는 코드가 남아 있음 — "12.18.(금)" 형식으로 통일할 것')
    if '이날 시작·마감하는 일정 없음' not in _app or '새로 시작·마감하는 일정 없음' in _app:
        out.append('app.js: 일정 없음 문구가 "이날 시작·마감하는 일정 없음" 하나로 통일되지 않음')
    if 'etsp' in _css:
        out.append('styles.css: 옛 확산 현황(etsp) 스타일이 남아 있음')
    # 2026-12-19 02:05: 관련 글 이중 접기 제거 — details.et-d7 안에 .et-more <details>를 다시 넣지 않는다.
    if 'et-more' in _app or '관련 글 ${mr.length}건 더 보기' in _app:
        out.append('app.js: 관련 글 더 보기 이중 접이식(et-more · 관련 글 ○건 더 보기)이 남아 있음 — details.et-d7 안에 중첩 <details> 없이 et-mr 목록으로 이어지게 할 것')
    _d7line = next((_l for _l in _app.splitlines() if 'const d7=' in _l), '')
    if '<details' in _d7line or 'class="et-mr"' not in _d7line:
        out.append('app.js: details.et-d7 본문(d7)에 중첩 <details>가 있거나 나머지 관련 글(et-mr) 바로 펼침 목록이 없음 — 이중 접기 금지')
    if 'et-more' in _css:
        out.append('styles.css: 옛 관련 글 더 보기 접이식(.et-more) 스타일이 남아 있음 — 제거할 것')
    # 2026-12-19 09:06 지시: ① 안내 문구 ② 기타 동향 카드 ③ <details>는 관심·평시 더 보기 + 관련 글 보기 2종만 허용
    _subtxt = '단국대학교 죽전캠퍼스 에브리타임 자유게시판 및 HOT 게시글을 바탕으로 주요 관심사와 학생 반응, 이슈별 확산 추이를 정리합니다.'
    if _subtxt in _app or 'et-sub' in _app or 'et-sub' in _css:
        out.append('app.js/styles.css: 옛 긴 설명 문단(.et-sub)이 남아 있음 — 탭 설명 ②(TDESC.everytime)로 대체(#11788)')
    if "const hd=tabHead('everytime','에브리타임 동향');" not in _app:
        out.append("app.js: 에브리타임 동향 머리말이 3줄 머리말(tabHead)이 아님")
    _notetxt = '※ 익명 커뮤니티의 특성상 일부 게시글이 전체 학생의 의견을 대표하지 않으며, 사실관계는 별도 확인이 필요합니다.'
    if _notetxt not in _app:
        out.append('app.js: 업무 참고 하단 유의사항(.et-caution) 문구가 없음 — 지정 문구 그대로 넣을 것')
    if 'const note=`<p class="m et-caution">' not in _app or '+crit+note+foot' not in _app:
        out.append('app.js: 유의사항(.et-caution)이 페이지 하단(모니터링 단계 기준 다음·자료 출처 앞)에 들어가지 않음')
    _noterule = next((m.group(1) for m in re.finditer(r'#v-everytime \.et-caution\{([^}]*)\}', _css)), '')
    if 'font-size:var(--fs-meta)' not in _noterule or 'color:var(--mute)' not in _noterule or 'line-height:1.55' not in _noterule:
        out.append('styles.css: 유의사항(.et-caution) 글자 규칙(--fs-meta 12.5px·var(--mute)·line-height 1.55) 없음')
    if not re.search(r"(?:const|let) ET_SRC='[^']*에브리타임[^']*';", _app) or re.search(r"(?:const|let) ET_SRC='[^']*(정기 업데이트|주요 현안 점검)", _app):
        out.append('app.js: 자료 출처(ET_SRC)에서 업데이트 시점 문구를 분리하고 에브리타임 출처만 남기지 않음')
    for _copytitle in ('학생자치 브리핑 · 에브리타임 동향]', '에브리타임 동향 보고]'):
        if _copytitle not in _app:
            out.append(f'app.js: 복사·보고 제목에 "{_copytitle}" 없음')
    for _etcneed in ('<section class="tp evs ettp et-etc" id="et-etc">',
                     "${stgBadgeHtml('평시',TIP_STAGE_IV['평시'])}${stgDefHtml(\'평시\')}<span class=\"et-tag\">기타 동향</span>",
                     '<h3 class="et-judge et-title">그 밖의 게시판 흐름 ${B.length}건</h3>',
                     '<ul class="et-etc-list">'):
        if _etcneed not in _app:
            out.append(f'app.js: 기타 동향 카드 요소 없음 — {_etcneed}')
    if 'etb' in _app or 'etb' in _css:
        out.append('app.js/styles.css: 옛 기타 동향 접이식(etb)이 남아 있음 — 기본 펼침 카드(et-etc)로 바꿀 것')
    _etcrule = next((m.group(1) for m in re.finditer(r'#v-everytime \.et-etc-list li\{([^}]*)\}', _css)), '')
    if 'font-size:var(--fs-body)' not in _etcrule:
        out.append('styles.css: 기타 동향 카드 목록(.et-etc-list li) 본문 글자(--fs-body) 규칙 없음')
    _et_ui = _app[_app.find('function etLockView()'):_app.find('const HOMEPR=')] if 'function etLockView()' in _app and 'const HOMEPR=' in _app else ''
    if not _et_ui:
        out.append('app.js: 업무 참고 렌더링 구간(etLockView ~ HOMEPR)을 찾지 못함')
    else:
        _et_dets = re.findall(r'<details[^>]*>', _et_ui)
        _allowed_dets = {'<details class="et-mini-more">', '<details class="et-det et-d7">', '<details class="et-det et-fmore">', '<details class="et-det et-flowmore">'}
        _bad_dets = sorted(set(d for d in _et_dets if d not in _allowed_dets))
        if _bad_dets:
            out.append('app.js: 업무 참고 탭에 허용 외 <details> 접이식이 남아 있음 — ' + ', '.join(_bad_dets))
        if '<details class="et-mini-more">' not in _et_dets or '<details class="et-det et-d7">' not in _et_dets:
            out.append('app.js: 업무 참고 탭 접이식은 관심·평시 더 보기(et-mini-more)·관련 글 보기(et-det et-d7)·이전 사실(et-det et-fmore)·이전 날짜(et-det et-flowmore)만 허용 — 하나가 없음')
    _etsec_det = _css[_css.find('/* ── 업무 참고'):] if '/* ── 업무 참고' in _css else ''
    _det_sels = set(re.findall(r'details\.[a-z0-9-]+', _etsec_det))
    _bad_sels = sorted(_det_sels - {'details.et-mini-more', 'details.et-det'})
    if _bad_sels:
        out.append('styles.css: 업무 참고 영역에 허용 외 details 선택자가 남아 있음 — ' + ', '.join(_bad_sels))
    # 2026-12-18 밤 23:50: 5개 탭 공통 7단계 타이포그래피 변수(:root)와 적용 확인
    for _v, _s in (('--fs-tab', '24px'), ('--fs-sec', '20px'), ('--fs-card', '18px'), ('--fs-body', '15px'),
                   ('--fs-sub', '14px'), ('--fs-meta', '12.5px'), ('--fs-badge', '12px')):
        if not re.search(r':root\{[^}]*' + re.escape(_v) + r':' + re.escape(_s), _css):
            out.append(f'styles.css: 7단계 타이포그래피 변수 {_v}:{_s} 가 :root에 없음')
    for _sel, _v in (('.tp h2', '--fs-card'), ('.prc h2', '--fs-card'), ('.p b', '--fs-card'),
                     ('#v-everytime .et-judge', '--fs-card'), ('#v-everytime .eth b', '--fs-sec'),
                     ('#v-everytime .etx li', '--fs-body'), ('#v-everytime .et-ttl', '--fs-body'),
                     ('#v-everytime .et-sit', '--fs-body'), ('#v-everytime .et-lab', '--fs-meta')):
        if not re.search(re.escape(_sel) + r'\{[^}]*font-size:var\(' + re.escape(_v) + r'\)', _css):
            out.append(f'styles.css: {_sel} 글자 크기가 var({_v})가 아님')
    _etsec = _css[_css.find('/* ── 업무 참고'):] if '/* ── 업무 참고' in _css else ''
    # 2026-12-20 #11085: 자치 소식 스토리 카드 블록(.stc/.sts)은 업무 참고 영역이 아니고, 제목 15.5px는 사용자가 지정한 값이라
    # check_story_trial()이 따로 검사한다. 7단계 변수 검사에서 이 블록만 뺀다.
    _sti = _etsec.find('/* 2026-12-20 인스타그램 스토리·하이라이트 시험 운영')
    if _sti >= 0:
        _stj = _etsec.find('#v-special .tp a.spsref', _sti)
        _stj = _etsec.find('\n', _stj) if _stj >= 0 else _sti
        _etsec = _etsec[:_sti] + (_etsec[_stj:] if _stj >= 0 else '')
    # 2026-12-20 #11575: 계기 알약(.et-trig)은 사용자가 11px로 지정한 값이라 7단계 변수 검사에서 빼고 따로 확인한다.
    _etsec = re.sub(r'#v-everytime \.et-trig\{[^}]*\}', '', _etsec)
    for _fs in re.findall(r'font-size:\s*([^;}]*)', _etsec):
        if _fs.strip() and not _fs.strip().startswith('var(--fs-') and _fs.strip() not in ('var(--label-size)', 'inherit'):
            out.append(f'styles.css: 업무 참고 영역에 7단계 변수 밖의 font-size({_fs.strip()})')
    if 'urgency_reason' in h and not re.search(r'urgency_reason[^\n]{0,120}—|—[^\n]{0,120}urgency_reason', h):
        out.append('index.html: 시급도 이유를 "—"로 구분해 표시하는 렌더링 없음')
    if '26*3600*1000' in h or '26시간' in h:
        out.append('index.html: 갱신 중단 경고가 아직 26시간 기준')
    if 'id="updn"' in h or '다음 업데이트 예정' in h:
        out.append('index.html: 첫 화면 날짜 아래 다음 업데이트 예정 줄(#updn)이 남아 있음')
    if '자료 수정 ${' in h:
        out.append('index.html: 상단 제목 아래 자료 수정 시각 표시가 남아 있음')
    if '<details class="dp" open' in h:
        out.append('index.html: 심층 분석이 기본 펼침')
    if '확인 필요:' in h or '<b>확인 필요</b>' in h:
        out.append('index.html·app.js: 게시물 내용 차이 표시에 "확인 필요:"가 남아 있음 — "내용 불일치:"로 쓸 것')
    if '‘확인 필요’' in _idx:
        out.append('index.html: 안내 문구에 "확인 필요" 표시가 남아 있음 — "내용 불일치"로 쓸 것')
    if 'spRuleGroups' in h or 'rlCard' in h or 'rls' in h:
        out.append('index.html: 규정 확인 필요 목록에 특별 보고 사안 묶음이 남아 있음(자치 소식 게시물만 세야 함)')
    if 'assets/NotoSerifKR.ttf' in h or 'NotoSerifKR.ttf' in h:
        out.append('원본 폰트 NotoSerifKR.ttf 참조가 남아 있음 — 명조체는 고정본 assets/NotoSerifKR-v1.woff2만 쓴다')
    if 'NotoSerifKR.woff2' in h:
        out.append('index.html·styles.css: 옛 서브셋 글꼴 assets/NotoSerifKR.woff2 참조가 남아 있음 — 고정본 assets/NotoSerifKR-v1.woff2?v=1만 쓴다')
    if '.tref' not in h or 'refLab' not in h:
        out.append('탭 제목 옆 자료 확인 시각(.tref·refLab) 표시가 없음')
    if 'press.updated' in h or '(M.press||{}).updated' in h:
        out.append('index.html: press.updated 참조가 남아 있음 — 언론 보도 갱신 시각은 meta.updated_press만 쓴다')

    # ── 2026-12-19 업데이트 단계 체계 화면 표시 개편 검사 ─────────────────────
    # ① 업무 참고의 따로 있던 '모니터링 단계 [딱지]' 줄은 없애고 제목 옆 .tref 딱지로 합친다.
    if 'et-mode' in _app or 'et-mode' in _css:
        out.append('app.js/styles.css: 옛 모니터링 단계 줄(et-mode)이 남아 있음 — 제목 옆 .tref 단계 딱지로 합칠 것')
    if '모니터링 단계 <span' in _app or 'modeLabel(wm)' in _app:
        out.append('app.js: 따로 있던 모니터링 단계 딱지 줄이 남아 있음 — .tref 단계 딱지로 합칠 것')
    _etline = next((_l for _l in _app.splitlines() if 'const fline=' in _l), '')
    if not _etline or 'id="et-lk"' in _etline or 'et-btns' not in _etline:
        out.append('app.js: 기간 필터 줄(.et-line)에서 잠그기 버튼(#et-lk)을 빼고 오른쪽 버튼 묶음(et-btns)에 모두 읽음만 남겨야 함 — 잠그기는 머리말 자물쇠(#lock)만 쓴다')
    if 'et-lk' in _app:
        out.append('app.js: 삭제한 잠그기 버튼(#et-lk) 연결 코드가 남아 있음 — 잠그기는 머리말 자물쇠(#lock)만 쓴다')
    for _need, _why in [
        ('const trefHtml=', '탭 시각 줄 확인 시각·탭별 말·다음 시각 렌더러(trefHtml)'),
        ('const tabHead=', '네 탭 3줄 머리말 렌더러(tabHead)'),
        ('const spRuleTxt=', '특별 보고 규정 확인 필요 ○건 인라인 링크(spRuleTxt)'),
        ('const paintTrefs=', '탭 머리말 1분 주기 갱신(paintTrefs)'),
        ("'<span class=\"late\">업데이트 지연</span>'", '탭별 업데이트 지연 표시(.tref .late)'),
        ('const nextEtAfter=', '에브리타임 다음 점검 시각 계산(정기 갱신 + 빠른 점검)'),
        ('QUICK_H=[1,3,7,9,11,13,15,17,19,21,23]', '빠른 점검 시각 목록(01·03·07·09·11·13·15·17·19·21·23시)'),
        ('Math.abs(m-x)<=30', '정기 갱신 ±30분 겹침 빠른 점검 스킵'),
        ('usage_saver', '사용량 절약 모드 플래그(usage_saver)'),
        ('source_status', '출처별 단계(meta.source_status) 연동'),
        ('const vacOf=', '방학 시간표(meta.vacation) 기간 판정'),
        ('M.vacation', '방학 시간표(meta.vacation) 분기'),
    ]:
        if _need not in _app:
            out.append(f'app.js: {_why} 없음 — {_need}')
    if 'lateNext' in _app or 'const late=t.next' not in _app:
        out.append('app.js: 업무 참고 지연 판정은 "다음 ○○:○○"(t.next) + 30분 기준이어야 함 — lateNext 없이 t.next로 지연 표시')
    if 'ref:S.everytime.collected_at||etRef' not in _app or 'last_check' not in _app:
        out.append('app.js: 업무 참고 기준 시각(.tref)은 collected_at, 마지막 점검(last_check) 계산을 유지해야 함')
    for _need2, _why2 in [
        ('checked_count:(et.checked_count', '확인한 글 수 계산(checked_count) 유지'),
        ('new_posts:(et.new_posts', '새 글 수 계산(new_posts) 유지'),
        ('new_related_posts:(et.new_related_posts', '새 관련 글 수 계산(new_related_posts) 유지'),
        ('last_check_note:String(et.last_check_note', '마지막 점검 메모 계산(last_check_note) 유지'),
    ]:
        if _need2 not in _app:
            out.append(f'app.js: 업무 참고 점검 자료 계산 유지 — {_why2} 없음 — {_need2}')
    if "${srcLabel('자치 소식')} ${c.feed}·특별 보고 ${c.sp}, 중복 ${c.ov}" not in _app:
        out.append('app.js: 규정 확인 건수 옆 출처별 건수·중복 건수 표기 없음 (예: (인스타그램 4·특별 보고 3, 중복 1))')
    if 'dataFail' not in _app or '자료를 불러오지 못했습니다. 새로고침해 주세요' not in _app:
        out.append('app.js: data.js 로드 실패 처리(자료를 불러오지 못했습니다. 새로고침해 주세요) 없음')
    if "addEventListener('popstate'" not in _app or 'history.pushState' not in _app:
        out.append('app.js: 브라우저 뒤로 가기(popstate·pushState) 연동 없음')
    if 'hashwasm.argon2id' not in _app or 'ET_KDF' not in _app:
        out.append('app.js: Argon2id(hash-wasm) 잠금 해제 없음')
    for _need, _why in [
        ("tabHead('schedule','일정'", '일정 탭 3줄 머리말(tabHead)'),
        ("tabHead('special','특별 보고'", '특별 보고 탭 3줄 머리말(tabHead)'),
        ("tabHead('press','언론 보도'", '언론 보도 탭 3줄 머리말(tabHead)'),
        ("tabHead('everytime','업무 참고')", '업무 참고 잠김 3줄 머리말(tabHead)'),
        ("tabHead('everytime','에브리타임 동향')", '에브리타임 동향 3줄 머리말(tabHead)'),
        ('data-tref="${k}"', '③ 시각 줄 data-tref 속성'),
        ('data-tdesc="${k}"', '② 설명 줄 data-tdesc 속성'),
    ]:
        if _need not in _app:
            out.append(f'app.js: {_why} 없음 — {_need}')
    if 'tsubHtml' in _app or 'data-tsub' in _app or 'data-tsub' in _idx or '.tsub' in _css or 'tref-w' in _app or 'tref-w' in _idx:
        out.append('app.js·index.html·styles.css: 옛 단계 설명 줄(.tsub)·자치 소식 tref(tref-w)가 남아 있음 — 탭 제목 주변 단계 딱지·설명 줄은 삭제(#11788)')
    # ② 7단계 폰트 변수 밖의 지정 없이 단계 딱지 색·이유 줄 스타일을 갖춘다.
    if not re.search(r'\.tdesc\{[^}]*margin:4px 0 0[^}]*font-size:var\(--fs-sub\)[^}]*line-height:1\.55[^}]*color:#3a4150', _css):
        out.append('styles.css: ② 설명 줄(.tdesc: 14px --fs-sub·#3a4150·line-height 1.55·위 4px) 스타일 없음')
    if not re.search(r'\.tref\{[^}]*margin:3px 0 0[^}]*font-size:var\(--fs-meta\)[^}]*color:var\(--mute\)[^}]*line-height:1\.55', _css):
        out.append('styles.css: ③ 시각 줄(.tref: 12.5px --fs-meta·--mute·line-height 1.55·위 3px) 스타일 없음')
    if not re.search(r'\.tabh\{[^}]*margin:0 0 18px', _css):
        out.append('styles.css: ③ 시각 줄 아래~본문 18px 간격(.tabh margin 0 0 18px) 스타일 없음')
    if 'main > section:not(#v-feed){padding-top:12px}' not in _css:
        out.append('styles.css: 메뉴 아래~탭 제목 12px 간격(main > section padding-top:12px) 없음')
    if 'main > section:not(#v-feed){padding-top:0;margin-top:-2px}' not in _css:
        out.append('styles.css: 모바일 메뉴 아래~탭 제목 12px 간격(padding-top:0·margin-top:-2px) 없음')
    if not re.search(r'\.tref \.trule\{[^}]*color:#7a5200', _css):
        out.append('styles.css: 특별 보고 ③ 규정 확인 필요 ○건 인라인 링크(.tref .trule) 갈색 #7a5200 스타일 없음')
    if 'const tabHead=(k,title,right=\'\')=>`<div class="tabh"><div class="thid"><h2 class="h">${E(title)}</h2>${right}</div><p class="tdesc" data-tdesc="${k}">${E(TDESC[k]||\'\')}</p><p class="tref" data-tref="${k}">${trefHtml(k)}</p></div>`;' not in _app:
        out.append('app.js: 네 탭 3줄 머리말(tabHead: 제목 → 설명 .tdesc → 시각 .tref) 구조가 아님')
    if not re.search(r'#upd \.late,\.tref \.late,body\.unlocked header #upd \.late\{[^}]*background:#fff;color:#b42a20[^}]*border-radius:999px[^}]*font-size:var\(--fs-badge\);font-weight:700', _css) or not re.search(r'\.tref \.late::before\{[^}]*content:\"!\"', _css):
        out.append('styles.css: 업데이트 지연 알약(.late: 흰 바탕·#b42a20·앞 ! 아이콘·12px 굵게) 스타일 없음')
    if not re.search(r'\.tref strong\{[^}]*color:var\(--accent-sm\)[^}]*font-weight:700', _css):
        out.append('styles.css: 탭 제목 옆 시각 강조(.tref strong: var(--accent-sm) 굵게) 스타일 없음')
    if not re.search(r'#upd strong\{[^}]*color:var\(--accent-sm\)', _css) or not re.search(r'body\.unlocked header #upd strong\{[^}]*color:#fff', _css):
        out.append('styles.css: 머리말 시각 강조(#upd strong 남색, 업무용 모드 흰색) 스타일 없음')
    for _cl, _col in (('s0', '#b42318'), ('s1', 'var(--lv1-bg)'), ('s3', 'var(--lv3-bg)'), ('s2', '#f3f4f6')):
        if not re.search(r'\.stg\.' + _cl + r'\{[^}]*background:' + re.escape(_col), _css):
            out.append(f'styles.css: 단계 딱지(.stg.{_cl}) 색 {_col} 없음')
    for _vv in ('--lv1-bg:#1d458f', '--lv3-bg:#e7eefc', '--lv1-bg:#5e4d2c', '--lv3-bg:#f5eee2'):
        if _vv not in _css:
            out.append(f'styles.css: 단계 딱지 캠퍼스 색 변수({_vv}) 없음 — 죽전 #1d458f/#e7eefc·천안 #5e4d2c/#f5eee2')
    # ④ 2026-12-19 11:03 사용자 지시: 특별 보고 상단/공개 영역에 잠금 탭(업무 참고·에브리타임) 단계·문구가 드러나지 않게 한다.
    # 특별 보고 공개 단계(spStage)는 공개 출처(instagram·press)만 보고, 비밀번호로 잠긴 업무 참고(everytime)는 보지 않는다.
    _spst = next((_l for _l in _app.splitlines() if 'const spStage=' in _l), '')
    if not _spst:
        out.append('app.js: 특별 보고 공개 단계 계산(spStage) 없음 — 공개 출처(instagram·press)만 보아야 한다')
    else:
        if "'instagram'" not in _spst or "'press'" not in _spst:
            out.append('app.js: spStage가 공개 출처(instagram·press)를 모두 보지 않음')
        for _bad in ('everytime', '에브리타임', 'updated_et', 'nextEtAfter', 'usage_saver'):
            if _bad in _spst:
                out.append(f'app.js: spStage가 잠금 출처(업무 참고·에브리타임) 항목({_bad})을 봄 — 특별 보고에는 공개 출처(instagram·press)만 사용할 것')
    if 'const sp=spStage();' not in _app or not re.search(r'special:\{level:sp\.level,ref:spRef,next:sp\.next,iv:sp\.iv,reason:sp\.reason,src:sp\.key,usage_saver:false\}', _app):
        out.append('app.js: 특별 보고 상태(special)가 spStage() 결과를 쓰지 않음 — 잠금 탭 단계를 빼고 공개 출처 단계만 표시할 것')
    if 'SRC_NAME[t.src]' in _app:
        out.append('app.js: 특별 보고 이유 줄(.tsub)에 출처 이름(SRC_NAME[t.src])을 붙임 — 공개 출처 이유와 점검 간격만 표시할 것')
    _spl = _app.splitlines()
    _si = next((i for i, _l in enumerate(_spl) if _l.startswith('function special(){')), -1)
    _spbody = ''
    if _si >= 0:
        for _l in _spl[_si:_si + 20]:
            _spbody += _l + '\n'
            if _l == '}':
                break
    if _si < 0:
        out.append('app.js: 특별 보고 렌더링 함수(special) 없음')
    elif '에브리타임' in _spbody or 'everytime' in _spbody or '업무 참고' in _spbody:
        out.append('app.js: 특별 보고 화면(special)에 에브리타임·업무 참고 문구가 들어 있음 — 공개 출처만 표시할 것')
    # ③ 이용 안내 공개판: 출처별 기본 주기 표 + 방학 시간표
    for _need, _why in [
        ('업데이트 시간표', '이용 안내 업데이트 시간표 항목'),
        ('출처별 기본 주기', '이용 안내 출처별 기본 주기 표 제목'),
        ('<table class="abt">', '이용 안내 표(table.abt)'),
        ('방학 시간표', '이용 안내 방학 시간표'),
        ('09:10 · 16:40 · 22:40', '방학 평일 시간표(09:10·16:40·22:40)'),
    ]:
        if _need not in h:
            out.append(f'index.html: {_why} 없음 — {_need}')
    if '.abt{' not in _css or '.abtw{' not in _css:
        out.append('styles.css: 이용 안내 표(.abt·.abtw) 스타일 없음')
    # ── 공개 파일 업무 참고 누출 검사 (2026-12-19) ──
    # 암호화되지 않은 공개 파일과 data.js의 et_enc 바깥 영역에 업무 참고 사안 이름·단계 이유가 남으면 exit 1.
    _pubfiles = {'index.html': _idx, 'app.js': _app, 'styles.css': _css}
    _mf = os.path.join(HERE, 'manifest.json')
    _pubfiles['manifest.json'] = open(_mf, encoding='utf8').read() if os.path.exists(_mf) else ''
    for _fn in ('WRITING-GUIDE.md', 'CHANGELOG.md', 'RUNBOOK.md', 'check_writing.py'):
        _fp = os.path.join(HERE, _fn)
        _pubfiles[_fn] = open(_fp, encoding='utf8').read() if os.path.exists(_fp) else ''
    _gdir = os.path.join(HERE, 'guide')
    if os.path.isdir(_gdir):
        for _gf in sorted(os.listdir(_gdir)):
            if _gf.endswith('.md'):
                _pubfiles['guide/' + _gf] = open(os.path.join(_gdir, _gf), encoding='utf8').read()
    for _fn, _txt in _pubfiles.items():
        for _kw in _LEAK['files']:
            if _kw in _txt:
                out.append(f'{_fn}: 업무 참고 사안 키워드 "{_kw}" 노출 — 가상 예시로 바꿀 것')
        for _kw in _LEAK['all']:
            if _kw in _txt:
                out.append(f'{_fn}: 업무 참고 사안 이름 "{_kw}" 노출 — 공개 파일에서 제거할 것')
    _data_pub = json.dumps({k: v for k, v in o_pub.items() if k not in ('et_enc', 'staff_enc')}, ensure_ascii=False)
    for _kw in _LEAK['all']:
        if _kw in _data_pub:
            out.append(f'data.js(staff_enc 바깥): 업무 참고 사안 이름 "{_kw}" 노출 — staff_enc 안으로 옮길 것')
    _sset2 = ((o_pub.get('meta', {}).get('source_status') or {}).get('everytime') or {})
    if str(_sset2.get('reason') or '').strip():
        out.append('data.js(staff_enc 바깥): source_status.everytime.reason이 평문에 남아 있음 — staff_enc 안으로 옮길 것')
    for _pk_ss in ('everytime', 'special'):
        if _pk_ss in (o_pub.get('meta', {}).get('source_status') or {}):
            out.append(f'data.js(staff_enc 바깥): meta.source_status.{_pk_ss}이 평문에 남아 있음 — staff_enc 안으로 옮길 것')

    # ── 2026-12-19 GoatCounter 방문 통계 연동 검사 ─────────────────────────────
    # 외부 CDN 없이 count.js를 app.js에 직접 번들하고, 정해진 경로(/web|/app + 5개 탭)와
    # 이벤트 이름 4개만 보내며, 제목은 'D:briefing' 고정, #nocount/#count·skipgc 규칙을 지킨다.
    for _fn2, _txt2 in (('index.html', _idx), ('styles.css', _css), ('app.js', _app)):
        if 'gc.zgo.at' in _txt2:
            out.append(f'{_fn2}: 외부 CDN gc.zgo.at 참조가 남아 있음 — count.js를 app.js에 직접 번들할 것')
        if _fn2 == 'index.html' and re.search(r'<script[^>]+src=["\']https?://', _txt2, re.I):
            out.append('index.html: 외부 스크립트 CDN 참조가 있음 — 스크립트는 직접 번들할 것')
    if 'https://dku-briefing.goatcounter.com/count' not in _app:
        out.append('app.js: GoatCounter 전송 주소(https://dku-briefing.goatcounter.com/count) 없음')
    if 'window.goatcounter={' not in _app or 'no_onload:true' not in _app:
        out.append('app.js: GoatCounter 설정(no_onload:true) 없음 — 자동 페이지뷰를 끄고 정해진 경로만 직접 보낼 것')
    if "title:'D:briefing'" not in _app or "d.t='D:briefing'" not in _app:
        out.append("app.js: GoatCounter 제목 고정('D:briefing') 없음")
    if '// GoatCounter: https://www.goatcounter.com' not in _app or 'window.goatcounter.count' not in _app:
        out.append('app.js: GoatCounter count.js 직접 번들 또는 count() 호출 없음')
    if "location.hostname==='vfminbae-code.github.io'?'web':'app'" not in _app:
        out.append("app.js: GoatCounter 환경 구분(웹 github.io=/web, 피클 미니앱 등 그 밖=/app) 없음")
    if "const GC_TABS=['feed','schedule','special','press','everytime'];" not in _app:
        out.append('app.js: GoatCounter 탭 화이트리스트(GC_TABS 5개 탭) 없음')
    if "GC_TABS.includes(tab)?'/'+GC_ENV+'/'+tab:null" not in _app:
        out.append("app.js: GoatCounter 경로가 '/web 또는 /app + 탭' 화이트리스트로만 만들어지지 않음")
    if "h==='#nocount'" not in _app or "localStorage.setItem('skipgc','t')" not in _app:
        out.append("app.js: GoatCounter #nocount 제외(localStorage.skipgc='t') 처리 없음")
    if "h==='#count'" not in _app or "localStorage.removeItem('skipgc')" not in _app:
        out.append('app.js: GoatCounter #count 해제(localStorage.removeItem(skipgc)) 처리 없음')
    if "localStorage.getItem('skipgc')==='t'" not in _app:
        out.append("app.js: GoatCounter skipgc=='t' 전송 차단 확인 없음")
    for _ev in ('관계자 잠금 해제', '카카오톡 보고 복사', '링크 복사', '이용 안내 열기'):
        if f"'{_ev}'" not in _app:
            out.append(f'app.js: GoatCounter 이벤트 "{_ev}" 이름 없음')
    for _evcall, _why in (('gcEvent(GC_EVENTS.unlock)', '관계자 잠금 해제'), ('gcEvent(GC_EVENTS.kakao)', '카카오톡 보고 복사'),
                          ('gcEvent(GC_EVENTS.link)', '링크 복사'), ('gcEvent(GC_EVENTS.about)', '이용 안내 열기')):
        if _evcall not in _app:
            out.append(f'app.js: GoatCounter 이벤트 호출({_why}) 없음')
    if 'delete d.q' not in _app or 'delete d.r' not in _app:
        out.append('app.js: GoatCounter 전송에서 쿼리(q)·이전 주소(r) 삭제 없음')
    _idx_ns = _idx.replace('고등교육통계', '')   # 2026-12-21 #12266 이용 안내 '고등교육통계 기준'은 방문 통계가 아님
    for _w in ('GoatCounter', 'goatcounter', '방문 통계', '방문자', '통계'):
        if _w in _idx_ns:
            out.append(f'index.html: 화면·이용 안내에 통계 관련 문구("{_w}")가 들어감 — UI 문구 금지')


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
                    _dk = (int(_dm.group(1)), int(_dm.group(2)))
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
_WARNS = []
if ET is None:
    if ET_SRC_USED and '실패' in str(ET_SRC_USED):
        out.append(f'everytime: {ET_SRC_USED}')
else:
    out.extend(check_everytime(ET))
    _WARNS = et_topic_center_warnings(ET)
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


_WARNS += sp_overview_warnings(active_topics())
for _ovt in topics:   # 2026-12-25 #14857 신문 기사형 개요 검사 — 종결 사안 포함 죽전 전체 사안
    out.extend(sp_overview_check(_ovt, '죽전'))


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
        ("'원문은 게시 후 24시간 뒤 사라짐'", '자치 소식 스토리 카드 안내 문구'),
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


# ── 2026-12-20 #11865 특별 보고·카카오톡 출처 표시 실명화 검사 ────────────────
SRC_LABEL_GUIDE_RULES = (
    '특별 보고 화면과 카카오톡 보고 문안(`spKakao`·`spText`·`spTextOne`)의 출처 표시는 탭 이름이 아니라 **실제 출처 이름**을 쓴다.',
    '| `자치 소식` | `인스타그램` |',
    '| `업무 참고` | `에브리타임` |',
    '| `스토리` | `인스타그램 스토리` |',
    '| `언론` | `언론` |',
    '| `규정` | `규정` |',
    '메뉴와 다른 탭 이름(`자치 소식`, `업무 참고`)은 바꾸지 않는다.',
)


def check_special_source_labels():
    """특별 보고·카카오톡 출처 표시 실명화(#11865) — 오류(errs)·옛 이름 잔존 경고(warns)."""
    errs, warns = [], []
    app = globals().get('_app', '') or open(os.path.join(HERE, 'app.js'), encoding='utf8').read()
    idx = open(os.path.join(HERE, 'index.html'), encoding='utf8').read() if os.path.exists(os.path.join(HERE, 'index.html')) else ''
    for need, why in (
        ("const SRC_LABEL={'자치 소식':'인스타그램','업무 참고':'에브리타임','스토리':'인스타그램 스토리'};", '실제 출처 이름 표시 매핑(SRC_LABEL)'),
        ("const srcLabel=s=>{const t=String(s??'');return SRC_LABEL[t]||t};", '출처 표시 변환 함수(srcLabel)'),
        ("const SPR_SRC={'자치 소식':'feed','언론':'press','업무 참고':'et','규정':'rule','스토리':'story'};", '자료 호환용 내부 매핑(SPR_SRC) 유지'),
        ("special:'학생자치 주요 사안을 인스타그램·언론·에브리타임·규정과 함께 정리한 보고'", '특별 보고 탭 설명 줄(TDESC.special 실명화)'),
        ("const sprTags=v=>{const L=(v.src||[]).filter(sprSrcVis);return L.length?sprTag(L.map(srcLabel).join('·')):''};", '상황·여론·규정·통합 경과·경우별 대응 출처 글자에 srcLabel 적용(sprTags)'),
        ("${sprTag(srcLabel(k))}<span class=\"spref-x\">", '참고 자료 근거·출처 목록 출처 표시에 srcLabel 적용(sprRefRow)'),
        ("const stRefTxt=s=>`${srcLabel('스토리')} · 게시 ${stWhen(s)} 확인 · 원문 보기`;", '스토리 출처 줄 실명화(stRefTxt: 인스타그램 스토리 · 게시 …)'),
        ("sg=v=>((v&&v.src)||[]).map(x=>`[${rpt(srcLabel(x))}]`).join(' ');", '카카오톡 보고 출처 [ ] 표기에 srcLabel 적용(spKakao sg)'),
        ("${srcLabel('자치 소식')} ${c.feed}·특별 보고 ${c.sp}, 중복 ${c.ov}", '보고 문안 규정 확인 블록 출처별 건수 실명화(ruleFooter)'),
        ("['에브리타임',M.updated_et]", '상세 보고 자료 기준 줄 실명화(srcTimes: 에브리타임)'),
        ("const sprSrcVis=s=>s!=='업무 참고'||sprUnlocked();", '업무 참고 줄 잠금 판정은 원래 자료 값(업무 참고)으로 유지(sprSrcVis)'),
    ):
        if need not in app:
            errs.append(f'app.js: {why} 없음 — {need[:76]}')
    # spText·spTextOne 모두 같은 규칙(srcTimes·ruleFooter·spBody)을 쓰는지
    for _fn, _rx in (('spText', r'const spText=\(\)=>\{(.*?)\n\};'), ('spTextOne', r'const spTextOne=t=>\{(.*?)\n\};')):
        _m = re.search(_rx, app, re.S)
        _seg = _m.group(1) if _m else ''
        if 'srcTimes()' not in _seg or 'ruleFooter(' not in _seg or 'spBody(' not in _seg:
            errs.append(f'app.js: {_fn} 문안이 srcTimes·ruleFooter·spBody를 모두 쓰지 않음 — 출처 표시 규칙 누락')
    # 다른 탭 이름(메뉴)은 그대로
    if '<span class="ntx">자치 소식</span>' not in idx:
        errs.append('index.html: 메뉴 탭 이름 "자치 소식"이 바뀜 — 메뉴·다른 탭 이름은 그대로 둘 것')
    if '<span class="ntx">업무 참고</span>' not in idx:
        errs.append('index.html: 메뉴 탭 이름 "업무 참고"가 바뀜 — 메뉴·다른 탭 이름은 그대로 둘 것')
    # 공개 이용 안내(잠긴 상태)에 에브리타임이 나오지 않아야 함
    _ab_a = idx.find('<dialog id="about"'); _ab_b = idx.find('</dialog>', _ab_a) if _ab_a >= 0 else -1
    if _ab_a >= 0 and _ab_b > _ab_a and '에브리타임' in idx[_ab_a:_ab_b]:
        errs.append('index.html: 이용 안내 공개판에 "에브리타임"이 들어 있음 — 잠긴 상태에서는 실제 출처 이름을 드러내지 말 것')
    # 옛 이름이 특별 보고 출처 표시 위치에 남으면 경고(WARNING)
    for _pat, _why in (
        ("sprTag(L.join('·'))", "특별 보고 출처 글자(sprTags)에 옛 이름을 그대로 출력"),
        ("`스토리 · 게시 ", "스토리 출처 줄(stRefTxt)에 옛 '스토리 · 게시 …' 표시"),
        ("${sprTag(k)}<span class=\"spref-x\">", "참고 자료 근거·출처 목록(sprRefRow)에 옛 이름을 그대로 출력"),
        ("map(x=>`[${rpt(x)}]`)", "카카오톡 보고 출처 [ ] 표기에 옛 이름을 그대로 출력"),
        ("(자치 소식 ${c.feed}·특별 보고 ${c.sp}", "보고 문안 규정 확인 블록(ruleFooter)에 옛 '자치 소식' 표기"),
        ("['내부 참고',M.updated_et]", "상세 보고 자료 기준 줄(srcTimes)에 옛 '내부 참고' 표기"),
        ("'학생자치 주요 사안을 자치 소식·언론·업무 참고·규정과 함께 정리한 보고'", "특별 보고 탭 설명 줄(TDESC.special)에 옛 이름"),
        ("const SPR_LEG=['자치 소식'", "출처 범례 상수(SPR_LEG)에 옛 이름"),
    ):
        if _pat in app:
            warns.append(f'특별 보고·카카오톡 출처 표시에 옛 이름이 남음 — {_why} ({_pat[:56]})')
    gd = _guide_text()
    for _gs in SRC_LABEL_GUIDE_RULES:
        if _gs not in gd:
            errs.append(f'WRITING-GUIDE.md: 특별 보고·카카오톡 출처 실명화 규칙 없음 — "{_gs}"')
    if '28-4. 출처 표시 실명화' not in gd:
        errs.append('WRITING-GUIDE.md: 28-4 출처 표시 실명화 절 없음')
    return errs, warns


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


# ── 2026-12-25 3차 최적화: 암호문 크기 상한(150KB) · status.json · 자료 버전 검사 ──
STAFF_ENC_MAX = 150 * 1024


def check_staff_size():
    errs = []
    for fn in ('staff-jukjeon.enc.json', 'staff-cheonan.enc.json'):
        p = os.path.join(HERE, fn)
        if not os.path.exists(p):
            continue
        sz = os.path.getsize(p)
        if sz > STAFF_ENC_MAX:
            errs.append(f'{fn}: {sz:,}B — 150KB 초과(staff-*.enc.json은 gzip 뒤 150KB 이하여야 함: more 최근 30건·cum.buckets·보관 정리)')
        elif fn == 'staff-jukjeon.enc.json' and sz > 100 * 1024:
            _WARNS.append(f'{fn}: {sz:,}B — 목표 100KB 초과(150KB 상한 이내이지만 다이어트 필요)')
    return errs


def check_status_file():
    errs = []
    if not isinstance(STATUS, dict):
        return errs   # 위에서 이미 실패를 기록
    if STATUS.get('v') != 1:
        errs.append(f"status.json: v(1) 없음 — {STATUS.get('v')!r}")
    if not re.match(r'^\d{12}$', str(STATUS.get('data_v') or '')):
        errs.append(f"status.json: data_v(YYYYMMDDHHMM) 없음/형식 오류 — {STATUS.get('data_v')!r}")
    for _cp in ('jukjeon', 'cheonan'):
        _c = (STATUS.get('campus') or {}).get(_cp)
        if not isinstance(_c, dict):
            errs.append(f'status.json: campus.{_cp} 없음 — 캠퍼스별 확인 시각을 둘 것')
            continue
        for _k in ('updated', 'updated_ig', 'updated_press', 'updated_et', 'updated_special', 'checked_at', 'status_asof'):
            if not re.match(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}$', str(_c.get(_k) or '')):
                errs.append(f'status.json: campus.{_cp}.{_k} 없음/형식 오류 — {_c.get(_k)!r}')
        _lc = _c.get('last_check') or {}
        for _k in ('instagram', 'press', 'everytime'):
            if not re.match(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}$', str(_lc.get(_k) or '')):
                errs.append(f'status.json: campus.{_cp}.last_check.{_k} 없음/형식 오류 — {_lc.get(_k)!r}')
        for _k in _c:
            if _k not in ('updated', 'updated_ig', 'updated_press', 'updated_et', 'updated_special', 'checked_at', 'last_check', 'status_asof'):
                errs.append(f'status.json: campus.{_cp}에 알 수 없는 항목 "{_k}" — 공개해도 되는 시각만 둘 것(업무용 숫자·내용 금지)')
    # 확인 시각은 data-*.js·staff meta에 남아 있지 않아야 한다(옮겨졌는지)
    for _fn in ('data-jukjeon.js', 'data-cheonan.js'):
        _p = os.path.join(HERE, _fn)
        if not os.path.exists(_p):
            continue
        try:
            _tx = open(_p, encoding='utf-8').read()
            _dd = json.loads(_tx[_tx.index('{'):_tx.rindex('}') + 1])
            _mm = _dd.get('meta') or {}
            for _k in ('updated', 'updated_ig', 'updated_press'):
                if _k in _mm:
                    errs.append(f'{_fn}: meta.{_k}가 공개 자료에 남아 있음 — 확인 시각은 status.json으로 옮길 것')
            if isinstance(_mm.get('collection_status'), dict) and 'checked_at' in _mm['collection_status']:
                errs.append(f'{_fn}: meta.collection_status.checked_at이 남아 있음 — status.json으로 옮길 것')
            for _src in ('instagram', 'press'):
                if isinstance((_mm.get('source_status') or {}).get(_src), dict) and 'last_check' in _mm['source_status'][_src]:
                    errs.append(f'{_fn}: meta.source_status.{_src}.last_check가 남아 있음 — status.json으로 옮길 것')
            if _fn == 'data-jukjeon.js' and _mm.get('report_date') and not re.match(r'^\d{4}-\d{2}-\d{2}$', str(_mm.get('report_date'))):
                errs.append('data-jukjeon.js: meta.report_date 형식 오류')
        except Exception as _exc:  # noqa: BLE001
            errs.append(f'{_fn}: status 분리 검사 중 읽기 실패 — {_exc}')
    # status.json에는 시각·버전·캠퍼스 구조만(숫자 내용 없음) — 값은 시각 문자열과 v·data_v뿐이어야 한다
    _ints = [v for v in _walk_vals(STATUS) if isinstance(v, bool) or isinstance(v, (int, float)) and v != 1]
    if _ints:
        errs.append(f'status.json: 시각이 아닌 값 {_ints[:4]} — 공개해도 되는 시각만 둘 것(업무용 숫자·내용 금지)')
    return errs


def _walk_vals(x):
    if isinstance(x, dict):
        for _k, _v in x.items():
            if _k == 'v':
                continue
            yield from _walk_vals(_v)
    elif isinstance(x, list):
        for _v in x:
            yield from _walk_vals(_v)
    else:
        yield x


# ── 검사 실행 ───────────────────────────────────────────────────────────────
out.extend(check_staff_size())
out.extend(check_status_file())
_sr_e, _sr_w = check_stage_rules()
out.extend(_sr_e)
_WARNS.extend(_sr_w)
_enr_e, _enr_w = check_enrollment_ratio()
out.extend(_enr_e)
_WARNS.extend(_enr_w)
out.extend(check_joint_ratio())
out.extend(check_staff_lock_plaintext())
_csl_e, _csl_w = check_special_source_labels()
out.extend(_csl_e)
_WARNS.extend(_csl_w)
out.extend(check_campus())
out.extend(check_story_trial())
if not _DATA_ONLY:
    out.extend(check_ig_quick_schedule())
    out.extend(check_staff_lock_ui())
    out.extend(check_about_split())
    out.extend(check_staff_theme())
    out.extend(check_site_name())
    out.extend(check_font_fixed())
    out.extend(check_webauthn_prf())
    out.extend(check_pc3_layout())
    out.extend(check_pc_align())
    out.extend(check_special_section_ui())
    out.extend(check_badge_redesign())

_VERBOSE = ('--verbose' in sys.argv) or ('-v' in sys.argv)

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


FAIL_LINES = [tag_line('FAIL', _x) for _x in out]
WARN_LINES = [tag_line('WARN', _x) for _x in _WARNS]
