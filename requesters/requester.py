
import requests
import allure


class Requester:
    def __init__(self, base_url):
        self.base_url = base_url

    @allure.step("POST запрос: {endpoint}")
    def post(self, endpoint, headers=None, data=None):
        return requests.post(
            url=f"{self.base_url}{endpoint}",
            headers=headers,
            json=data
        )

    @allure.step("GET запрос: {endpoint}")
    def get(self, endpoint, headers=None):
        return requests.get(
            url=f"{self.base_url}{endpoint}",
            headers=headers
        )

    @allure.step("DELETE запрос: {endpoint}")
    def delete(self, endpoint, headers=None):
        return requests.delete(
            url=f"{self.base_url}{endpoint}",
            headers=headers
        )
