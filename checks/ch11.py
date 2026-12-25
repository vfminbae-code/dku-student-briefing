# -*- coding: utf-8 -*-
"""11장 일반 소식·일정·언론 보도 — 장별 검사 파일(2026-12-25 4차 최적화).

common.py 의 이름 공간에서 실행됩니다(공통 함수·자료 읽기는 common.py).
구획(# @@SEG)은 원래 실행 순서를 지키기 위한 것이며 common.SEGMENT_ORDER 가 차례로 실행합니다.
실행 입구: check_data.py(자료 검사) · check_full.py(자료+화면·코드).
"""

# @@SEG 1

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
