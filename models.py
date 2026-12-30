from typing import Annotated
from creation_rules import CreationRule
from pydantic import BaseModel


class DepositRequest(BaseModel):
    accountId: int
    amount: int

class DepositResponse(BaseModel):
    id: int
    balance: int

class TransferRequest(BaseModel):
    fromAccountId: int
    toAccountId: int
    amount: int

class CreateUserRequest(BaseModel):
    username: Annotated[
        str,
        CreationRule(regex=r"user[a-z]{3}[0-9]{4}")
    ]
    password: str
    role: str

class CreditRequest(BaseModel):
    accountId: int
    amount: int
    termMonths: int

class RepayCreditRequest(BaseModel):
    creditId: int
    accountId: int
    amount: int

