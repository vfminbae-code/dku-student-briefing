# -*- coding: utf-8 -*-
"""자료 검사(check_data) — 매 업데이트 회차용, 10초 이내 목표.

data-*.js·staff-*.enc.json·status.json·rule_facts.json·guide 규칙 등 자료·정합성·보안 검사를 실행합니다.
화면·코드 검사(시나리오 A~E·남색 바탕·PC 정렬·og:title·명조체 고정본 SHA-256)는 check_full.py에서 합니다.
"""
from __future__ import annotations

import os


def run():
    """engine을 data 모드로 실행해 (fail_lines, warn_lines, total_sites, font_report)를 돌려줍니다."""
    os.environ['BRIEFING_CHECK_MODE'] = 'data'
    from . import engine, common   # engine은 import 시점에 검사를 실행합니다.
    total = common.sites_for_mode('data')
    return engine.FAIL_LINES, engine.WARN_LINES, total, engine._FONT_REPORT
