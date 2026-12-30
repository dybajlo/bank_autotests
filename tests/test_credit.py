import pytest
import allure

from db_client import get_credit
from core.api_manager import ApiManager
from foundation.models.request_models import (
    CreditRequest,
    ValidCreditRequest,
    RepayCreditRequest,
)
from generators.model_generator import RandomModelGenerator


@allure.feature("Кредит")
@allure.story("Успешное оформление кредита")
@allure.title("Оформление кредита с валидными данными")
def test_credit_request_valid_amount(
    api_manager: ApiManager,
    credit_user_headers: dict[str, str],
    credit_account_id: int,
    random_model_generator: RandomModelGenerator
) -> None:
    generated_data = random_model_generator.generate(
        ValidCreditRequest
    )

    amount = generated_data.amount
    term_months = generated_data.termMonths

    credit = api_manager.user.request_credit(
        headers=credit_user_headers,
        data=CreditRequest(
            accountId=credit_account_id,
            amount=amount,
            termMonths=term_months
        )
    )

    assert credit.amount == amount, (
        f"Размер кредита должен быть {amount}, "
        f"получили {credit.amount}"
    )
    assert credit.termMonths == term_months, (
        f"Срок кредита должен быть {term_months} месяцев, "
        f"получили {credit.termMonths}"
    )
    assert credit.creditId > 0, (
        f"Некорректный ID кредита: {credit.creditId}"
    )

    credit_from_db = get_credit(credit.creditId)

    assert credit_from_db is not None, (
        f"Кредит {credit.creditId} не найден в БД"
    )
    assert credit_from_db["account_id"] == credit_account_id, (
        "Кредит привязан к неправильному счёту"
    )
    assert credit_from_db["amount"] == amount, (
        f"Сумма кредита в БД должна быть {amount}, "
        f"получили {credit_from_db['amount']}"
    )
    assert credit_from_db["term_months"] == term_months, (
        f"Срок кредита в БД должен быть {term_months} месяцев, "
        f"получили {credit_from_db['term_months']}"
    )
    assert credit_from_db["balance"] == -amount, (
        f"Остаток кредита должен быть {-amount}, "
        f"получили {credit_from_db['balance']}"
    )


@allure.feature("Кредит")
@allure.story("Отклонение некорректной суммы")
@allure.title("Отказ при запросе кредита на {amount}")
@pytest.mark.parametrize("amount", [4999, 15001])
def test_credit_request_invalid_amount(
    api_manager: ApiManager,
    credit_user_headers: dict[str, str],
    credit_account_id: int,
    amount: int
) -> None:
    api_manager.user.request_credit(
        headers=credit_user_headers,
        data=CreditRequest(
            accountId=credit_account_id,
            amount=amount,
            termMonths=12
        ),
        expected_status=400
    )


@allure.feature("Кредит")
@allure.story("Полное погашение кредита")
@allure.title("Успешное погашение кредита")
def test_credit_repay_positive(
    api_manager: ApiManager,
    credit_user_headers: dict[str, str],
    credit_account_id: int,
    credit_id: int
) -> None:
    credit_before = get_credit(credit_id)

    assert credit_before is not None, (
        f"Кредит {credit_id} не найден в БД до погашения"
    )
    assert credit_before["balance"] == -5000, (
        f"Исходный остаток должен быть -5000, "
        f"получили {credit_before['balance']}"
    )

    repay_response = api_manager.user.repay_credit(
        headers=credit_user_headers,
        data=RepayCreditRequest(
            creditId=credit_id,
            accountId=credit_account_id,
            amount=5000
        )
    )

    assert repay_response.creditId == credit_id, (
        f"ID кредита должен быть {credit_id}, "
        f"получили {repay_response.creditId}"
    )
    assert repay_response.amountDeposited == 5000, (
        f"Должно быть погашено 5000, "
        f"получили {repay_response.amountDeposited}"
    )

    credit_after = get_credit(credit_id)

    assert credit_after is not None, (
        f"Кредит {credit_id} не найден в БД после погашения"
    )
    assert credit_after["balance"] == 0, (
        f"Остаток после погашения должен быть 0, "
        f"получили {credit_after['balance']}"
    )


@allure.feature("Кредит")
@allure.story("Отклонение частичного погашения")
@allure.title("Отказ при частичном погашении кредита")
def test_credit_repay_partial(
    api_manager: ApiManager,
    credit_user_headers: dict[str, str],
    credit_account_id: int,
    credit_id: int
) -> None:
    credit_before = get_credit(credit_id)

    assert credit_before is not None, (
        f"Кредит {credit_id} не найден в БД до погашения"
    )
    assert credit_before["balance"] == -5000, (
        f"Исходный остаток кредита должен быть -5000, "
        f"получили {credit_before['balance']}"
    )

    api_manager.user.repay_credit(
        headers=credit_user_headers,
        data=RepayCreditRequest(
            creditId=credit_id,
            accountId=credit_account_id,
            amount=1000
        ),
        expected_status=422
    )

    credit_after = get_credit(credit_id)

    assert credit_after is not None, (
        f"Кредит {credit_id} не найден в БД после погашения"
    )
    assert credit_after["balance"] == credit_before["balance"], (
        "Остаток кредита изменился после отклонённого частичного погашения"
    )