import requests
import allure
from urls import Urls

@allure.feature("Получение списка заказов")
class TestGetOrdersList:

    @allure.title("Проверка возврата списка заказов в теле ответа")
    def test_get_orders_list_returns_list(self):
        response = requests.get(Urls.ORDERS)
        
        assert response.status_code == 200
        body = response.json()
        assert "orders" in body
        assert isinstance(body["orders"], list)
