from foundation.validate_crud_requester import ValidateCrudRequester


class BaseSteps:

    def __init__(self, requester: ValidateCrudRequester) -> None:
        self.requester: ValidateCrudRequester = requester