import allure
from core.api_manager import ApiManager
from steps.auth_steps import AuthSteps
import random
import pytest
import api
from config import ADMIN_USERNAME, ADMIN_PASSWORD, BASE_URL

@pytest.fixture(scope="session")
def api_manager():
    return ApiManager(BASE_URL)

def login_and_get_headers(username, password, api_manager):
    auth_steps = AuthSteps(api_manager)

    token = auth_steps.login(
        username=username,
        password=password
    )

    return api.make_headers(token)

@pytest.fixture(scope="session")
def created_user_ids(api_manager, admin_headers):
    user_ids = []

    yield user_ids

    errors = []

    for user_id in reversed(user_ids):
        try:
            response = api_manager.admin.delete_user(
                admin_headers=admin_headers,
                user_id=user_id
            )

            assert response.status_code == 200, (
                f"HTTP {response.status_code}"
            )

            print(f"Пользователь {user_id} удален")

        except Exception as error:
            errors.append(f"Пользователь {user_id}: {error}")

    assert not errors, (
        "Ошибки очистки:\n" + "\n".join(errors)
    )

def register_user(admin_headers, role, api_manager, created_user_ids):
    username = "user" +str(random.randint(100000, 999999))
    password = "Pas!sw0rd1"
    
    response = api.create_user(admin_headers, username, password, role)
    
    assert response.status_code == 200
    
    user_id = response.json()["id"]
    created_user_ids.append(user_id)
    
    return login_and_get_headers(username, password, api_manager)


@pytest.fixture(scope="session")
def admin_headers(api_manager):
    return login_and_get_headers(
        ADMIN_USERNAME, 
        ADMIN_PASSWORD,
        api_manager
    )

@pytest.fixture
def user_headers(admin_headers, api_manager, created_user_ids):
    return register_user(admin_headers, "ROLE_USER", api_manager, created_user_ids)

@pytest.fixture
def other_user_headers(admin_headers, api_manager, created_user_ids):
    return register_user(admin_headers, "ROLE_USER", api_manager, created_user_ids)

@pytest.fixture
def credit_user_headers(admin_headers, api_manager, created_user_ids):
    return register_user(admin_headers, "ROLE_CREDIT_SECRET", api_manager, created_user_ids)

@pytest.fixture
def account_id(user_headers):
    response = api.create_account(user_headers)
    assert response.status_code == 201
    return response.json()["id"]

@pytest.fixture
def two_accounts(user_headers):
    ids = []

    with allure.step("Создаём два банковских счёта"):
        for _ in range(2):
            response = api.create_account(user_headers)
            assert response.status_code == 201
            ids.append(response.json()["id"])

    with allure.step("Пополняем первый счёт на 5000"):
        response = api.deposit(user_headers, ids[0], 5000)
        assert response.status_code == 200

    return ids[0], ids[1]

@pytest.fixture
def credit_account_id(credit_user_headers):
    response = api.create_account(credit_user_headers)
    assert response.status_code == 201
    return response.json()["id"]

@pytest.fixture
def credit_id(credit_user_headers, credit_account_id):
    response = api.request_credit(credit_user_headers, credit_account_id, 5000)
    assert response.status_code == 201
    return response.json()["creditId"]