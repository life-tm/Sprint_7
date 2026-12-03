import pytest
import requests
import allure
from urls import Urls
from helpers import CourierHelper

@pytest.fixture
def courier_data():
    """Генерирует данные курьера и удаляет его после теста, если он был создан."""
    payload = CourierHelper.generate_courier_data()
    yield payload
    
    # Teardown: логинимся, чтобы получить ID, и удаляем курьера
    with allure.step("Удаление тестового курьера после теста"):
        login_response = requests.post(
            Urls.LOGIN_COURIER,
            json={"login": payload["login"], "password": payload["password"]}
        )
        if login_response.status_code == 200:
            courier_id = login_response.json().get("id")
            if courier_id:
                requests.delete(f"{Urls.DELETE_COURIER}{courier_id}")

@pytest.fixture
def created_courier(courier_data):
    """Создает курьера перед тестом, возвращает его данные и удаляет после теста."""
    with allure.step("Предварительная регистрация курьера"):
        requests.post(Urls.CREATE_COURIER, json=courier_data)
    return courier_data
