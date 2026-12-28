# Yatube · REST API социальной сети

[![Checks](https://github.com/Fedodor/api_final_yatube/actions/workflows/checks.yml/badge.svg)](https://github.com/Fedodor/api_final_yatube/actions/workflows/checks.yml)

Учебный сервис на Django REST Framework с JWT. Читать записи можно без входа. Для публикации, комментирования и подписки нужен аккаунт. Изменять публикацию может её автор.

## Локальный запуск

Для воспроизведения учебного проекта используй Python 3.10 и SQLite. Команды рассчитаны на Bash. В PowerShell активируй окружение командой `.venv\Scripts\Activate.ps1`.

```bash
git clone https://github.com/Fedodor/api_final_yatube.git
cd api_final_yatube
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cd yatube_api
python manage.py migrate
python manage.py runserver
```

Открой [ReDoc](http://127.0.0.1:8000/redoc/) или запроси первые пять публикаций.

```bash
curl 'http://127.0.0.1:8000/api/v1/posts/?limit=5&offset=0'
```

| Маршрут | Назначение |
| --- | --- |
| `POST /api/v1/jwt/create/` | Получить токены по имени пользователя и паролю |
| `GET /api/v1/groups/` | Посмотреть группы |
| `POST /api/v1/posts/{id}/comments/` | Оставить комментарий |
| `GET /api/v1/follow/` | Посмотреть свои подписки |

Для запросов от имени пользователя передай заголовок `Authorization: Bearer <access>`. Версии зависимостей сохранены для совместимости с учебным набором тестов.

## Проверка

Из корня репозитория выполни `python -m pytest`. В [коллекции Postman](postman_collection) есть дополнительные сценарии работы с API.
