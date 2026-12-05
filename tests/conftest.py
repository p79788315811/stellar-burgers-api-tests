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
def registered_user(user_client):
    """Создаёт пользователя, возвращает его данные и токен, чистит после теста."""
    import data.auth_data as auth_data
    user = auth_data.generate_user_data()
    response = user_client.create_user(user)
    token = None
    if response.status_code in (200, 201):
        token = response.json().get('accessToken')
        user_client.set_auth_token(token)
    yield {'data': user, 'response': response, 'token': token}
    if token:
        try:
            user_client.delete_user()
        except Exception:
            pass