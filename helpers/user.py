import random
import string

import requests

from config import URL_SERVICE


def generate_random_string(length):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def generate_unique_user_data():
    return {
        'email': f'{generate_random_string(8)}@{generate_random_string(5)}.ru',
        'password': generate_random_string(10),
        'name': generate_random_string(8),
    }


def register_user(email=None, password=None, name=None):
    payload = generate_unique_user_data()
    if email is not None:
        payload['email'] = email
    if password is not None:
        payload['password'] = password
    if name is not None:
        payload['name'] = name

    response = requests.post(f'{URL_SERVICE}/auth/register', json=payload)
    return response, payload


def login_user(email, password):
    payload = {
        'email': email,
        'password': password,
    }
    return requests.post(f'{URL_SERVICE}/auth/login', json=payload)


def delete_user(access_token):
    return requests.delete(
        f'{URL_SERVICE}/auth/user',
        headers={'Authorization': access_token},
    )


def get_ingredients():
    response = requests.get(f'{URL_SERVICE}/ingredients')
    return response.json()['data']


def create_order(ingredient_ids, access_token=None):
    headers = {'Authorization': access_token} if access_token else {}
    return requests.post(
        f'{URL_SERVICE}/orders',
        json={'ingredients': ingredient_ids},
        headers=headers,
    )


def get_user_orders(access_token):
    return requests.get(
        f'{URL_SERVICE}/orders',
        headers={'Authorization': access_token},
    )
