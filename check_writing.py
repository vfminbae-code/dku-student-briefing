#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""호환 래퍼 — 2026-12-25 3차 최적화로 검사를 둘로 나눴습니다.

  자료만 바뀐 회차  →  python3 dku-student-briefing/check_data.py      (예전: check_writing.py --data)
  코드 변경 회차    →  python3 dku-student-briefing/check_full.py      (예전: check_writing.py)

검사 규칙은 checks/chXX.py(장별 파일, 공통은 checks/common.py), 실행 입구는 check_data.py·check_full.py에 있습니다.
이 파일은 예전 호출 경로를 그대로 쓰기 위한 래퍼입니다: `--data`가 있으면 자료 검사, 없으면 화면·코드 검사.
출력은 실패 항목만 한 줄씩(끝에 `해당 파일: checks/chXX.py`), 통과는 `통과 ○건` 한 줄입니다. `--verbose`·`--et <파일>`은 그대로 넘깁니다.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from checks import common, data_checks, full_checks  # noqa: E402

_mode = 'data' if '--data' in sys.argv else 'full'
_args = [a for a in sys.argv[1:] if a != '--data']
_argv0 = sys.argv[0]
sys.argv = [_argv0] + _args
_fail, _warn, _total, _font = (data_checks.run() if _mode == 'data' else full_checks.run())
sys.exit(common.print_result(_fail, _warn, _total, _mode,
                             verbose=('--verbose' in sys.argv or '-v' in sys.argv),
                             font_report=_font))
