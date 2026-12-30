from requesters.credit_requester import CreditRequester
from requesters.admin_requester import AdminRequester
from requesters.auth_requester import AuthRequester
from requesters.account_requester import AccountRequester


class ApiManager:
    def __init__(self, base_url):
        self.base_url = base_url
        
        self.auth = AuthRequester(self.base_url)
        self.account = AccountRequester(self.base_url)
        self.admin = AdminRequester(self.base_url)
        self.credit = CreditRequester(self.base_url)