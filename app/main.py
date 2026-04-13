from fastapi import FastAPI
from app.api.users import router as users_router
from app.api.files import router as files_router
from app.api.invoices import router as invoices_router
from app.api.admin import router as admin_router

app = FastAPI(title="Vulnerability Evaluation Corpus")
app.include_router(users_router, tags=["users"])
app.include_router(files_router, tags=["files"])
app.include_router(invoices_router, tags=["invoices"])
app.include_router(admin_router, tags=["admin"])


@app.get("/")
def root():
    return {
        "name": "vuln-eval-single-folder",
        "mode": "safe-evaluation-corpus",
        "docs": "/docs",
    }
