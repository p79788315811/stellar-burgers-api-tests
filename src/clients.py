from src.base_client import BaseClient
import allure


class UserClient(BaseClient):
    CREATE_USER_PATH = '/api/auth/register'
    LOGIN_USER_PATH = '/api/auth/login'
    USER_PATH = '/api/auth/user'

    @allure.step('Создание пользователя: {data}')
    def create_user(self, data):
        return self._request('POST', self.CREATE_USER_PATH, json=data)

    @allure.step('Логин пользователя: {data}')
    def login_user(self, data):
        return self._request('POST', self.LOGIN_USER_PATH, json=data)

    @allure.step('Удаление пользователя по токену')
    def delete_user(self):
        return self._request('DELETE', self.USER_PATH)


class OrderClient(BaseClient):
    CREATE_ORDER_PATH = '/api/orders'

    @allure.step('Создание заказа: {ingredients}')
    def create_order(self, ingredients=None):
        payload = {}
        if ingredients is not None:
            payload['ingredients'] = ingredients
        return self._request('POST', self.CREATE_ORDER_PATH, json=payload)

    @allure.step('Получение списка ингредиентов')
    def get_ingredients(self):
        return self._request('GET', '/api/ingredients')