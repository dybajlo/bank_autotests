
import allure

from core.api_manager import ApiManager
from foundation.models.request_models import (
    DepositRequest,
    TransferRequest,
)


@allure.feature("История операций")
@allure.story("История пополнения")
@allure.title("Пополнение отражается в истории операций")
def test_deposit_updates_balance_and_history(
    api_manager: ApiManager,
    user_headers: dict[str, str],
    account_id: int
) -> None:
    api_manager.user.deposit(
        headers=user_headers,
        data=DepositRequest(
            accountId=account_id,
            amount=5000
        )
    )

    account = api_manager.user.get_transactions(
        headers=user_headers,
        account_id=account_id
    )

    assert account.balance == 5000, (
        f"Баланс должен быть 5000, получено {account.balance}"
    )
    assert len(account.transactions) == 1, (
        f"Ожидали одну транзакцию, получили {len(account.transactions)}"
    )

    transaction = account.transactions[0]

    assert transaction.type == "deposit", (
        f"Тип операции должен быть deposit, получено {transaction.type}"
    )
    assert transaction.amount == 5000, (
        f"Сумма операции должна быть 5000, получено {transaction.amount}"
    )
    assert transaction.toAccountId == account_id, (
        f"Операция должна относиться к счёту {account_id}, "
        f"получили {transaction.toAccountId}"
    )


@allure.feature("История операций")
@allure.story("История перевода")
@allure.title("Перевод отражается в истории обоих счетов")
def test_transfer_moves_money(
    api_manager: ApiManager,
    user_headers: dict[str, str],
    two_accounts: tuple[int, int]
) -> None:
    from_id, to_id = two_accounts

    api_manager.user.transfer(
        headers=user_headers,
        data=TransferRequest(
            fromAccountId=from_id,
            toAccountId=to_id,
            amount=1000
        )
    )

    sender = api_manager.user.get_transactions(
        headers=user_headers,
        account_id=from_id
    )

    receiver = api_manager.user.get_transactions(
        headers=user_headers,
        account_id=to_id
    )

    out = next(
        (
            transaction for transaction in sender.transactions
            if transaction.type == "transfer_out"
        ),
        None
    )

    inn = next(
        (
            transaction for transaction in receiver.transactions
            if transaction.type == "transfer_in"
        ),
        None
    )

    assert out is not None, (
        f"Исходящая операция не найдена в истории счёта {from_id}"
    )
    assert inn is not None, (
        f"Входящая операция не найдена в истории счёта {to_id}"
    )

    assert out.amount == -1000, (
        f"Сумма исходящей операции должна быть -1000, "
        f"получено {out.amount}"
    )
    assert out.fromAccountId == from_id, (
        f"Счёт отправителя должен быть {from_id}, "
        f"получено {out.fromAccountId}"
    )
    assert out.toAccountId == to_id, (
        f"Счёт получателя должен быть {to_id}, "
        f"получено {out.toAccountId}"
    )

    assert inn.amount == 1000, (
        f"Сумма входящей операции должна быть 1000, "
        f"получено {inn.amount}"
    )

    assert sender.balance == 4000, (
        f"Баланс отправителя должен быть 4000, получено {sender.balance}"
    )
    assert receiver.balance == 1000, (
        f"Баланс получателя должен быть 1000, получено {receiver.balance}"
    )


@allure.feature("Безопасность")
@allure.story("Доступ к чужому счёту")
@allure.title("Пользователь не может просматривать чужой счёт")
def test_cannot_view_foreign_account(
    api_manager: ApiManager,
    other_user_headers: dict[str, str],
    account_id: int
) -> None:
    api_manager.user.get_transactions(
        headers=other_user_headers,
        account_id=account_id,
        expected_status=404
    )
