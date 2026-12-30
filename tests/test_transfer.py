import allure

from db_client import get_account
from core.api_manager import ApiManager
from foundation.models.request_models import (
    TransferRequest,
    ValidTransferRequest,
)
from generators.model_generator import RandomModelGenerator


@allure.feature("Перевод")
@allure.story("Успешный перевод")
def test_transfer_positive(
    api_manager: ApiManager,
    user_headers: dict[str, str],
    two_accounts: tuple[int, int],
    random_model_generator: RandomModelGenerator
) -> None:
    from_id, to_id = two_accounts

    generated_data = random_model_generator.generate(
        ValidTransferRequest
    )

    amount = generated_data.amount

    transfer_data = TransferRequest(
        fromAccountId=from_id,
        toAccountId=to_id,
        amount=amount
    )

    response = api_manager.user.transfer(
        headers=user_headers,
        data=transfer_data
    )

    expected_from_balance = 5000 - amount

    assert response.fromAccountBalance == expected_from_balance, (
        f"Баланс отправителя в ответе должен быть "
        f"{expected_from_balance}, получено "
        f"{response.fromAccountBalance}"
    )

    from_account = get_account(from_id)
    to_account = get_account(to_id)

    assert from_account is not None, (
        f"Счёт отправителя {from_id} не найден в БД"
    )
    assert to_account is not None, (
        f"Счёт получателя {to_id} не найден в БД"
    )

    assert from_account["balance"] == expected_from_balance, (
        f"Баланс отправителя в БД должен быть "
        f"{expected_from_balance}, получено "
        f"{from_account['balance']}"
    )
    assert to_account["balance"] == amount, (
        f"Баланс получателя в БД должен быть "
        f"{amount}, получено {to_account['balance']}"
    )


@allure.feature("Перевод")
@allure.story("Отклонение перевода ниже минимума")
def test_transfer_below_minimum(
    api_manager: ApiManager,
    user_headers: dict[str, str],
    two_accounts: tuple[int, int]
) -> None:
    from_id, to_id = two_accounts

    from_account_before = get_account(from_id)
    to_account_before = get_account(to_id)

    assert from_account_before is not None, (
        f"Счёт {from_id} не найден в БД до перевода"
    )
    assert to_account_before is not None, (
        f"Счёт {to_id} не найден в БД до перевода"
    )

    api_manager.user.transfer(
        headers=user_headers,
        data=TransferRequest(
            fromAccountId=from_id,
            toAccountId=to_id,
            amount=499
        ),
        expected_status=400
    )

    from_account_after = get_account(from_id)
    to_account_after = get_account(to_id)

    assert from_account_after is not None, (
        f"Счёт {from_id} не найден в БД после перевода"
    )
    assert to_account_after is not None, (
        f"Счёт {to_id} не найден в БД после перевода"
    )

    assert from_account_before["balance"] == from_account_after["balance"], (
        "Баланс отправителя изменился после отклонённого перевода"
    )
    assert to_account_before["balance"] == to_account_after["balance"], (
        "Баланс получателя изменился после отклонённого перевода"
    )