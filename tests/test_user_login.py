import allure

from helpers.user import login_user


class TestUserLogin:

    @allure.title('Пользователь может авторизоваться')
    def test_login_existing_user_returns_200(self, user):
        response = login_user(user['email'], user['password'])

        assert response.status_code == 200
        assert response.json()['success'] is True
        assert response.json()['user']['email'] == user['email']
        assert 'accessToken' in response.json()

    @allure.title('Неверный логин и пароль возвращают ошибку')
    def test_login_wrong_credentials_returns_401(self, user):
        response = login_user(user['email'], 'wrong_password')

        assert response.status_code == 401
        assert response.json()['message'] == 'email or password are incorrect'
