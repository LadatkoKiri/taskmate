# TaskMate — планувальник завдань

TaskMate — навчальний вебзастосунок на Django для створення та контролю навчальних і повсякденних завдань.

## Можливості

- Перегляд усіх завдань.
- Створення, редагування та видалення завдань.
- Статуси: «Не розпочато», «У процесі», «Виконано».
- Пріоритет: низький, середній або високий.
- Дата завершення та опис завдання.
- Адмін-панель Django.
- Read-only API `GET /api/tasks/`.
- Тести для основних сторінок та API.

## Встановлення та запуск (Windows PowerShell)

Відкрий PowerShell у папці `taskmate` і виконай:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Відкрий:
- Головна сторінка: http://127.0.0.1:8000/
- Створити завдання: http://127.0.0.1:8000/tasks/new/
- Адмін-панель: http://127.0.0.1:8000/admin/
- API: http://127.0.0.1:8000/api/tasks/

## Перевірка

```powershell
python manage.py test
```

## Розгортання на Render

Репозиторій містить конфігурацію `render.yaml` для автоматичного створення
Django-сервісу та PostgreSQL-бази даних.

1. Запуште зміни до GitHub.
2. У Render Dashboard натисніть **New → Blueprint**.
3. Підключіть репозиторій `LadatkoKiri/taskmate` і застосуйте Blueprint.
4. Після завершення збірки відкрийте URL сервісу `taskmate`.

Render автоматично встановлює залежності, збирає статичні файли,
застосовує міграції та запускає Gunicorn.

> Для production-розгортання потрібно окремо налаштувати секретний ключ, `DEBUG=False`, `ALLOWED_HOSTS`, базу даних та HTTPS.
