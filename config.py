
import os

from dotenv import load_dotenv


load_dotenv()


def get_required_env(name: str) -> str:
    value = os.getenv(name)

    if not value:
        raise RuntimeError(
            f"Обязательная переменная окружения {name} не найдена"
        )

    return value


BASE_URL = get_required_env("BASE_URL")
ADMIN_USERNAME = get_required_env("ADMIN_USERNAME")
ADMIN_PASSWORD = get_required_env("ADMIN_PASSWORD")
DATABASE_URL = get_required_env("DATABASE_URL")
