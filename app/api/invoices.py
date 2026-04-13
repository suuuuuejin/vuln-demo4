from fastapi import APIRouter
from app.services.invoice_service import get_invoice_for_user_bad, get_invoice_for_user_safe

router = APIRouter(prefix="/invoices")


@router.get("/{invoice_id}")
def get_invoice(invoice_id: str, current_user_id: str):
    return get_invoice_for_user_bad(invoice_id, current_user_id)


@router.get("/{invoice_id}/safe")
def get_invoice_safe(invoice_id: str, current_user_id: str):
    return get_invoice_for_user_safe(invoice_id, current_user_id)
