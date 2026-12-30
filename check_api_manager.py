from core.api_manager import ApiManager
from config import BASE_URL


api_manager = ApiManager(BASE_URL)

print("AuthRequester:", type(api_manager.auth).__name__)
print("AccountRequester:", type(api_manager.account).__name__)
print("CreditRequester:", type(api_manager.credit).__name__)
print("AdminRequester:", type(api_manager.admin).__name__)