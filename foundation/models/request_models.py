from typing import Annotated

from pydantic import BaseModel, Field

from generators.creation_rule import CreationRule


class LoginRequest(BaseModel):
    username: str
    password: str


class DepositRequest(BaseModel):
    accountId: int
    amount: int


class ValidDepositRequest(BaseModel):
    accountId: int
    amount: int = Field(ge=1000, le=9000)


class TransferRequest(BaseModel):
    fromAccountId: int
    toAccountId: int
    amount: int


class ValidTransferRequest(BaseModel):
    fromAccountId: int
    toAccountId: int
    amount: int = Field(ge=500, le=5000)


class CreateUserRequest(BaseModel):
    username: Annotated[
        str,
        CreationRule(regex=r"user[a-z]{3}[0-9]{4}")
    ]
    password: Annotated[
        str,
        CreationRule(regex=r"Pas!sw0rd1")
    ]
    role: str


class CreditRequest(BaseModel):
    accountId: int
    amount: int
    termMonths: int


class ValidCreditRequest(BaseModel):
    accountId: int
    amount: int = Field(ge=5000, le=15000)
    termMonths: int = Field(ge=12, le=12)


class RepayCreditRequest(BaseModel):
    creditId: int
    accountId: int
    amount: int