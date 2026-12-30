from db_client import get_account
import allure
from core.response_specs import ResponseSpecs
import pytest
import api
from models import DepositResponse


@allure.feature("Депозит")
@allure.story("Успешное пополнение счёта")
@allure.title("Пополнение счёта на {amount}")
@pytest.mark.parametrize("amount", [1000, 5000, 9000])
def test_deposit_valid_amounts(user_headers, account_id, amount):
    with allure.step(f"Пополняем счёт на {amount}"):
        response = api.deposit(user_headers, account_id, amount)

    with allure.step("Проверяем статус-код ответа"):
        ResponseSpecs.check_status_code(response, 200)

    with allure.step("Проверяем данные ответа"):
        deposit_response = DepositResponse.model_validate(response.json())
        assert deposit_response.id == account_id
        assert deposit_response.balance == amount

    with allure.step("Проверяем баланс через GET-запрос"):
        account_response = api.get_account(user_headers, account_id)
        assert account_response.status_code == 200

        account_data = account_response.json()
        assert account_data["balance"] == amount

    with allure.step("Проверяем баланс в базе данных"):
        account_from_db = get_account(account_id)

        assert account_from_db is not None
        assert account_from_db["balance"] == amount


@allure.feature("Депозит")
@allure.story("Отклонение некорректной суммы")
@allure.title("Отказ при пополнении на {amount}")
@pytest.mark.parametrize("amount", [999, 9001])
def test_deposit_invalid_amounts(user_headers, account_id, amount):

    with allure.step("Получаем исходный баланс из БД"):
        account_before = get_account(account_id)
        assert account_before is not None

    with allure.step(f"Пытаемся пополнить счёт на {amount}"):
        response = api.deposit(user_headers, account_id, amount)

    with allure.step("Проверяем отказ банка"):
        assert response.status_code == 400

    with allure.step("Проверяем, что баланс не изменился"):
        account_after = get_account(account_id)
        assert account_after is not None
        assert account_after["balance"] == account_before["balance"]