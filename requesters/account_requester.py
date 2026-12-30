from requesters.requester import Requester
from core.request_specs import RequestSpecs

class AccountRequester(Requester):

    def deposit(self, headers, deposit_data):
        return self.post(
            endpoint=RequestSpecs.DEPOSIT_ENDPOINT,
            headers=headers,
            data=deposit_data.model_dump()
        )

    def transfer(self, headers, transfer_data):
        return self.post(
            endpoint=RequestSpecs.TRANSFER_ENDPOINT,
            headers=headers,
            data=transfer_data.model_dump()
        )

    def create_account(self, headers):
        return self.post(
            endpoint=RequestSpecs.CREATE_ACCOUNT_ENDPOINT,
            headers=headers,
        )

    def get_account(self, headers, account_id):
        return self.get(
            endpoint=RequestSpecs.TRANSACTIONS_ENDPOINT.format(
                account_id=account_id
            ),
            headers=headers
        )
