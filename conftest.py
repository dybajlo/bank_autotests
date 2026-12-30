from collections.abc import Generator

import pytest

from config import ADMIN_USERNAME, ADMIN_PASSWORD, BASE_URL
from core.api_manager import ApiManager
from foundation.models.request_models import (
    CreateUserRequest,
    DepositRequest,
    CreditRequest,
)
from generators.model_generator import RandomModelGenerator


@pytest.fixture(scope="session")
def api_manager() -> ApiManager:
    return ApiManager(BASE_URL)


@pytest.fixture(scope="session")
def random_model_generator() -> RandomModelGenerator:
    return RandomModelGenerator()


def make_headers(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


def login_and_get_headers(
    username: str,
    password: str,
    api_manager: ApiManager
) -> dict[str, str]:
    token = api_manager.auth.login(
        username=username,
        password=password
    )
    return make_headers(token)


@pytest.fixture(scope="session")
def admin_headers(api_manager: ApiManager) -> dict[str, str]:
    return login_and_get_headers(
        ADMIN_USERNAME,
        ADMIN_PASSWORD,
        api_manager
    )


@pytest.fixture(scope="session")
def created_user_ids(
    api_manager: ApiManager,
    admin_headers: dict[str, str]
) -> Generator[list[int], None, None]:
    user_ids: list[int] = []
    yield user_ids

    errors: list[str] = []

    for user_id in reversed(user_ids):
        try:
            response = api_manager.admin.delete_user(
                headers=admin_headers,
                user_id=user_id
            )
            assert response.status_code == 200, (
                f"Не удалось удалить пользователя {user_id}. "
                f"HTTP {response.status_code}"
            )
        except Exception as error:
            errors.append(f"Пользователь {user_id}: {error}")

    assert not errors, "Ошибки очистки:\n" + "\n".join(errors)


def register_user(
    admin_headers: dict[str, str],
    role: str,
    api_manager: ApiManager,
    created_user_ids: list[int],
    random_model_generator: RandomModelGenerator
) -> dict[str, str]:
    user_data = random_model_generator.generate(CreateUserRequest)
    user_data.role = role

    user = api_manager.admin.create_user(
        headers=admin_headers,
        data=user_data
    )

    created_user_ids.append(user.id)

    return login_and_get_headers(
        user_data.username,
        user_data.password,
        api_manager
    )


@pytest.fixture
def user_headers(
    admin_headers: dict[str, str],
    api_manager: ApiManager,
    created_user_ids: list[int],
    random_model_generator: RandomModelGenerator
) -> dict[str, str]:
    return register_user(
        admin_headers,
        "ROLE_USER",
        api_manager,
        created_user_ids,
        random_model_generator
    )


@pytest.fixture
def other_user_headers(
    admin_headers: dict[str, str],
    api_manager: ApiManager,
    created_user_ids: list[int],
    random_model_generator: RandomModelGenerator
) -> dict[str, str]:
    return register_user(
        admin_headers,
        "ROLE_USER",
        api_manager,
        created_user_ids,
        random_model_generator
    )


@pytest.fixture
def credit_user_headers(
    admin_headers: dict[str, str],
    api_manager: ApiManager,
    created_user_ids: list[int],
    random_model_generator: RandomModelGenerator
) -> dict[str, str]:
    return register_user(
        admin_headers,
        "ROLE_CREDIT_SECRET",
        api_manager,
        created_user_ids,
        random_model_generator
    )


@pytest.fixture
def account_id(
    user_headers: dict[str, str],
    api_manager: ApiManager
) -> int:
    account = api_manager.user.create_account(user_headers)
    return account.id


@pytest.fixture
def two_accounts(
    user_headers: dict[str, str],
    api_manager: ApiManager
) -> tuple[int, int]:
    first_account = api_manager.user.create_account(user_headers)
    second_account = api_manager.user.create_account(user_headers)

    api_manager.user.deposit(
        headers=user_headers,
        data=DepositRequest(
            accountId=first_account.id,
            amount=5000
        )
    )

    return first_account.id, second_account.id


@pytest.fixture
def credit_account_id(
    credit_user_headers: dict[str, str],
    api_manager: ApiManager
) -> int:
    account = api_manager.user.create_account(credit_user_headers)
    return account.id


@pytest.fixture
def credit_id(
    credit_user_headers: dict[str, str],
    credit_account_id: int,
    api_manager: ApiManager
) -> int:
    credit = api_manager.user.request_credit(
        headers=credit_user_headers,
        data=CreditRequest(
            accountId=credit_account_id,
            amount=5000,
            termMonths=12
        )
    )
    return credit.creditId