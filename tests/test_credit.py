
import pytest
import allure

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

    assert credit.amount == amount
    assert credit.termMonths == term_months
    assert credit.creditId > 0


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
    api_manager.user.request_credit_invalid(
        headers=credit_user_headers,
        data=CreditRequest(
            accountId=credit_account_id,
            amount=amount,
            termMonths=12
        )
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
    repay_response = api_manager.user.repay_credit(
        headers=credit_user_headers,
        data=RepayCreditRequest(
            creditId=credit_id,
            accountId=credit_account_id,
            amount=5000
        )
    )

    assert repay_response.creditId == credit_id
    assert repay_response.amountDeposited == 5000


@allure.feature("Кредит")
@allure.story("Отклонение частичного погашения")
@allure.title("Отказ при частичном погашении кредита")
def test_credit_repay_partial(
    api_manager: ApiManager,
    credit_user_headers: dict[str, str],
    credit_account_id: int,
    credit_id: int
) -> None:
    api_manager.user.repay_credit_partial(
        headers=credit_user_headers,
        data=RepayCreditRequest(
            creditId=credit_id,
            accountId=credit_account_id,
            amount=1000
        )
    )
