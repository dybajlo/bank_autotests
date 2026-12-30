from config import BASE_URL, ADMIN_USERNAME, ADMIN_PASSWORD
import requests
from dataclasses import dataclass

@dataclass
class Endpoint:
    path: str
    method: str


deposit_endpoint = Endpoint(
    path="/account/deposit",
    method="POST"
)

print(deposit_endpoint.path)
print(deposit_endpoint.method)

login_endpoint = Endpoint(
    path="/auth/token/login",
    method="POST"
)


def show_request(endpoint):
    print(f"HTTP-метод: {endpoint.method}")
    print(f"Адрес: {endpoint.path}")


show_request(deposit_endpoint)


class CrudRequester:
    def __init__(self, base_url):
        self.base_url = base_url

    def send(self, endpoint, headers=None, data=None):
        return requests.request(
            method=endpoint.method,
            url=f"{self.base_url}{endpoint.path}",
            headers=headers,
            json=data,
            timeout=10
        )


crud_requester = CrudRequester("http://localhost:4111/api")

print(crud_requester.base_url)
print(deposit_endpoint.method)


response = crud_requester.send(
    endpoint=login_endpoint,
    data={
        "username": ADMIN_USERNAME,
        "password": ADMIN_PASSWORD
    }
)

print("HTTP-статус", response.status_code)


class ValidatedCrudRequester(CrudRequester):
    def send(self, endpoint, headers=None, data=None, expected_status=200):
        response = super().send(
            endpoint=endpoint,
            headers=headers,
            data=data
        )

        assert response.status_code == expected_status, (
            f"Ожидали HTTP {expected_status}, "
            f"Получили HTTP {response.status_code}"
        )

        return response


validated_requester = ValidatedCrudRequester(BASE_URL)


class AuthSteps:
    def __init__(self, requester):
        self.requester = requester


    def login_admin(self):
        response = self.requester.send(
            endpoint=login_endpoint,
            data={
                "username": ADMIN_USERNAME,
                "password": ADMIN_PASSWORD
            },
            expected_status=200
        )

        token = response.json()["token"]
        return token

auth_steps = AuthSteps(validated_requester)

token = auth_steps.login_admin()
print("Токен получен:", bool(token))