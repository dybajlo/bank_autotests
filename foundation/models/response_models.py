from pydantic import BaseModel, Field


class LoginResponse(BaseModel):
    token: str


class CreateUserResponse(BaseModel):
    id: int


class CreateAccountResponse(BaseModel):
    id: int


class DepositResponse(BaseModel):
    id: int
    balance: int


class TransactionResponse(BaseModel):
    type: str
    amount: int
    fromAccountId: int | None = None
    toAccountId: int | None = None


class AccountResponse(BaseModel):
    balance: int
    transactions: list[TransactionResponse] = Field(default_factory=list)


class TransferResponse(BaseModel):
    fromAccountId: int
    toAccountId: int
    fromAccountBalance: int = Field(alias="fromAccountIdBalance")


class CreditResponse(BaseModel):
    creditId: int
    amount: int
    termMonths: int


class RepayCreditResponse(BaseModel):
    creditId: int
    amountDeposited: int