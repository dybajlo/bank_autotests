from foundation.validate_crud_requester import ValidateCrudRequester
from steps.auth_steps import AuthSteps
from steps.user_steps import UserSteps
from steps.admin_steps import AdminSteps


class ApiManager:

    def __init__(self, base_url: str) -> None:
        self.requester: ValidateCrudRequester = ValidateCrudRequester(base_url)

        self.auth: AuthSteps = AuthSteps(self.requester)
        self.user: UserSteps = UserSteps(self.requester)
        self.admin: AdminSteps = AdminSteps(self.requester)