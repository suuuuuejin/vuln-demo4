from fastapi import APIRouter, Query
from app.services.file_service import view_file_bad, view_file_safe
from app.utils.taint import taint

router = APIRouter(prefix="/files")


@router.get("/view")
def view_file(path: str = Query(default="report.txt")):
    return view_file_bad(taint(path, source="http.query:path"))


@router.get("/view-safe")
def view_file_safe_route(path: str = Query(default="report.txt")):
    return view_file_safe(path)
