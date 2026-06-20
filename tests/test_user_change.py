import allure
import pytest
import requests

from config import URL_SERVICE
from helpers.user import generate_random_string, generate_unique_user_data


class TestUserChange:

    @allure.title('Авторизованный пользователь может изменить {field}')
    @pytest.mark.parametrize('field', ['name', 'email', 'password'])
    def test_change_user_field_with_auth_returns_200(self, user, field):
        if field == 'name':
            new_value = generate_random_string(8)
        elif field == 'email':
            new_value = generate_unique_user_data()['email']
        else:
            new_value = generate_random_string(10)

        response = requests.patch(
            f'{URL_SERVICE}/auth/user',
            json={field: new_value},
            headers={'Authorization': user['accessToken']},
        )

        assert response.status_code == 200
        assert response.json()['success'] is True
        if field != 'password':
            assert response.json()['user'][field] == new_value

    @allure.title('Без авторизации нельзя изменить данные пользователя')
    @pytest.mark.parametrize('field', ['name', 'email', 'password'])
    def test_change_user_field_without_auth_returns_401(self, field):
        response = requests.patch(
            f'{URL_SERVICE}/auth/user',
            json={field: 'new_value'},
        )

        assert response.status_code == 401
        assert response.json()['success'] is False
        assert response.json()['message'] == 'You should be authorised'
