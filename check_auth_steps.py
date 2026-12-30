from core.api_manager import ApiManager
from steps.auth_steps import AuthSteps
from config import ADMIN_USERNAME, ADMIN_PASSWORD, BASE_URL


api_manager = ApiManager(BASE_URL)
auth_steps = AuthSteps(api_manager)

token = auth_steps.login(
    username=ADMIN_USERNAME,
    password=ADMIN_PASSWORD
)

print("Авторизация успешна:", bool(token))