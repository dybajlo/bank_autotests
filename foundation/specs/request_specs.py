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

    DEPOSIT = Endpoint(
        path="/account/deposit",
        method="POST",
        request_model=DepositRequest,
        response_model=DepositResponse
    )

    TRANSFER = Endpoint(
        path="/account/transfer",
        method="POST",
        request_model=TransferRequest,
        response_model=TransferResponse
    )

    CREATE_ACCOUNT = Endpoint(
        path="/account/create",
        method="POST",
        response_model=CreateAccountResponse
    )

    CREATE_USER = Endpoint(
        path="/admin/create",
        method="POST",
        request_model=CreateUserRequest,
        response_model=CreateUserResponse
    )

    TRANSACTIONS = Endpoint(
        path="/account/transactions/{account_id}",
        method="GET",
        response_model=AccountResponse
    )

    LOGIN = Endpoint(
        path="/auth/token/login",
        method="POST",
        response_model=LoginResponse
    )

    REQUEST_CREDIT = Endpoint(
        path="/credit/request",
        method="POST",
        request_model=CreditRequest,
        response_model=CreditResponse
    )

    REPAY_CREDIT = Endpoint(
        path="/credit/repay",
        method="POST",
        request_model=RepayCreditRequest,
        response_model=RepayCreditResponse
    )

    DELETE_USER = Endpoint(
        path="/admin/users/{id}",
        method="DELETE"
    )