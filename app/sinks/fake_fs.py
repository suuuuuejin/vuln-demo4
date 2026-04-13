from dataclasses import asdict, dataclass
from app.utils.taint import Tainted


@dataclass
class SinkEvent:
    sink: str
    payload: str
    source: str | None
    sanitized: bool


class FakeFs:
    def __init__(self):
        self.events: list[SinkEvent] = []

    def read(self, path: str | Tainted):
        if isinstance(path, Tainted):
            event = SinkEvent(
                sink="file_read",
                payload=path.value,
                source=path.source,
                sanitized=path.sanitized,
            )
        else:
            event = SinkEvent(
                sink="file_read",
                payload=path,
                source=None,
                sanitized=True,
            )
        self.events.append(event)
        return {"ok": True, "event": asdict(event), "contents": "<simulated file contents>"}
