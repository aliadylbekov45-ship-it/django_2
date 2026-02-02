# Демо Банк

Демонстрационное веб-приложение банка: личный кабинет, переводы, чеки в PDF и REST API со Swagger.

## Стек

- **Backend:** Python, Django 6.x, Django REST Framework, drf-spectacular (Swagger)
- **Frontend:** Django templates, Bootstrap 5
- **БД:** SQLite
- **Авторизация:** Session (Django auth)

## Установка и запуск

```bash
# Виртуальное окружение (рекомендуется)
python -m venv venv
venv\Scripts\activate   # Windows
# source venv/bin/activate  # Linux/macOS

# Зависимости
pip install -r requirements.txt

# Миграции
python manage.py migrate

# Суперпользователь (для входа в админку и тестового входа)
python manage.py createsuperuser

# Создать счёт для суперпользователя (через админку: Bank → Accounts → Add)
# или через shell:
# python manage.py shell
# from django.contrib.auth.models import User
# from bank.models import Account
# u = User.objects.get(username='admin')  # ваш логин
# Account.objects.get_or_create(user=u, defaults={'balance': 50000})

# Запуск
python manage.py runserver
```

Откройте в браузере:

- **Главная:** http://127.0.0.1:8000/
- **Вход:** http://127.0.0.1:8000/login/
- **Админка:** http://127.0.0.1:8000/admin/
- **Swagger API:** http://127.0.0.1:8000/api/docs/

## Функции

- **Главная (лендинг):** сунуштар, курсы валют, жаңылыктар (данные из админки).
- **Вход / выход:** форма входа, редирект на панель.
- **Панель:** баланс, последние переводы, кнопка «Которуу».
- **Которуу:** форма (кимге, сумма), валидация, редирект на чек.
- **Чек:** данные перевода, ссылка на скачивание PDF.
- **REST API (Swagger):**
  - `GET /api/account/` — текущий счёт (Session auth).
  - `GET /api/transactions/` — список переводов.
  - `POST /api/transfer/` — выполнить перевод (тело: `{"to": "...", "amount": 100}`).

Все кнопки и ссылки в шаблонах ведут на нужные страницы; API документирован в Swagger UI.
