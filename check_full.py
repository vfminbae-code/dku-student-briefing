#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""화면·코드 검사 — app.js·styles.css·index.html·manifest·글꼴이 바뀐 회차에만 실행.

  python3 dku-student-briefing/check_full.py            # 실패 항목만 한 줄씩 + `통과 ○건`
  python3 dku-student-briefing/check_full.py --verbose  # 검사 항목 수·경고·명조체 누락 글자 포함

자료 검사 전체 + 시나리오 A~E·남색 바탕·PC 정렬(1200px 3단)·og:title(사이트 이름)·명조체 고정본 SHA-256·
WebAuthn 지문·이용 안내 분리·잠금 UI·스토리 화면·배지 자동 검증(Playwright)을 실행합니다(약 1분).
검사 파일·archive는 열지 말고 실행만 합니다(RUNBOOK.md).
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from checks import common, full_checks  # noqa: E402

_fail, _warn, _total, _font = full_checks.run()
sys.exit(common.print_result(_fail, _warn, _total, 'full',
                             verbose=('--verbose' in sys.argv or '-v' in sys.argv),
                             font_report=_font))
