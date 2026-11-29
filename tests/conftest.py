import pytest

from src.api_methods import Bot
from src.clients import UserClient, OrderClient


@pytest.fixture
def bot():
    return Bot()


@pytest.fixture
def user_client():
    return UserClient()


@pytest.fixture
def order_client():
    return OrderClient()


@pytest.fixture
def registered_user(bot, user_client):
    """Создаёт пользователя, возвращает его данные и токен, чистит после теста."""
    user, response = bot.register_new_user_and_return_login_password()
    token = user_client.headers.get('Authorization')
    yield {'data': user, 'response': response, 'token': token}
    try:
        user_client.delete_user()
    except Exception:
        pass