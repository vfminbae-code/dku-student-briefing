# -*- coding: utf-8 -*-
"""죽전 학생자치 브리핑 검사 모듈 (2026-12-25 4차 최적화 — 장별 파일).

- common.py       : 공통 함수(자료 읽기·잠금 복호화·기준일·공통 도구) + 실행/장별 태그/출력 도우미.
- ch03…ch33.py    : 장별 자료 검사 파일. 원래 순서를 지키도록 구획(# @@SEG)으로 나눠 담고,
                    common.SEGMENT_ORDER 가 차례로 실행합니다(같은 이름 공간 공유).
- ch_code.py      : 화면·코드 검사(full 전용) — 시나리오 A~E·남색 바탕·잠금 UI·WebAuthn·글꼴·배지·특별 보고 UI.
- ch25.py         : PC 3단(목차|본문|요약)·PC 정렬 검사(full 전용).
- data_checks.py  : 자료 검사(매 업데이트용, 10초 이내 목표) — 자료 검사 장만 불러옵니다.
- full_checks.py  : 자료 검사 + 화면·코드 검사(코드 변경 시에만) — 모든 장을 불러옵니다.
- engine.py       : 예전 `from checks import engine` 호출을 위한 호환 래퍼.

실행 입구는 사이트 루트의 `check_data.py` · `check_full.py`이고, `check_writing.py`는 호환 래퍼입니다.
실패 줄 끝의 `해당 파일: checks/chXX.py`가 고칠 검사 파일을 가리킵니다(그 파일만 연다).
검사 파일·archive는 AI가 읽지 않고 실행만 합니다(RUNBOOK.md).
"""
from pathlib import Path

SITE_DIR = Path(__file__).resolve().parents[1]
