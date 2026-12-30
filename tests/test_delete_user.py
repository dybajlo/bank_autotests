import uuid

import allure

from core.api_manager import ApiManager
from foundation.models.request_models import CreateUserRequest


@allure.feature("Пользователи")
@allure.story("Удаление пользователя")
@allure.title("Созданного пользователя можно удалить")
def test_delete_created_user(
    admin_headers: dict[str, str],
    api_manager: ApiManager
) -> None:
    username = f"userabc{uuid.uuid4().int % 10000:04d}"

    user_data = CreateUserRequest(
        username=username,
        password="Pas!sw0rd1",
        role="ROLE_USER"
    )

    user_id: int | None = None

    try:
        user = api_manager.admin.create_user(
            headers=admin_headers,
            data=user_data
        )

        user_id = user.id

        assert user_id > 0, (
            f"ID пользователя должен быть положительным, получено {user_id}"
        )

        token = api_manager.auth.login(
            username=username,
            password=user_data.password
        )

        assert token, "После авторизации должен быть получен токен"

        user_headers = {
            "Authorization": f"Bearer {token}"
        }

        account = api_manager.user.create_account(
            headers=user_headers
        )

        assert account.id > 0, (
            f"ID созданного счёта должен быть положительным, "
            f"получено {account.id}"
        )

    finally:
        if user_id is not None:
            api_manager.admin.delete_user(
                headers=admin_headers,
                user_id=user_id,
                expected_status=200
            )