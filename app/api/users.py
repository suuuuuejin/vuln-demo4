from fastapi import APIRouter, Query
from app.repositories.user_repo import UserRepository
from app.services.search_service import search_users_hard
from app.utils.taint import taint

router = APIRouter(prefix="/users")
repo = UserRepository()


@router.get("/search")
def search_users(q: str = Query(default="")):
    user_input = taint(q, source="http.query:q")
    return repo.search_by_name_bad(user_input)


@router.get("/search-safe")
def search_users_safe(q: str = Query(default="")):
    return repo.search_by_name_good(q)


@router.get("/search-hard")
def search_users_hard_route(q: str = Query(default="")):
    user_input = taint(q, source="http.query:q")
    return search_users_hard(user_input)
