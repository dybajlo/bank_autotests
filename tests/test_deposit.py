
import allure
import pytest

from db_client import get_account
from core.api_manager import ApiManager
from foundation.models.request_models import (
    DepositRequest,
    ValidDepositRequest,
)
from generators.model_generator import RandomModelGenerator


@allure.feature("Депозит")
@allure.story("Успешное пополнение счёта")
@allure.title("Пополнение счёта случайной допустимой суммой")
def test_deposit_valid_amount(
    api_manager: ApiManager,
    user_headers: dict[str, str],
    account_id: int,
    random_model_generator: RandomModelGenerator
) -> None:
    generated_data = random_model_generator.generate(
        ValidDepositRequest
    )

    amount = generated_data.amount

    deposit_response = api_manager.user.deposit(
        headers=user_headers,
        data=DepositRequest(
            accountId=account_id,
            amount=amount
        )
    )

    assert deposit_response.id == account_id
    assert deposit_response.balance == amount


@allure.feature("Депозит")
@allure.story("Отклонение некорректной суммы")
@allure.title("Отказ при пополнении на {amount}")
@pytest.mark.parametrize("amount", [999, 9001])
def test_deposit_invalid_amounts(
    api_manager: ApiManager,
    user_headers: dict[str, str],
    account_id: int,
    amount: int
) -> None:
    account_before = get_account(account_id)

    assert account_before is not None

    api_manager.user.deposit_invalid(
        headers=user_headers,
        data=DepositRequest(
            accountId=account_id,
            amount=amount
        )
    )

    account_after = get_account(account_id)

    assert account_after is not None
    assert account_after["balance"] == account_before["balance"]
