# -*- coding: utf-8 -*-
"""자료 검사(check_data) — 매 업데이트 회차용, 10초 이내 목표.

data-*.js·staff-*.enc.json·status.json·rule_facts.json·guide 규칙 등 자료·정합성·보안 검사를 실행합니다.
화면·코드 검사(시나리오 A~E·남색 바탕·PC 정렬·og:title·명조체 고정본 SHA-256)는 check_full.py에서 합니다.
불러오는 장 파일: checks/ch03 · ch07 · ch11 · ch14 · ch15 · ch17 · ch19 · ch20 · ch22 · ch24 · ch25 · ch27
· ch28 · ch29 · ch30 · ch31 · ch32 · ch33 (화면·코드 전용 ch_code.py 는 full 모드에서만).
"""
from __future__ import annotations


def run():
    """자료 검사 장만 불러와 실행하고 (fail_lines, warn_lines, total_sites, font_report)를 돌려줍니다."""
    from . import common
    common.start('data')
    total = common.sites_for_mode('data')
    return common.FAIL_LINES, common.WARN_LINES, total, common._FONT_REPORT
