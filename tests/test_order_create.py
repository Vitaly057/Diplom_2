import allure
import requests

from config import URL_SERVICE
from helpers.user import create_order, get_ingredients


class TestOrderCreate:

    @allure.title('С авторизацией можно создать заказ')
    def test_create_order_with_auth_returns_200(self, user):
        ingredient_id = get_ingredients()[0]['_id']
        response = create_order([ingredient_id], user['accessToken'])

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert response.json()['order']['number']

    @allure.title('Без авторизации можно создать заказ')
    def test_create_order_without_auth_returns_200(self):
        ingredient_id = get_ingredients()[0]['_id']

        response = requests.post(
            f'{URL_SERVICE}/orders',
            json={'ingredients': [ingredient_id]},
        )

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert response.json()['order']['number']

    @allure.title('Можно создать заказ с ингредиентами')
    def test_create_order_with_ingredients_returns_200(self, user):
        ingredients = get_ingredients()
        ingredient_ids = [ingredients[0]['_id'], ingredients[1]['_id']]
        response = create_order(ingredient_ids, user['accessToken'])

        assert response.status_code == 200
        assert response.json()['name']

    @allure.title('Нельзя создать заказ без ингредиентов')
    def test_create_order_without_ingredients_returns_400(self, user):
        response = create_order([], user['accessToken'])

        assert response.status_code == 400
        assert response.json()['message'] == 'Ingredient ids must be provided'

    @allure.title('Заказ с невалидным хешем ингредиента возвращает ошибку')
    def test_create_order_with_invalid_ingredient_returns_500(self, user):
        response = requests.post(
            f'{URL_SERVICE}/orders',
            json={'ingredients': ['invalidhash123']},
            headers={'Authorization': user['accessToken']},
        )

        assert response.status_code == 500
