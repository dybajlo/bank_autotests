
import allure

from core.api_manager import ApiManager
from foundation.models.request_models import (
    DepositRequest,
    ValidDepositRequest,
    TransferRequest,
    ValidTransferRequest,
)
from generators.model_generator import RandomModelGenerator
from helpers.calculations import calculate_expected_balance


@allure.feature("История операций")
@allure.story("История пополнения")
@allure.title("Пополнение счёта на допустимую сумму")
def test_deposit_updates_balance(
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


@allure.feature("История операций")
@allure.story("История перевода")
@allure.title("Успешный перевод между счетами")
def test_transfer_moves_money(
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

    transfer_response = api_manager.user.transfer(
        headers=user_headers,
        data=TransferRequest(
            fromAccountId=from_id,
            toAccountId=to_id,
            amount=amount
        )
    )

    assert transfer_response.fromAccountId == from_id
    assert transfer_response.toAccountId == to_id
    assert transfer_response.fromAccountBalance == calculate_expected_balance(
        5000,
        amount
    )


@allure.feature("Безопасность")
@allure.story("Доступ к чужому счёту")
@allure.title("Пользователь не может просматривать чужой счёт")
def test_cannot_view_foreign_account(
    api_manager: ApiManager,
    other_user_headers: dict[str, str],
    account_id: int
) -> None:
    api_manager.user.get_foreign_transactions(
        headers=other_user_headers,
        account_id=account_id
    )
