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

    assert deposit_response.id == account_id, (
        f"ID счёта должен быть {account_id}, "
        f"получили {deposit_response.id}"
    )
    assert deposit_response.balance == amount, (
        f"Баланс должен быть {amount}, "
        f"получили {deposit_response.balance}"
    )

    account_response = api_manager.user.get_transactions(
        headers=user_headers,
        account_id=account_id
    )

    assert account_response.balance == amount, (
        f"Баланс через GET должен быть {amount}, "
        f"получили {account_response.balance}"
    )

    account_from_db = get_account(account_id)

    assert account_from_db is not None, (
        f"Счёт {account_id} не найден в БД"
    )
    assert account_from_db["balance"] == amount, (
        f"Баланс в БД должен быть {amount}, "
        f"получили {account_from_db['balance']}"
    )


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

    assert account_before is not None, (
        f"Счёт {account_id} не найден в БД до пополнения"
    )

    api_manager.user.deposit(
        headers=user_headers,
        data=DepositRequest(
            accountId=account_id,
            amount=amount
        ),
        expected_status=400
    )

    account_after = get_account(account_id)

    assert account_after is not None, (
        f"Счёт {account_id} не найден в БД после пополнения"
    )
    assert account_after["balance"] == account_before["balance"], (
        "Баланс изменился после отклонённого пополнения"
    )