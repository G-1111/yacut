# YaCut — сервис сокращения ссылок

## Описание проекта

YaCut — веб-приложение для создания коротких ссылок
и загрузки файлов на Яндекс Диск.

Сервис позволяет преобразовывать длинные URL-адреса
в короткие ссылки, удобные для хранения и обмена.

### Основные возможности

- Создание коротких ссылок.
- Автоматическая генерация уникальных идентификаторов.
- Возможность указать собственный короткий идентификатор.
- Проверка уникальности коротких ссылок.
- Перенаправление на оригинальный URL.
- Асинхронная загрузка файлов на Яндекс Диск.
- Создание коротких ссылок на загруженные файлы.
- Работа с сервисом через REST API.

## Стек технологий

- Python
- Flask
- Flask-SQLAlchemy
- Flask-WTF
- Flask-Migrate
- SQLite
- Jinja2
- aiohttp
- asyncio
- HTML, CSS, Bootstrap
- Pytest
- REST API
- Yandex Disk API

## Установка и запуск проекта

### 1. Клонировать репозиторий

```bash
git clone https://github.com/G-1111/yacut.git
cd yacut
```

### 2. Создать виртуальное окружение

```bash
python -m venv venv
```

Активировать виртуальное окружение:

Windows:

```bash
source venv/Scripts/activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

### 3. Установить зависимости

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Настроить переменные окружения

Создать файл `.env` в корневой директории проекта:

```env
FLASK_APP=yacut
SECRET_KEY=your_secret_key
DATABASE_URI=sqlite:///db.sqlite3
DISK_TOKEN=your_yandex_disk_token
```

Описание переменных:

- `FLASK_APP` — название Flask-приложения.
- `SECRET_KEY` — секретный ключ приложения.
- `DATABASE_URI` — строка подключения к базе данных.
- `DISK_TOKEN` — OAuth-токен для доступа к Яндекс Диску.

### 5. Применить миграции

```bash
flask db upgrade
```

### 6. Запустить приложение

```bash
flask run
```

Приложение будет доступно по адресу:

http://127.0.0.1:5000/

## REST API

### Создание короткой ссылки

POST `/api/id/`

Пример запроса:

```json
{
    "url": "https://www.python.org/",
    "custom_id": "python"
}
```

Пример ответа:

```json
{
    "url": "https://www.python.org/",
    "short_link": "http://127.0.0.1:5000/python"
}
```

### Получение оригинальной ссылки

GET `/api/id/python/`

Пример ответа:

```json
{
    "url": "https://www.python.org/"
}
```

## Тестирование

Для запуска тестов выполнить команду:

```bash
pytest
```

## Автор

GitHub: https://github.com/G-1111
