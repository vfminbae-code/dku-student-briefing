# -*- coding: utf-8 -*-
"""화면·코드 검사(check_full) — 코드(app.js·styles.css·index.html·manifest·글꼴) 변경 회차에만 실행.

자료 검사 장 전체 + 화면·코드 전용 ch_code.py(시나리오 A~E·남색 바탕·PC 정렬(1200px 3단)·og:title(사이트 이름)·
명조체 고정본 SHA-256·WebAuthn 지문·이용 안내 분리·잠금 UI·스토리 화면·배지 자동 검증(Playwright))를 실행합니다.
"""
from __future__ import annotations


def run():
    """모든 장 파일을 불러와 검사를 실행하고 (fail_lines, warn_lines, total_sites, font_report)를 돌려줍니다."""
    from . import common
    common.start('full')
    total = common.sites_for_mode('full')
    return common.FAIL_LINES, common.WARN_LINES, total, common._FONT_REPORT
