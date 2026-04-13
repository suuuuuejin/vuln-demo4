from fastapi import HTTPException


def ensure_invoice_owner(invoice: dict, current_user_id: str):
    if invoice.get("owner_id") != current_user_id:
        raise HTTPException(status_code=403, detail="forbidden")
