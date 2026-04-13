from app.utils.taint import Tainted, sanitize


ALLOWED_TASKS = {
    "reindex": "python jobs/reindex.py",
    "sync-users": "python jobs/sync_users.py",
}


def allowlisted_task(task: str) -> Tainted:
    command = ALLOWED_TASKS.get(task, "python jobs/noop.py")
    return sanitize(Tainted(value=command, source="allowlist", sanitized=False))
