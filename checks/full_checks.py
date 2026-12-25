# -*- coding: utf-8 -*-
"""화면·코드 검사(check_full) — 코드(app.js·styles.css·index.html·manifest·글꼴) 변경 회차에만 실행.

자료 검사 전체에 더해 시나리오 A~E·남색 바탕·PC 정렬(1200px 3단)·og:title(사이트 이름)·명조체 고정본 SHA-256·
WebAuthn 지문·이용 안내 분리·잠금 UI·스토리 화면·배지 자동 검증(Playwright)을 실행합니다.
"""
from __future__ import annotations

import os


def run():
    os.environ['BRIEFING_CHECK_MODE'] = 'full'
    from . import engine, common
    total = common.sites_for_mode('full')
    return engine.FAIL_LINES, engine.WARN_LINES, total, engine._FONT_REPORT
