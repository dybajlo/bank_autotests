import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)


def get_account(account_id):
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT * FROM account WHERE id = :account_id"),
            {"account_id": account_id}
        )

        return result.mappings().first()


def get_credit(credit_id):
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT * FROM credit WHERE id = :credit_id"),
            {"credit_id": credit_id}
        )

        return result.mappings().first()