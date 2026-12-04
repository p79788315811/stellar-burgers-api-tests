# Stellar Burgers — автотесты API

Автотесты эндпоинтов API для приложения Stellar Burgers (диплом, часть 2, задание 2).

## Что тестируется

**Создание пользователя** (`POST /api/auth/register`)
- создание уникального пользователя;
- создание уже зарегистрированного пользователя;
- создание без одного из обязательных полей.

**Логин пользователя** (`POST /api/auth/login`)
- вход под существующим пользователем;
- вход с неверным логином/паролем.

**Создание заказа** (`POST /api/orders`)
- с авторизацией;
- без авторизации;
- с ингредиентами;
- без ингредиентов;
- с неверным хешем ингредиентов.

## Структура

- `src/base_client.py` — базовый HTTP-клиент.
- `src/clients.py` — клиенты эндпоинтов пользователя и заказа.
- `src/api_methods.py` — хелперы (регистрация пользователя, получение ингредиентов).
- `data/auth_data.py` — генераторы тестовых данных.
- `tests/test_auth.py`, `tests/test_order.py` — тесты.

## Запуск с Allure-отчётом

```bash
pip install -r requirements.txt
pytest tests/ --alluredir=allure-results
allure serve allure-results
```

## Примечание

Базовый URL API: `https://stellarburgers.education-services.ru`.