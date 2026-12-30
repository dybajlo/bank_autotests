import allure

from db_client import get_account
from core.api_manager import ApiManager
from foundation.models.request_models import TransferRequest


@allure.feature("Перевод")
@allure.story("Успешный перевод")
def test_transfer_positive(
    api_manager: ApiManager,
    user_headers: dict[str, str],
    two_accounts: tuple[int, int]
) -> None:
    from_id, to_id = two_accounts

    response = api_manager.user.transfer(
        headers=user_headers,
        data=TransferRequest(
            fromAccountId=from_id,
            toAccountId=to_id,
            amount=1000
        )
    )

    assert response.fromAccountBalance == 4000, (
        f"Баланс отправителя в ответе должен быть 4000, "
        f"получили {response.fromAccountBalance}"
    )

    from_account = get_account(from_id)
    to_account = get_account(to_id)

    assert from_account is not None, (
        f"Счёт отправителя {from_id} не найден в БД"
    )
    assert to_account is not None, (
        f"Счёт получателя {to_id} не найден в БД"
    )

    assert from_account["balance"] == 4000, (
        f"Баланс отправителя в БД должен быть 4000, "
        f"получили {from_account['balance']}"
    )
    assert to_account["balance"] == 1000, (
        f"Баланс получателя в БД должен быть 1000, "
        f"получили {to_account['balance']}"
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