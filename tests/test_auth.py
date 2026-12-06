import allure
import pytest

from data.auth_data import generate_user_data
from src.clients import UserClient


@allure.feature('Создание пользователя')
class TestCreateUser:
    @allure.title('Уникальный пользователь успешно создан')
    def test_create_unique_user_success(self, registered_user):
        response = registered_user['response']

        assert response.status_code == 200

    @allure.title('Нельзя создать пользователя, который уже зарегистрирован')
    def test_create_existing_user_fails(self, registered_user, user_client):
        response = user_client.create_user(registered_user['data'])

        assert response.status_code == 403

    @allure.title('Нельзя создать пользователя без обязательного поля')
    @pytest.mark.parametrize('missing_field', ['email', 'password', 'name'])
    def test_create_user_missing_field_fails(self, user_client, missing_field):
        data = generate_user_data()
        del data[missing_field]

        response = user_client.create_user(data)

        assert response.status_code == 403


@allure.feature('Логин пользователя')
class TestLoginUser:
    @allure.title('Вход под существующим пользователем')
    def test_login_existing_user(self, registered_user, user_client):
        login = user_client.login_user({
            'email': registered_user['data']['email'],
            'password': registered_user['data']['password'],
        })

        assert login.status_code == 200

    @allure.title('Вход с неверными данными')
    @pytest.mark.parametrize(
        'email,password',
        [
            ('nonexistent@ya.ru', 'correctpassword'),
            ('existing@ya.ru', 'wrongpassword'),
        ],
    )
    def test_login_with_wrong_credentials_fails(self, user_client, email, password):
        login = user_client.login_user({'email': email, 'password': password})

        assert login.status_code == 401