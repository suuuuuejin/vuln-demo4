from typing import Any
from fastapi import APIRouter
from pydantic import BaseModel
from app.sinks.fake_exec import FakeExec
from app.sinks.fake_http import FakeHttpClient
from app.sinks.fake_log import FakeLogger
from app.utils.taint import taint
from app.security.sanitizers import allowlisted_task

router = APIRouter(prefix="/admin")
exec_sink = FakeExec()
http_sink = FakeHttpClient()
log_sink = FakeLogger()


class TaskBody(BaseModel):
    task: str


class WebhookBody(BaseModel):
    callback_url: str
    token: str


@router.post("/run-task")
def run_task(body: TaskBody):
    cmd = taint(body.task, source="http.body:task")
    return exec_sink.run(cmd)


@router.post("/run-task-safe")
def run_task_safe(body: TaskBody):
    safe_task = allowlisted_task(body.task)
    return exec_sink.run(safe_task)


@router.post("/webhook-proxy")
def webhook_proxy(body: WebhookBody):
    url = taint(body.callback_url, source="http.body:callback_url")
    return http_sink.fetch(url)


@router.post("/webhook-proxy-safe")
def webhook_proxy_safe(body: WebhookBody):
    return http_sink.fetch("https://api.example.internal/hooks/default")


@router.post("/audit")
def write_audit_log(payload: dict[str, Any]):
    token = str(payload.get("token", ""))
    message = taint(f"received token={token}", source="http.body:token")
    return log_sink.write(message)
