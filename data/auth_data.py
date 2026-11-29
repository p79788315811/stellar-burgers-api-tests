import random
import string


def random_email(domain='yandex.ru'):
    return f'pytest_{random_string(8)}_{random.randint(100, 999)}@{domain}'


def random_string(length):
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))


def random_password():
    return random_string(10)


def random_name():
    return f'user_{random_string(5)}'


def generate_user_data():
    return {
        'email': random_email(),
        'password': random_password(),
        'name': random_name(),
    }