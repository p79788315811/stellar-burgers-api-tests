import requests
import allure


class BaseClient:
    BASE_URL = 'https://stellarburgers.education-services.ru'

    def __init__(self):
        self.session = requests.Session()
        self.headers = {'Content-Type': 'application/json'}

    def set_auth_token(self, token):
        self.headers['Authorization'] = token
        self.session.headers.update({'Authorization': token})

    def clear_auth_token(self):
        self.headers.pop('Authorization', None)
        self.session.headers = {'Content-Type': 'application/json'}

    @allure.step('Отправка {method} запроса на {path}')
    def _request(self, method, path, **kwargs):
        url = f'{self.BASE_URL}{path}'
        kwargs.setdefault('headers', self.headers)
        kwargs.setdefault('timeout', 10)
        return self.session.request(method, url, **kwargs)