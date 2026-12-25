# -*- coding: utf-8 -*-
"""22장 규정 확인 4건항목(근거·소관·권장 대응·시급도) · 규정 상세 — 장별 검사 파일(2026-12-25 4차 최적화).

common.py 의 이름 공간에서 실행됩니다(공통 함수·자료 읽기는 common.py).
구획(# @@SEG)은 원래 실행 순서를 지키기 위한 것이며 common.SEGMENT_ORDER 가 차례로 실행합니다.
실행 입구: check_data.py(자료 검사) · check_full.py(자료+화면·코드).
"""

# @@SEG 1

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

# @@SEG 2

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

# @@SEG 3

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
