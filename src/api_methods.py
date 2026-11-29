from src.clients import UserClient, OrderClient
from data.auth_data import generate_user_data


class Bot:
    def __init__(self):
        self.user_client = UserClient()
        self.order_client = OrderClient()

    def register_new_user_and_return_login_password(self):
        user = generate_user_data()
        response = self.user_client.create_user(user)
        if response.status_code in (200, 201):
            token = response.json().get('accessToken')
            if token:
                self.user_client.set_auth_token(token)
        return user, response

    def get_random_ingredient_hashes(self, count=1):
        response = self.order_client.get_ingredients()
        ingredients = response.json()['data']
        return [ingredient['_id'] for ingredient in ingredients[:min(count, len(ingredients))]]