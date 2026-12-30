import allure
import api


def get_account(headers, account_id):
    return api.get_account(headers, account_id)


@allure.feature("История операций")
@allure.story("История пополнения")
@allure.title("Пополнение отражается в истории операций")
def test_deposit_updates_balance_and_history(user_headers, account_id):

    with allure.step("Пополняем счёт на 5000"):
        response = api.deposit(user_headers, account_id, 5000)
        assert response.status_code == 200

    with allure.step("Получаем информацию о счёте"):
        response = get_account(user_headers, account_id)
        assert response.status_code == 200
        account = response.json()

    with allure.step("Проверяем баланс и историю пополнения"):
        assert account["balance"] == 5000
        assert len(account["transactions"]) == 1

        transaction = account["transactions"][0]
        assert transaction["type"] == "deposit"
        assert transaction["amount"] == 5000
        assert transaction["toAccountId"] == account_id


@allure.feature("История операций")
@allure.story("История перевода")
@allure.title("Перевод отражается в истории обоих счетов")
def test_transfer_moves_money(user_headers, two_accounts):
    from_id, to_id = two_accounts

    with allure.step("Переводим 1000 между счетами"):
        response = api.transfer(user_headers, from_id, to_id, 1000)
        assert response.status_code == 200

    with allure.step("Получаем информацию об обоих счетах"):
        sender_response = get_account(user_headers, from_id)
        receiver_response = get_account(user_headers, to_id)

        assert sender_response.status_code == 200
        assert receiver_response.status_code == 200

        sender = sender_response.json()
        receiver = receiver_response.json()

    with allure.step("Проверяем исходящую и входящую операции"):
        out = next(
            t for t in sender["transactions"]
            if t["type"] == "transfer_out"
        )
        inn = next(
            t for t in receiver["transactions"]
            if t["type"] == "transfer_in"
        )

        assert out["amount"] == -1000
        assert out["fromAccountId"] == from_id
        assert out["toAccountId"] == to_id

        assert inn["amount"] == 1000

    with allure.step("Проверяем балансы обоих счетов"):
        assert sender["balance"] == 4000
        assert receiver["balance"] == 1000


@allure.feature("Безопасность")
@allure.story("Доступ к чужому счёту")
@allure.title("Пользователь не может просматривать чужой счёт")
def test_cannot_view_foreign_account(other_user_headers, account_id):

    with allure.step("Пытаемся получить чужой счёт"):
        response = get_account(other_user_headers, account_id)

    with allure.step("Проверяем отказ в доступе"):
        assert response.status_code == 404
        assert "does not belong" in response.json()["error"]
