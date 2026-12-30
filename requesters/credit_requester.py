from requesters.requester import Requester
from core.request_specs import RequestSpecs

class CreditRequester(Requester):
    def request_credit(self, headers, request_credit_data):
        return self.post(
            endpoint=RequestSpecs.REQUEST_CREDIT_ENDPOINT,
            headers=headers,
            data=request_credit_data.model_dump()  
        )

    def repay_credit(self, headers, repay_credit_data):
        return self.post(
            endpoint=RequestSpecs.REPAY_CREDIT_ENDPOINT,
            headers=headers,
            data=repay_credit_data.model_dump()
        )