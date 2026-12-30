from db_client import get_credit
import allure
import api
import pytest


@allure.feature("Кредит")
@allure.story("Успешное оформление кредита")
@allure.title("Оформление кредита на {amount}")
@pytest.mark.parametrize("amount", [5000, 10000, 15000])
def test_credit_request_valid_amount(credit_user_headers, credit_account_id, amount):

    with allure.step(f"Запрашиваем кредит на {amount}"):
        response = api.request_credit(
            credit_user_headers, credit_account_id, amount, term_months=12
        )

    with allure.step("Проверяем успешный ответ API"):
        assert response.status_code == 201
        body = response.json()
        assert body["amount"] == amount
        assert body["termMonths"] == 12
        assert "creditId" in body

    with allure.step("Проверяем созданный кредит в базе данных"):
        credit_id = body["creditId"]
        credit_from_db = get_credit(credit_id)

        assert credit_from_db is not None
        assert credit_from_db["account_id"] == credit_account_id
        assert credit_from_db["amount"] == amount
        assert credit_from_db["term_months"] == 12
        assert credit_from_db["balance"] == -amount


@allure.feature("Кредит")
@allure.story("Отклонение некорректной суммы")
@allure.title("Отказ при запросе кредита на {amount}")
@pytest.mark.parametrize("amount", [4999, 15001])
def test_credit_request_invalid_amount(credit_user_headers, credit_account_id, amount):

    with allure.step(f"Запрашиваем кредит на {amount}"):
        response = api.request_credit(
            credit_user_headers, credit_account_id, amount, term_months=12
        )

    with allure.step("Проверяем отказ банка"):
        assert response.status_code == 400


@allure.feature("Кредит")
@allure.story("Полное погашение кредита")
@allure.title("Успешное погашение кредита")
def test_credit_repay_positive(credit_user_headers, credit_account_id, credit_id):

    with allure.step("Получаем исходный остаток кредита из БД"):
        credit_before = get_credit(credit_id)

    with allure.step("Выполняем полное погашение кредита"):
        response = api.repay_credit(
            credit_user_headers, credit_id, credit_account_id, 5000
        )

    with allure.step("Проверяем успешный ответ API"):
        assert response.status_code == 200
        body = response.json()
        assert body["creditId"] == credit_id
        assert body["amountDeposited"] == 5000

    with allure.step("Проверяем погашение кредита в БД"):
        credit_after = get_credit(credit_id)

        assert credit_before is not None
        assert credit_before["balance"] == -5000
        assert credit_after is not None
        assert credit_after["balance"] == 0


@allure.feature("Кредит")
@allure.story("Отклонение частичного погашения")
@allure.title("Отказ при частичном погашении кредита")
def test_credit_repay_partial(credit_user_headers, credit_account_id, credit_id):

    with allure.step("Получаем исходный остаток кредита из БД"):
        credit_before = get_credit(credit_id)

    with allure.step("Пытаемся погасить только часть кредита"):
        response = api.repay_credit(
            credit_user_headers, credit_id, credit_account_id, 1000
        )

    with allure.step("Проверяем отказ банка"):
        assert response.status_code == 422
        assert "not enough" in response.json()["error"]

    with allure.step("Проверяем, что остаток кредита не изменился"):
        credit_after = get_credit(credit_id)

        assert credit_before is not None
        assert credit_before["balance"] == -5000
        assert credit_after is not None
        assert credit_after["balance"] == credit_before["balance"]
