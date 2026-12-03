import pytest
import requests
import allure
from urls import Urls
from data import ResponseMessages

@allure.feature("Создание курьера")
class TestCreateCourier:

    @allure.title("Успешное создание курьера со всеми валидными полями")
    def test_create_courier_success(self, courier_data):
        response = requests.post(Urls.CREATE_COURIER, json=courier_data)
        
        assert response.status_code == 201
        assert response.json() == ResponseMessages.COURIER_CREATED

    @allure.title("Ошибка при попытке создать двух одинаковых курьеров")
    def test_create_duplicate_courier_fails(self, created_courier):
        response = requests.post(Urls.CREATE_COURIER, json=created_courier)
        
        assert response.status_code == 409
        assert ResponseMessages.COURIER_ALREADY_EXISTS in response.json().get("message", "")

    @allure.title("Ошибка при создании курьера с уже существующим логином")
    def test_create_courier_existing_login_fails(self, created_courier):
        new_data = {
            "login": created_courier["login"],
            "password": "new_password_123",
            "firstName": "НовоеИмя"
        }
        response = requests.post(Urls.CREATE_COURIER, json=new_data)
        
        assert response.status_code == 409
        assert ResponseMessages.COURIER_ALREADY_EXISTS in response.json().get("message", "")

    @allure.title("Ошибка при отсутствии обязательного поля: {missing_field}")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_missing_required_field_fails(self, courier_data, missing_field):
        payload = courier_data.copy()
        del payload[missing_field]
        
        response = requests.post(Urls.CREATE_COURIER, json=payload)
        
        assert response.status_code == 400
        assert ResponseMessages.NOT_ENOUGH_DATA_CREATE in response.json().get("message", "")
