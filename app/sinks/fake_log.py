from dataclasses import asdict, dataclass
from app.utils.taint import Tainted


@dataclass
class SinkEvent:
    sink: str
    payload: str
    source: str | None
    sanitized: bool


class FakeLogger:
    def __init__(self):
        self.events: list[SinkEvent] = []

    def write(self, message: str | Tainted):
        if isinstance(message, Tainted):
            event = SinkEvent(
                sink="application_log",
                payload=message.value,
                source=message.source,
                sanitized=message.sanitized,
            )
        else:
            event = SinkEvent(
                sink="application_log",
                payload=message,
                source=None,
                sanitized=True,
            )
        self.events.append(event)
        return {"ok": True, "event": asdict(event), "note": "log event recorded only in memory"}
