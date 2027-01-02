
from sqlalchemy import create_engine, text
from sqlalchemy.engine import RowMapping

from config import DATABASE_URL


engine = create_engine(DATABASE_URL)


def get_account(account_id: int) -> RowMapping | None:
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT * FROM account WHERE id = :account_id"),
            {"account_id": account_id}
        )

        return result.mappings().first()


def get_credit(credit_id: int) -> RowMapping | None:
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT * FROM credit WHERE id = :credit_id"),
            {"credit_id": credit_id}
        )

        return result.mappings().first()
