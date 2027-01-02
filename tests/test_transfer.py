
import allure

from db_client import get_account
from core.api_manager import ApiManager
from foundation.models.request_models import (
    TransferRequest,
    ValidTransferRequest,
)
from generators.model_generator import RandomModelGenerator
from helpers.calculations import calculate_expected_balance


@allure.feature("Переводы")
@allure.story("Успешный перевод")
@allure.title("Успешный перевод допустимой суммы")
def test_transfer_positive(
    api_manager: ApiManager,
    user_headers: dict[str, str],
    two_accounts: tuple[int, int],
    random_model_generator: RandomModelGenerator
) -> None:
    from_account_id, to_account_id = two_accounts

    generated_data = random_model_generator.generate(
        ValidTransferRequest
    )

    amount = generated_data.amount

    transfer_response = api_manager.user.transfer(
        headers=user_headers,
        data=TransferRequest(
            fromAccountId=from_account_id,
            toAccountId=to_account_id,
            amount=amount
        )
    )

    assert transfer_response.fromAccountBalance == calculate_expected_balance(
        5000,
        amount
    )


@allure.feature("Переводы")
@allure.story("Отклонение некорректной суммы")
@allure.title("Отказ при переводе суммы ниже минимальной")
def test_transfer_below_minimum(
    api_manager: ApiManager,
    user_headers: dict[str, str],
    two_accounts: tuple[int, int]
) -> None:
    from_account_id, to_account_id = two_accounts

    from_account_before = get_account(from_account_id)
    to_account_before = get_account(to_account_id)

    assert from_account_before is not None
    assert to_account_before is not None

    api_manager.user.transfer_invalid(
        headers=user_headers,
        data=TransferRequest(
            fromAccountId=from_account_id,
            toAccountId=to_account_id,
            amount=499
        )
    )

    from_account_after = get_account(from_account_id)
    to_account_after = get_account(to_account_id)

    assert from_account_after is not None
    assert to_account_after is not None

    assert from_account_after["balance"] == from_account_before["balance"]
    assert to_account_after["balance"] == to_account_before["balance"]
