# 사용자 직접 입력 가이드 (민감정보 제거 원칙)

이 저장소는 민감정보를 포함하지 않습니다.

## 원칙
- 마스킹 업로드 금지
- 민감정보는 파일에서 제거
- 개인 정보는 로컬 `config.local.json`에만 입력

## 설정 순서
1. `config/config.example.json` 복사
2. 파일명: `config/config.local.json`
3. 아래 항목 직접 입력
   - 계좌 식별값
   - API 키/시크릿
   - 브로커 토큰
4. 테스트 모드 실행
5. 검증 후 실모드 전환

## 커밋 금지 파일
- `config/config.local.json`
- `.env`
- `logs/`

## 점검
- `git status`에서 민감 파일이 추적되지 않는지 확인
- 리포지토리 업로드 전 2차 확인
