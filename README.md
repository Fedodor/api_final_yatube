# Yatube · REST API социальной сети

[![Checks](https://github.com/Fedodor/api_final_yatube/actions/workflows/checks.yml/badge.svg)](https://github.com/Fedodor/api_final_yatube/actions/workflows/checks.yml)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=flat-square&logo=django&logoColor=white)
![Django REST Framework](https://img.shields.io/badge/Django%20REST%20Framework-A30000?style=flat-square)
![JWT](https://img.shields.io/badge/JWT-343434?style=flat-square&logo=jsonwebtokens&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-0B7285?style=flat-square&logo=pytest&logoColor=white)

Учебный сервис на Django REST Framework с JWT. Читать записи можно без входа. Для публикации, комментирования и подписки нужен аккаунт. Изменять публикацию может её автор.

## Локальный запуск

Для локального запуска нужны Python 3.12 и SQLite. Команды рассчитаны на Bash. В PowerShell активируй окружение командой `.venv\Scripts\Activate.ps1`.

```bash
git clone https://github.com/Fedodor/api_final_yatube.git
cd api_final_yatube
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --require-hashes -r requirements.txt
cd yatube_api
python manage.py migrate
DJANGO_DEBUG=1 python manage.py runserver
```

В локальном режиме Django раздаёт статику для документации. Открой [ReDoc](http://127.0.0.1:8000/redoc/) или запроси первые пять публикаций.

```bash
curl 'http://127.0.0.1:8000/api/v1/posts/?limit=5&offset=0'
```

| Маршрут | Назначение |
| --- | --- |
| `POST /api/v1/jwt/create/` | Получить токены по имени пользователя и паролю |
| `GET /api/v1/groups/` | Посмотреть группы |
| `POST /api/v1/posts/{id}/comments/` | Оставить комментарий |
| `GET /api/v1/follow/` | Посмотреть свои подписки |

Для запросов от имени пользователя передай заголовок `Authorization: Bearer <access>`.

## Настройки и зависимости

По умолчанию отладка выключена, разрешены только локальные адреса. Для локальной разработки можно задать `DJANGO_DEBUG=1`. Допустимые хосты перечисли в `DJANGO_ALLOWED_HOSTS` через запятую.

Без `DJANGO_SECRET_KEY` каждый процесс генерирует случайный ключ. При перезапуске старые сессии и JWT перестанут работать. Для постоянного окружения сгенерируй отдельный ключ для каждого приложения и сохрани его в хранилище секретов. Если использовался ключ из старой версии кода, замени его.

```bash
export DJANGO_SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(64))')"
```

Прямые зависимости перечислены в `requirements.in`. Чтобы обновить зафиксированные версии и хеши, выполни команды из корня проекта с установленным [uv](https://docs.astral.sh/uv/).

```bash
uv pip compile --upgrade --python-version 3.12 --universal --generate-hashes requirements.in -o requirements.txt
uvx pip-audit --strict --disable-pip --require-hashes -r requirements.txt
```

Pillow проверяет изображения в поле `Post.image`. Для версии 13.0.0 аудит сообщает о [CVE-2026-137940](https://github.com/advisories/GHSA-rr9w-vmjp-9cg9) в `ImageMath`. Проект не использует этот модуль. Пока в уведомлении нет исправленной версии, CI выводит предупреждение. Когда исправление появится, проверка потребует обновления.

## Проверка

Из корня репозитория выполни `python -m pytest`. В [коллекции Postman](postman_collection) есть дополнительные сценарии работы с API.
