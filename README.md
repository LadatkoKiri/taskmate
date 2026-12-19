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

## Завантаження на GitHub

1. Створи порожній репозиторій `taskmate` на https://github.com/new.
2. Не додавай README або .gitignore через сайт.
3. У PowerShell у папці проєкту виконай:

```powershell
git init
git add .
git commit -m "Initial commit: TaskMate Django project"
git branch -M main
git remote add origin https://github.com/ТВІЙ_ЛОГІН/taskmate.git
git push -u origin main
```

Заміни `ТВІЙ_ЛОГІН` на свій GitHub username.

> Для production-розгортання потрібно окремо налаштувати секретний ключ, `DEBUG=False`, `ALLOWED_HOSTS`, базу даних та HTTPS.
