from requesters.requester import Requester
from core.request_specs import RequestSpecs

class AdminRequester(Requester):
    def create_user(self, admin_headers, user_data):
        return self.post(
            endpoint=RequestSpecs.CREATE_USER_ENDPOINT,
            headers=admin_headers,
            data=user_data.model_dump()
        )

    def delete_user(self, admin_headers, user_id):
        endpoint = RequestSpecs.DELETE_USER_ENDPOINT.format(id=user_id)

        return self.delete(
            endpoint=endpoint,
            headers=admin_headers
        )