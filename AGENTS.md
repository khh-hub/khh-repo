# AGENTS.md

## 프로젝트 개요
할 일(Todo) 관리 앱 — Python, 단일 파일(todo.py)

## 코딩 규칙 (가이드)
- 모든 함수에 docstring 필수
- 함수 하나당 역할 하나 (단일 책임 원칙)
- 에러 처리는 try/except로, 사용자에게 친절한 메시지 출력
- 저장은 JSON 파일(todos.json) 사용

## 금지 사항
- 외부 라이브러리 사용 금지 (표준 라이브러리만)
- 전역 변수 사용 금지

## 완료 기준 (센서가 확인할 것)
- [ ] add / list / done / delete 기능 구현
- [ ] 빈 입력에 에러 없이 처리
- [ ] todos.json이 없어도 앱이 시작됨
