# -*- coding: utf-8 -*-
"""죽전 학생자치 브리핑 검사 모듈 (2026-12-25 3차 최적화).

- engine.py       : 검사 규칙 전체(장별 구획 주석). 자료 검사·화면·코드 검사를 모두 담고, 실행 모드는
                    환경변수 BRIEFING_CHECK_MODE('data'|'full')로 고릅니다.
- common.py       : 모드별 검사 항목 수(통과 ○건 계산)·결과 출력 도우미.
- data_checks.py  : 자료 검사(매 업데이트용, 10초 이내 목표) — staff-*.enc.json 150KB 상한 포함.
- full_checks.py  : 화면·코드 검사(코드 변경 시에만) — 시나리오 A~E·남색 바탕·PC 정렬·og:title·명조체 고정본 SHA-256 포함.

실행 입구는 사이트 루트의 `check_data.py` · `check_full.py`이고, `check_writing.py`는 호환 래퍼입니다.
검사 파일·archive는 AI가 읽지 않고 실행만 합니다(RUNBOOK.md).
"""
from pathlib import Path

SITE_DIR = Path(__file__).resolve().parents[1]
