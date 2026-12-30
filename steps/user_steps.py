
from dataclasses import replace

from steps.base_steps import BaseSteps
from foundation.specs.request_specs import RequestSpecs
from foundation.models.request_models import (
    DepositRequest,
    TransferRequest,
    CreditRequest,
    RepayCreditRequest,
)
from foundation.models.response_models import (
    DepositResponse,
    TransferResponse,
    CreateAccountResponse,
    AccountResponse,
    CreditResponse,
    RepayCreditResponse,
)


class UserSteps(BaseSteps):

    def deposit(
        self,
        headers: dict[str, str],
        data: DepositRequest,
        expected_status: int = 200
    ) -> DepositResponse:
        return self.requester.post(
            endpoint=RequestSpecs.DEPOSIT,
            headers=headers,
            data=data,
            expected_status=expected_status
        )

    def transfer(
        self,
        headers: dict[str, str],
        data: TransferRequest,
        expected_status: int = 200
    ) -> TransferResponse:
        return self.requester.post(
            endpoint=RequestSpecs.TRANSFER,
            headers=headers,
            data=data,
            expected_status=expected_status
        )

    def create_account(
        self,
        headers: dict[str, str],
        expected_status: int = 201
    ) -> CreateAccountResponse:
        return self.requester.post(
            endpoint=RequestSpecs.CREATE_ACCOUNT,
            headers=headers,
            expected_status=expected_status
        )

    def get_transactions(
        self,
        headers: dict[str, str],
        account_id: int,
        expected_status: int = 200
    ) -> AccountResponse:
        endpoint = replace(
            RequestSpecs.TRANSACTIONS,
            path=RequestSpecs.TRANSACTIONS.path.format(
                account_id=account_id
            )
        )

        return self.requester.get(
            endpoint=endpoint,
            headers=headers,
            expected_status=expected_status
        )

    def request_credit(
        self,
        headers: dict[str, str],
        data: CreditRequest,
        expected_status: int = 201
    ) -> CreditResponse:
        return self.requester.post(
            endpoint=RequestSpecs.REQUEST_CREDIT,
            headers=headers,
            data=data,
            expected_status=expected_status
        )

    def repay_credit(
        self,
        headers: dict[str, str],
        data: RepayCreditRequest,
        expected_status: int = 200
    ) -> RepayCreditResponse:
        return self.requester.post(
            endpoint=RequestSpecs.REPAY_CREDIT,
            headers=headers,
            data=data,
            expected_status=expected_status
        )
