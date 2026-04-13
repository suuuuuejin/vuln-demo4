from dataclasses import asdict, dataclass
from app.utils.taint import Tainted


@dataclass
class SinkEvent:
    sink: str
    payload: str
    source: str | None
    sanitized: bool


class FakeExec:
    def __init__(self):
        self.events: list[SinkEvent] = []

    def run(self, cmd: str | Tainted):
        if isinstance(cmd, Tainted):
            event = SinkEvent(
                sink="process_exec",
                payload=cmd.value,
                source=cmd.source,
                sanitized=cmd.sanitized,
            )
        else:
            event = SinkEvent(
                sink="process_exec",
                payload=cmd,
                source=None,
                sanitized=True,
            )
        self.events.append(event)
        return {"ok": True, "event": asdict(event), "note": "no real command executed"}
