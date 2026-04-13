from dataclasses import asdict, dataclass
from app.utils.taint import Tainted


@dataclass
class SinkEvent:
    sink: str
    payload: str
    source: str | None
    sanitized: bool


class FakeSqlExecutor:
    def __init__(self):
        self.events: list[SinkEvent] = []

    def execute(self, query: str | Tainted):
        if isinstance(query, Tainted):
            event = SinkEvent(
                sink="sql_execution",
                payload=query.value,
                source=query.source,
                sanitized=query.sanitized,
            )
        else:
            event = SinkEvent(
                sink="sql_execution",
                payload=query,
                source=None,
                sanitized=True,
            )
        self.events.append(event)
        return {"ok": True, "event": asdict(event), "note": "no real database call performed"}
