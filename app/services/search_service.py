from app.repositories.user_repo import UserRepository
from app.utils.taint import Tainted
from app.utils.wrappers import decorate_keyword

repo = UserRepository()


def search_users_hard(keyword: Tainted):
    wrapped = decorate_keyword(keyword)
    return repo.search_by_name_hard(wrapped)
