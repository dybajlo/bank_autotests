import uuid
from models import CreateUserRequest

def test_delete_created_user(admin_headers, api_manager):
    username = f"test{uuid.uuid4().hex[:8]}"

    user_data = CreateUserRequest(
        username=username,
        password="TestPassword123!",
        role="ROLE_USER"
    )

    response = api_manager.admin.create_user(
        admin_headers=admin_headers,
        user_data=user_data
    )

    print("Создание пользователя:", response.status_code)
  
    assert response.status_code == 200

    user_id = response.json()["id"]

    try:
        assert isinstance(user_id, int)

        login_response = api_manager.auth.login(
            username=username,
            password=user_data.password
        )
        assert login_response.status_code == 200

        user_token = login_response.json()["token"]
        user_headers = {"Authorization": f"Bearer {user_token}"}

        account_response = api_manager.account.create_account(
            headers=user_headers
        )
        assert account_response.status_code == 201

    finally:
        delete_response = api_manager.admin.delete_user(
            admin_headers=admin_headers,
            user_id=user_id
        )

        assert delete_response.status_code == 200