import allure

from src.clients import OrderClient


@allure.feature('РЎРѕР·РґР°РЅРёРµ Р·Р°РєР°Р·Р°')
class TestCreateOrder:
    @allure.title('РЎРѕР·РґР°РЅРёРµ Р·Р°РєР°Р·Р° СЃ Р°РІС‚РѕСЂРёР·Р°С†РёРµРј')
    def test_create_order_authorized(self, registered_user, order_client):
        token = registered_user['token']
        order_client.set_auth_token(token)
        ingredients = order_client.get_ingredients().json()['data']
        hashes = [ingredient['_id'] for ingredient in ingredients[:2]]

        response = order_client.create_order(hashes)

        assert response.status_code in (200, 201)
        body = response.json()
        assert body.get('success') is True
        assert body['order']['number']

    @allure.title('Создание заказа без авторизации')
    def test_create_order_unauthorized(self, order_client):
        ingredients = order_client.get_ingredients().json()['data']
        hashes = [ingredient['_id'] for ingredient in ingredients[:1]]

        response = order_client.create_order(hashes)

        assert response.status_code in (200, 201)
        body = response.json()
        assert body.get('success') is True
        assert body['order']['number']

    @allure.title('Создание заказа с ингредиентами')
    def test_create_order_with_ingredients(self, order_client):
        ingredients = order_client.get_ingredients().json()['data']
        hashes = [ingredient['_id'] for ingredient in ingredients[:2]]

        response = order_client.create_order(hashes)

        assert response.status_code in (200, 201)
        body = response.json()
        assert body.get('success') is True
        assert body['order']['number']

    @allure.title('Создание заказа без ингредиентов')
    def test_create_order_without_ingredients(self, order_client):
        response = order_client.create_order([])

        assert response.status_code in (400, 401)
        body = response.json()
        assert body.get('success') is False

    @allure.title('Создание заказа с неверным хешем ингредиентов')
    def test_create_order_with_invalid_hash(self, order_client):
        response = order_client.create_order(['invalid_hash_12345'])

        assert response.status_code == 500