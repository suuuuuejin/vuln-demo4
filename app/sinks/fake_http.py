from dataclasses import asdict, dataclass
from app.utils.taint import Tainted


@dataclass
class SinkEvent:
    sink: str
    payload: str
    source: str | None
    sanitized: bool


class FakeHttpClient:
    def __init__(self):
        self.events: list[SinkEvent] = []

    def fetch(self, url: str | Tainted):
        if isinstance(url, Tainted):
            event = SinkEvent(
                sink="outbound_http",
                payload=url.value,
                source=url.source,
                sanitized=url.sanitized,
            )
        else:
            event = SinkEvent(
                sink="outbound_http",
                payload=url,
                source=None,
                sanitized=True,
            )
        self.events.append(event)
        return {"ok": True, "event": asdict(event), "note": "no real HTTP request performed"}
