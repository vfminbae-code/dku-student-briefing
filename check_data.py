#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""자료 검사 — 매 업데이트 회차용 (목표 10초 이내).

  python3 dku-student-briefing/check_data.py            # 실패 항목만 한 줄씩 + `통과 ○건`
  python3 dku-student-briefing/check_data.py --verbose  # 검사 항목 수·경고 포함

자료(data-*.js·staff-*.enc.json·status.json)·정합성·보안 검사. staff-*.enc.json이 150KB를 넘으면 실패합니다.
화면·코드 검사(시나리오 A~E·남색 바탕·PC 정렬·og:title·명조체 고정본 SHA-256)는 check_full.py에서 합니다.
검사 파일·archive는 열지 말고 실행만 합니다(RUNBOOK.md).
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from checks import common, data_checks  # noqa: E402

_fail, _warn, _total, _font = data_checks.run()
sys.exit(common.print_result(_fail, _warn, _total, 'data',
                             verbose=('--verbose' in sys.argv or '-v' in sys.argv),
                             font_report=_font, extra='화면·코드 검사 생략'))
