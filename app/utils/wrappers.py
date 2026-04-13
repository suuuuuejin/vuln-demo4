from app.utils.taint import Tainted



def decorate_keyword(v: Tainted) -> Tainted:
    return Tainted(
        value=v.value.strip(),
        source=v.source,
        sanitized=v.sanitized,
    )
