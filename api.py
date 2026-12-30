from requesters.account_requester import AccountRequester
from requesters.auth_requester import AuthRequester
from requesters.admin_requester import AdminRequester
from requesters.credit_requester import CreditRequester
from models import DepositRequest, TransferRequest, CreateUserRequest, CreditRequest, RepayCreditRequest
from config import BASE_URL


account_requester = AccountRequester(BASE_URL)
auth_requester = AuthRequester(BASE_URL)
admin_requester = AdminRequester(BASE_URL)
credit_requester = CreditRequester(BASE_URL)


def make_headers(token):
    return {"Authorization": f"Bearer {token}"}


def login(username, password):
    return auth_requester.login(
        username=username,
        password=password
    )


def create_user(admin_headers, username, password, role):
    user_data = CreateUserRequest(
        username=username,
        password=password,
        role=role
    )

    return admin_requester.create_user(
        admin_headers=admin_headers,
        user_data=user_data
    )


def create_account(headers):
    return account_requester.create_account(
        headers=headers
    )


def deposit(headers,account_id, amount):
    deposit_data = DepositRequest(
        accountId=account_id,
        amount=amount
    )


    return account_requester.deposit(
        headers=headers,
        deposit_data=deposit_data
    )


def transfer(headers, from_id, to_id, amount):
    transfer_data = TransferRequest(
        fromAccountId=from_id,
        toAccountId=to_id,
        amount=amount
    )


    return account_requester.transfer(
        headers=headers,
        transfer_data=transfer_data
    )


def get_account(headers, account_id):
    return account_requester.get_account(
        headers=headers,
        account_id=account_id
    )


def request_credit(headers, account_id, amount, term_months=12):
    request_credit_data = CreditRequest(
        accountId=account_id,
        amount=amount,
        termMonths=term_months
    )

    return credit_requester.request_credit(
        headers=headers,
        request_credit_data=request_credit_data
    )

def repay_credit(headers, credit_id, account_id, amount):
    repay_credit_data = RepayCreditRequest(
        creditId=credit_id,
        accountId=account_id,
        amount=amount
    )

    return credit_requester.repay_credit(
        headers=headers,
        repay_credit_data=repay_credit_data
    )
