# -*- coding: utf-8 -*-
"""검사 실행 공통 도우미 — 모드별 '검사 항목' 수와 결과 출력(2026-12-25 3차 최적화).

출력 규칙: 실패 항목만 한 줄씩(FAIL [장] … → 고치는 법: …), 경고는 WARN 한 줄씩, 통과는 `통과 ○건` 한 줄.
--verbose를 주면 통과 줄까지 자세히 출력합니다.
"""
from __future__ import annotations

import ast
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
ENGINE = Path(__file__).resolve().parent / 'engine.py'

# data 모드에서 건너뛰는(화면·코드 전용) 검사 함수 — 통과 건수 계산에서 빼는 데 씁니다.
FULL_ONLY_FUNCS = {
    'check_ig_quick_schedule', '_igq_harness', 'check_badge_redesign', 'check_staff_lock_ui',
    'check_about_split', 'check_staff_theme', 'check_site_name', 'check_font_fixed',
    'check_webauthn_prf', 'check_pc3_layout', 'check_pc_align', 'check_special_section_ui',
    '_story_dom_check', '_cheonan_navy_bg_check', '_campus_switch_scenarios',
    '_csw_toggle_check', '_share_link_check', '_et_chart_check',
}
_APPEND_NAMES = ('out', 'errs', 'warns')


def _count_sites(src: str, exclude: set[str]) -> int:
    """검사 항목 수 = 실패·경고를 기록하는 append 자리(검사 규칙) 수에서 제외 함수 안의 것을 뺀 값."""
    tree = ast.parse(src)
    lines = src.splitlines(keepends=True)
    offs = [0]
    for ln in lines:
        offs.append(offs[-1] + len(ln))

    def pos(lineno, col):
        return offs[lineno - 1] + col

    spans = []
    for n in tree.body:
        if isinstance(n, ast.FunctionDef) and n.name in exclude:
            spans.append((pos(n.lineno, n.col_offset), pos(n.end_lineno, n.end_col_offset)))

    def inside(lineno, col):
        p = pos(lineno, col)
        return any(a <= p < b for a, b in spans)

    total = 0
    for n in ast.walk(tree):
        if (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == 'append'
                and isinstance(n.func.value, ast.Name) and n.func.value.id in _APPEND_NAMES):
            if not inside(n.lineno, n.col_offset):
                total += 1
    return total


def sites_for_mode(mode: str) -> int:
    src = ENGINE.read_text(encoding='utf-8')
    return _count_sites(src, FULL_ONLY_FUNCS if mode == 'data' else set())


def print_result(fail_lines: list[str], warn_lines: list[str], total_sites: int, mode: str,
                 verbose: bool = False, font_report: str = '', extra: str = '') -> int:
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
