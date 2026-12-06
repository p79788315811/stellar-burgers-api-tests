import allure

from src.clients import OrderClient


@allure.feature('Создание заказа')
class TestCreateOrder:
    @allure.title('Создание заказа с авторизацией')
    def test_create_order_authorized(self, registered_user, order_client):
        token = registered_user['token']
        order_client.set_auth_token(token)
        ingredients = order_client.get_ingredients().json()['data']
        hashes = [ingredient['_id'] for ingredient in ingredients[:2]]

        response = order_client.create_order(hashes)

        assert response.status_code == 200

    @allure.title('Создание заказа без авторизации')
    def test_create_order_unauthorized(self, order_client):
        ingredients = order_client.get_ingredients().json()['data']
        hashes = [ingredient['_id'] for ingredient in ingredients[:1]]

        response = order_client.create_order(hashes)

        assert response.status_code == 200

    @allure.title('Создание заказа с ингредиентами')
    def test_create_order_with_ingredients(self, order_client):
        ingredients = order_client.get_ingredients().json()['data']
        hashes = [ingredient['_id'] for ingredient in ingredients[:2]]

        response = order_client.create_order(hashes)

        assert response.status_code == 200

    @allure.title('Создание заказа без ингредиентов')
    def test_create_order_without_ingredients(self, order_client):
        response = order_client.create_order([])

        assert response.status_code == 400

    @allure.title('Создание заказа с неверным хешем ингредиентов')
    def test_create_order_with_invalid_hash(self, order_client):
        response = order_client.create_order(['invalid_hash_12345'])

        assert response.status_code == 500