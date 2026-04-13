from dataclasses import dataclass


@dataclass
class Tainted:
    value: str
    source: str
    sanitized: bool = False



def taint(value: str, source: str) -> Tainted:
    return Tainted(value=value, source=source, sanitized=False)



def sanitize(x: Tainted | str) -> Tainted | str:
    if isinstance(x, Tainted):
        return Tainted(value=x.value, source=x.source, sanitized=True)
    return x
