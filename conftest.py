import pytest

from helpers.user import delete_user, register_user


@pytest.fixture
def user():
    response, payload = register_user()
    access_token = response.json()['accessToken']

    yield {
        'email': payload['email'],
        'password': payload['password'],
        'name': payload['name'],
        'accessToken': access_token,
    }

    delete_user(access_token)


@pytest.fixture
def registered_user():
    response, payload = register_user()
    access_token = response.json()['accessToken']

    yield payload

    delete_user(access_token)
