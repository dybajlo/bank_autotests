import allure
from db_client import get_account
import api



def test_transfer_positive(user_headers, two_accounts):
    from_id, to_id = two_accounts

    with allure.step("Выполняем перевод на 1000"):
        response = api.transfer(user_headers, from_id, to_id, amount=1000)

    with allure.step("Проверяем успешный ответ API"):
        assert response.status_code == 200

    with allure.step("Получаем балансы обоих счетов из БД"):
        from_account = get_account(from_id)
        to_account = get_account(to_id)

        assert from_account is not None
        assert to_account is not None

    with allure.step("Проверяем баланс отправителя"):
        assert from_account["balance"] == 4000

    with allure.step("Проверяем баланс получателя"):
        assert to_account["balance"] == 1000


def test_transfer_below_minimum(user_headers, two_accounts):
    from_id, to_id = two_accounts

    with allure.step("Сохраняем балансы обоих счетов до перевода"):
        from_account_before = get_account(from_id)
        to_account_before = get_account(to_id)

        assert from_account_before is not None
        assert to_account_before is not None

    with allure.step("Запрашиваем перевод на 499"):
        response = api.transfer(user_headers, from_id, to_id, amount=499)

    with allure.step("Проверяем отказ банка"):
        assert response.status_code == 400

    with allure.step("Проверяем балансы счетов после отказа"):
        from_account_after = get_account(from_id)
        to_account_after = get_account(to_id)

        assert from_account_after is not None
        assert to_account_after is not None

        assert from_account_before["balance"] == from_account_after["balance"]
        assert to_account_before["balance"] == to_account_after["balance"]