# -*- coding: utf-8 -*-
"""7장 올리기 전 자동 점검 — 문체·용어·개인정보·자격 문구·화면 정적 일관성 — 장별 검사 파일(2026-12-25 4차 최적화).

common.py 의 이름 공간에서 실행됩니다(공통 함수·자료 읽기는 common.py).
구획(# @@SEG)은 원래 실행 순서를 지키기 위한 것이며 common.SEGMENT_ORDER 가 차례로 실행합니다.
실행 입구: check_data.py(자료 검사) · check_full.py(자료+화면·코드).
"""

# @@SEG 1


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
    if _sti < 0:   # 4차 최적화 주석 정리 뒤 마커 — 스토리 카드 블록 주석으로 찾는다
        _sti = _etsec.find('/* 인스타그램 스토리 카드')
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
