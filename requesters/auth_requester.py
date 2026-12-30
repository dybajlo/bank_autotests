from requesters.requester import Requester
from core.request_specs import RequestSpecs

class AuthRequester(Requester):
    def login(self, username, password):
        return self.post(
            endpoint=RequestSpecs.LOGIN_USER_ENDPOINT,
            data={
                "username": username,
                "password": password
            }
        )