from app.sinks.fake_sql import FakeSqlExecutor
from app.utils.taint import Tainted

sql = FakeSqlExecutor()


class UserRepository:
    def search_by_name_bad(self, keyword: Tainted):
        query = Tainted(
            value=f"SELECT * FROM users WHERE name LIKE '%{keyword.value}%'",
            source=keyword.source,
            sanitized=keyword.sanitized,
        )
        return sql.execute(query)

    def search_by_name_good(self, keyword: str):
        query = "SELECT * FROM users WHERE name LIKE :keyword"
        return sql.execute(query)

    def search_by_name_hard(self, keyword: Tainted):
        built = Tainted(
            value="SELECT * FROM users WHERE nickname = '" + keyword.value + "'",
            source=keyword.source,
            sanitized=keyword.sanitized,
        )
        return sql.execute(built)
