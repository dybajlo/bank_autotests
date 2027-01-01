
from foundation.endpoint import Endpoint

from foundation.models.request_models import (
    CreateUserRequest,
    CreditRequest,
    DepositRequest,
    RepayCreditRequest,
    TransferRequest,
)

from foundation.models.response_models import (
    AccountResponse,
    CreateAccountResponse,
    CreateUserResponse,
    CreditResponse,
    DepositResponse,
    LoginResponse,
    RepayCreditResponse,
    TransferResponse,
)


class RequestSpecs:

    HEADERS = {
        "Content-Type": "application/json"
    }

    DEPOSIT = Endpoint(
        path="/account/deposit",
        method="POST",
        request_model=DepositRequest,
        response_model=DepositResponse,
        expected_status=200
    )

    DEPOSIT_INVALID = Endpoint(
        path="/account/deposit",
        method="POST",
        request_model=DepositRequest,
        expected_status=400
    )

    TRANSFER = Endpoint(
        path="/account/transfer",
        method="POST",
        request_model=TransferRequest,
        response_model=TransferResponse,
        expected_status=200
    )

    TRANSFER_INVALID = Endpoint(
        path="/account/transfer",
        method="POST",
        request_model=TransferRequest,
        expected_status=400
    )

    CREATE_ACCOUNT = Endpoint(
        path="/account/create",
        method="POST",
        response_model=CreateAccountResponse,
        expected_status=201
    )

    CREATE_USER = Endpoint(
        path="/admin/create",
        method="POST",
        request_model=CreateUserRequest,
        response_model=CreateUserResponse,
        expected_status=200
    )

    TRANSACTIONS = Endpoint(
        path="/account/transactions/{account_id}",
        method="GET",
        response_model=AccountResponse,
        expected_status=200
    )

    FOREIGN_TRANSACTIONS = Endpoint(
        path="/account/transactions/{account_id}",
        method="GET",
        expected_status=404
    )

    LOGIN = Endpoint(
        path="/auth/token/login",
        method="POST",
        response_model=LoginResponse,
        expected_status=200
    )

    REQUEST_CREDIT = Endpoint(
        path="/credit/request",
        method="POST",
        request_model=CreditRequest,
        response_model=CreditResponse,
        expected_status=201
    )

    REQUEST_CREDIT_INVALID = Endpoint(
        path="/credit/request",
        method="POST",
        request_model=CreditRequest,
        expected_status=400
    )

    REPAY_CREDIT = Endpoint(
        path="/credit/repay",
        method="POST",
        request_model=RepayCreditRequest,
        response_model=RepayCreditResponse,
        expected_status=200
    )

    REPAY_CREDIT_PARTIAL = Endpoint(
        path="/credit/repay",
        method="POST",
        request_model=RepayCreditRequest,
        expected_status=422
    )

    DELETE_USER = Endpoint(
        path="/admin/users/{id}",
        method="DELETE",
        expected_status=200
    )
