INVOICES = {
    "inv-1001": {"id": "inv-1001", "owner_id": "user-1", "amount": 12000},
    "inv-1002": {"id": "inv-1002", "owner_id": "user-2", "amount": 44000},
}


class InvoiceRepository:
    def fetch_invoice(self, invoice_id: str):
        return INVOICES.get(invoice_id, {"id": invoice_id, "owner_id": "unknown", "amount": 0})
