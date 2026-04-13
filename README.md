# Vulnerability Evaluation Corpus (Single Root Folder)

이 프로젝트는 **취약점 분석 플랫폼 검증용**으로 만든 단일 루트 폴더 코퍼스입니다.

중요:
- 이 코퍼스는 **실제 악용 가능한 완성형 취약 앱**이 아니라,
- 분석기는 **취약 흐름으로 인식해야 하지만**, 런타임에서는 실제 DB/OS/HTTP/파일시스템을 건드리지 않도록
  `fake_*` sink adapter를 사용합니다.

## 구성

- `app/`: FastAPI 백엔드
- `frontend/`: 프런트엔드 소스 코퍼스(정적 분석용)
- `manifests/findings.jsonl`: 정답셋
- `tooling/score.py`: 간단한 채점 스크립트

## 빠른 실행

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

브라우저에서 `http://127.0.0.1:8000/docs` 를 열면 엔드포인트를 확인할 수 있습니다.

## 예시 엔드포인트

- `GET /users/search?q=alice`
- `GET /users/search-safe?q=alice`
- `GET /users/search-hard?q=alice`
- `GET /files/view?path=report.txt`
- `GET /files/view-safe?path=report.txt`
- `GET /invoices/inv-1001?current_user_id=user-2`
- `POST /admin/run-task`
- `POST /admin/webhook-proxy`

## 설계 원칙

- 사용자 입력은 `app.utils.taint.Tainted` 로 감싸 데이터 출처를 추적
- 위험한 종착점은 `app.sinks.fake_*` 에 이벤트로만 기록
- 실제 DB 실행, 명령 실행, 외부 HTTP 요청, 민감 파일 접근은 하지 않음
- `must_detect`, `should_not_detect`, `hard_case` 를 함께 제공

## 샘플 분석 포인트

- SQL injection 유사 데이터흐름
- Path traversal 유사 데이터흐름
- SSRF 유사 데이터흐름
- Command injection 유사 데이터흐름
- AuthZ / IDOR 유사 결함
- Unsafe logging 유사 흐름
- 프런트엔드 DOM sink 유사 흐름

