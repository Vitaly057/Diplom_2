import allure
import requests
from config import URL_SERVICE
from helpers.user import get_user_orders


class TestOrdersGet:

    @allure.title('Авторизованный пользователь может получить свои заказы')
    def test_get_orders_with_auth_returns_200(self, user):
        response = get_user_orders(user['accessToken'])

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'orders' in response.json()
        assert isinstance(response.json()['orders'], list)

    @allure.title('Без авторизации нельзя получить заказы')
    def test_get_orders_without_auth_returns_401(self):
        response = requests.get(f'{URL_SERVICE}/orders')

        assert response.status_code == 401
        assert response.json()['success'] is False
        assert response.json()['message'] == 'You should be authorised'
