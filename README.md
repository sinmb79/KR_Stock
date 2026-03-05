# KR Stock Auto-Trading System (Public Edition)

한국 주식 자동매매 시스템의 **공개용(민감정보 제거) 버전**입니다.

> ⚠️ 이 저장소는 교육/연구용 샘플입니다. 실거래 손실 책임은 사용자 본인에게 있습니다.

## 포함 내용
- 레짐 분류(`src/engine/regime.py`)
- 리스크 룰(`src/engine/risk_rules.py`)
- 의사결정 게이트(`src/engine/decision_gate.py`)
- 실행기 스텁(`src/engine/executor_stub.py`)
- Windows 실행 배치 예시(`scripts/run_kr_cycle.bat`)
- 운영 가이드(한글): `docs/OPERATIONS_KO.md`
- 설정 템플릿: `config/config.example.json`

## 빠른 시작 (Windows)
1. Python 3.10+ 설치
2. `pip install -r requirements.txt`
3. `config/config.example.json`을 복사해 `config/config.local.json` 생성
4. 값 수정 후 실행:
   - `python -m src.main`
   - 또는 `scripts/run_kr_cycle.bat`

## 보안 원칙 (중요)
- 민감정보는 **마스킹하지 말고 제거**하세요. (삭제가 원칙)
- API Key/계좌번호/토큰/실거래 로그는 저장소에 절대 커밋하지 마세요.
- `.env`, `config.local.json`, `logs/`는 `.gitignore` 대상입니다.

## 사용자 직접 입력 방식
1. `config/config.example.json`을 복사해 `config/config.local.json` 생성
2. 본인 계좌/키/토큰 정보를 `config.local.json`에 직접 입력
3. 실행 전 `kr_live=false`로 먼저 테스트
4. 동작 검증 후에만 `kr_live=true` 전환

> 이 저장소는 사용자별 비밀정보를 포함하지 않습니다. 각 사용자가 직접 입력해야 합니다.

## 현재 상태
- 실주문 어댑터는 스텁 구조입니다(안전).
- 실거래 연동 시 브로커 API 스펙에 맞게 `executor_stub.py` 교체하세요.
