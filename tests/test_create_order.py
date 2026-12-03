import pytest
import requests
import allure
from urls import Urls
from data import OrderData

@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с выбором цвета: {color}")
    @pytest.mark.parametrize("color", OrderData.COLOR_OPTIONS)
    def test_create_order_with_different_colors(self, color):
        payload = OrderData.BASE_ORDER_BODY.copy()
        payload["color"] = color
        
        response = requests.post(Urls.ORDERS, json=payload)
        
        assert response.status_code == 201
        assert "track" in response.json()
        assert isinstance(response.json()["track"], int)
