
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

    user = api_manager.admin.create_user(
        headers=admin_headers,
        data=user_data
    )

    try:
        assert user.id > 0

        token = api_manager.auth.login(
            username=username,
            password=user_data.password
        )

        assert token

        user_headers = {
            "Authorization": f"Bearer {token}"
        }

        account = api_manager.user.create_account(
            headers=user_headers
        )

        assert account.id > 0

    finally:
        api_manager.admin.delete_user(
            headers=admin_headers,
            user_id=user.id
        )
