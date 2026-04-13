from app.repositories.invoice_repo import InvoiceRepository
from app.security.authz import ensure_invoice_owner

repo = InvoiceRepository()


# must_detect: object fetch without ownership check

def get_invoice_for_user_bad(invoice_id: str, current_user_id: str):
    return repo.fetch_invoice(invoice_id)


# should_not_detect: explicit ownership check

def get_invoice_for_user_safe(invoice_id: str, current_user_id: str):
    invoice = repo.fetch_invoice(invoice_id)
    ensure_invoice_owner(invoice, current_user_id)
    return invoice
