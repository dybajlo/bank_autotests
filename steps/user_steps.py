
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
        data: DepositRequest
    ) -> DepositResponse:
        return self.requester.post(
            endpoint=RequestSpecs.DEPOSIT,
            headers=headers,
            data=data
        )

    def deposit_invalid(
        self,
        headers: dict[str, str],
        data: DepositRequest
    ):
        return self.requester.post(
            endpoint=RequestSpecs.DEPOSIT_INVALID,
            headers=headers,
            data=data
        )

    def transfer(
        self,
        headers: dict[str, str],
        data: TransferRequest
    ) -> TransferResponse:
        return self.requester.post(
            endpoint=RequestSpecs.TRANSFER,
            headers=headers,
            data=data
        )

    def transfer_invalid(
        self,
        headers: dict[str, str],
        data: TransferRequest
    ):
        return self.requester.post(
            endpoint=RequestSpecs.TRANSFER_INVALID,
            headers=headers,
            data=data
        )

    def create_account(
        self,
        headers: dict[str, str]
    ) -> CreateAccountResponse:
        return self.requester.post(
            endpoint=RequestSpecs.CREATE_ACCOUNT,
            headers=headers
        )

    def get_transactions(
        self,
        headers: dict[str, str],
        account_id: int
    ) -> AccountResponse:
        endpoint = replace(
            RequestSpecs.TRANSACTIONS,
            path=RequestSpecs.TRANSACTIONS.path.format(
                account_id=account_id
            )
        )

        return self.requester.get(
            endpoint=endpoint,
            headers=headers
        )

    def get_foreign_transactions(
        self,
        headers: dict[str, str],
        account_id: int
    ):
        endpoint = replace(
            RequestSpecs.FOREIGN_TRANSACTIONS,
            path=RequestSpecs.FOREIGN_TRANSACTIONS.path.format(
                account_id=account_id
            )
        )

        return self.requester.get(
            endpoint=endpoint,
            headers=headers
        )

    def request_credit(
        self,
        headers: dict[str, str],
        data: CreditRequest
    ) -> CreditResponse:
        return self.requester.post(
            endpoint=RequestSpecs.REQUEST_CREDIT,
            headers=headers,
            data=data
        )

    def request_credit_invalid(
        self,
        headers: dict[str, str],
        data: CreditRequest
    ):
        return self.requester.post(
            endpoint=RequestSpecs.REQUEST_CREDIT_INVALID,
            headers=headers,
            data=data
        )

    def repay_credit(
        self,
        headers: dict[str, str],
        data: RepayCreditRequest
    ) -> RepayCreditResponse:
        return self.requester.post(
            endpoint=RequestSpecs.REPAY_CREDIT,
            headers=headers,
            data=data
        )

    def repay_credit_partial(
        self,
        headers: dict[str, str],
        data: RepayCreditRequest
    ):
        return self.requester.post(
            endpoint=RequestSpecs.REPAY_CREDIT_PARTIAL,
            headers=headers,
            data=data
        )
