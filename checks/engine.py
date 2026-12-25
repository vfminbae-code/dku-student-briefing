# -*- coding: utf-8 -*-
"""호환 래퍼 — 2026-12-25 4차 최적화로 검사를 장별 파일(`checks/chXX.py`)로 나눴습니다.

  자료만 바뀐 회차  →  python3 dku-student-briefing/check_data.py   (자료 검사 장만)
  코드 변경 회차    →  python3 dku-student-briefing/check_full.py   (자료 + 화면·코드 검사)

이 파일은 예전처럼 `from checks import engine` 으로 쓰는 스크립트를 위한 래퍼입니다.
(`BRIEFING_CHECK_MODE`에 따라 장 파일을 불러오고, 속성은 common 에서 그대로 넘겨줍니다.)
"""
import os
import sys

from . import common

_MODE = os.environ.get('BRIEFING_CHECK_MODE') or ('data' if '--data' in sys.argv else 'full')
common.start(_MODE)

FAIL_LINES = common.FAIL_LINES
WARN_LINES = common.WARN_LINES
_FONT_REPORT = common._FONT_REPORT


def __getattr__(name):
    return getattr(common, name)
