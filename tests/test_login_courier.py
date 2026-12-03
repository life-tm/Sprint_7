import pytest
import requests
import allure
from urls import Urls
from data import ResponseMessages
from helpers import CourierHelper

@allure.feature("Логин курьера")
class TestLoginCourier:

    @allure.title("Успешная авторизация существующего курьера")
    def test_login_courier_success(self, created_courier):
        payload = {
            "login": created_courier["login"],
            "password": created_courier["password"]
        }
        response = requests.post(Urls.LOGIN_COURIER, json=payload)
        
        assert response.status_code == 200
        assert "id" in response.json()
        assert isinstance(response.json()["id"], int)

    @allure.title("Ошибка авторизации при отсутствии поля: {missing_field}")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_login_missing_field_fails(self, created_courier, missing_field):
        payload = {
            "login": created_courier["login"],
            "password": created_courier["password"]
        }
        del payload[missing_field]
        
        response = requests.post(Urls.LOGIN_COURIER, json=payload)
        
        assert response.status_code == 400
        assert ResponseMessages.NOT_ENOUGH_DATA_LOGIN in response.json().get("message", "")

    @allure.title("Ошибка авторизации при неверном пароле")
    def test_login_wrong_password_fails(self, created_courier):
        payload = {
            "login": created_courier["login"],
            "password": "wrong_password_999"
        }
        response = requests.post(Urls.LOGIN_COURIER, json=payload)
        
        assert response.status_code == 404
        assert ResponseMessages.ACCOUNT_NOT_FOUND in response.json().get("message", "")

    @allure.title("Ошибка авторизации под несуществующим пользователем")
    def test_login_nonexistent_user_fails(self):
        payload = {
            "login": CourierHelper.generate_random_string(12),
            "password": CourierHelper.generate_random_string(12)
        }
        response = requests.post(Urls.LOGIN_COURIER, json=payload)
        
        assert response.status_code == 404
        assert ResponseMessages.ACCOUNT_NOT_FOUND in response.json().get("message", "")
