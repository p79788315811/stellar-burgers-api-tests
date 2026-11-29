import allure
import pytest

from data.auth_data import generate_user_data
from src.clients import UserClient


@allure.feature('Создание пользователя')
class TestCreateUser:
    @allure.title('Уникальный пользователь успешно создан')
    def test_create_unique_user_success(self, user_client):
        data = generate_user_data()
        response = user_client.create_user(data)
        body = response.json()

        assert response.status_code in (200, 201)
        assert body.get('success') is True
        assert body.get('accessToken')
        assert body.get('refreshToken')
        assert body['user']['email'] == data['email']
        assert body['user']['name'] == data['name']

        user_client.set_auth_token(body['accessToken'])
        user_client.delete_user()

    @allure.title('Нельзя создать пользователя, который уже зарегистрирован')
    def test_create_existing_user_fails(self, user_client):
        data = generate_user_data()
        first = user_client.create_user(data)
        token = None
        if first.status_code in (200, 201):
            token = first.json().get('accessToken')

        second = user_client.create_user(data)

        assert second.status_code == 403
        body = second.json()
        assert body.get('success') is False
        assert body.get('message') == 'User already exists'

        if token:
            user_client.set_auth_token(token)
            user_client.delete_user()

    @allure.title('Нельзя создать пользователя без обязательного поля')
    @pytest.mark.parametrize('missing_field', ['email', 'password', 'name'])
    def test_create_user_missing_field_fails(self, user_client, missing_field):
        data = generate_user_data()
        del data[missing_field]

        response = user_client.create_user(data)

        assert response.status_code in (403, 400)
        body = response.json()
        assert body.get('success') is False
        assert body.get('message') == 'Email, password and name are required fields'


@allure.feature('Логин пользователя')
class TestLoginUser:
    @allure.title('Вход под существующим пользователем')
    def test_login_existing_user(self, user_client):
        data = generate_user_data()
        create = user_client.create_user(data)
        token = None
        if create.status_code in (200, 201):
            token = create.json().get('accessToken')

        login = user_client.login_user({
            'email': data['email'],
            'password': data['password'],
        })

        assert login.status_code in (200, 201)
        body = login.json()
        assert body.get('success') is True
        assert body.get('accessToken')

        if token:
            user_client.set_auth_token(token)
            user_client.delete_user()

    @allure.title('Вход с неверным логином и паролем')
    @pytest.mark.parametrize(
        'wrong_email,wrong_password',
        [
            (True, False),
            (False, True),
        ],
    )
    def test_login_with_wrong_credentials_fails(self, user_client, wrong_email, wrong_password):
        data = generate_user_data()
        create = user_client.create_user(data)
        token = None
        if create.status_code in (200, 201):
            token = create.json().get('accessToken')

        login_data = {'email': data['email'], 'password': data['password']}
        if wrong_email:
            login_data['email'] = 'nonexistent_%s' % data['email']
        if wrong_password:
            login_data['password'] = 'wrong_%s' % data['password']

        login = user_client.login_user(login_data)

        assert login.status_code == 401
        body = login.json()
        assert body.get('success') is False
        assert body.get('message') == 'email or password are incorrect'

        if token:
            user_client.set_auth_token(token)
            user_client.delete_user()