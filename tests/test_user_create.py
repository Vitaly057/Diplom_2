import allure
import pytest
import requests

from config import URL_SERVICE
from helpers.user import generate_unique_user_data, register_user


class TestUserCreate:

    @allure.title('Можно создать уникального пользователя')
    def test_create_unique_user_returns_200(self):
        response, payload = register_user()

        try:
            assert response.status_code == 200
            assert response.json()['success'] is True
            assert 'accessToken' in response.json()
            assert response.json()['user']['email'] == payload['email']
        finally:
            if response.status_code == 200:
                from helpers.user import delete_user
                delete_user(response.json()['accessToken'])

    @allure.title('Нельзя зарегистрировать уже существующего пользователя')
    def test_create_duplicate_user_returns_403(self, registered_user):
        response, _ = register_user(
            email=registered_user['email'],
            password=registered_user['password'],
            name=registered_user['name'],
        )

        assert response.status_code == 403
        assert response.json()['message'] == 'User already exists'

    @allure.title('Нельзя создать пользователя без обязательного поля')
    @pytest.mark.parametrize('missing_field', ['email', 'password', 'name'])
    def test_create_user_without_required_field_returns_403(self, missing_field):
        payload = generate_unique_user_data()
        del payload[missing_field]

        response = requests.post(f'{URL_SERVICE}/auth/register', json=payload)

        assert response.status_code == 403
        assert response.json()['success'] is False
        assert response.json()['message'] == 'Email, password and name are required fields'
