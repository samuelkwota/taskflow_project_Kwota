# TaskFlow (Django) - Enhanced

This repository contains TaskFlow, a simple task management web app built with Django.

## Features
- Add, edit, delete tasks
- Task detail page
- User authentication (register, login, logout) using Django's auth system
- Bootstrap-based responsive UI + custom CSS
- SQLite database (default) for persistence

## Running locally

1. Create and activate a virtual environment (recommended):

```bash
python -m venv venv
source venv/bin/activate    # on Windows: venv\Scripts\activate
pip install django
```

2. Apply migrations:

```bash
python manage.py migrate
```

3. Create a superuser (optional, for admin panel):

```bash
python manage.py createsuperuser
```

4. Run the development server:

```bash
python manage.py runserver
```

5. Open `http://127.0.0.1:8000/` in your browser.

## Notes
- The module plan you previously uploaded is included here as a reference: `/mnt/data/cse310_module_plan_online (1).docx`

## Files of interest
- `tasks/models.py` — Task model (linked to owner)
- `tasks/views.py` — Views for list/detail/add/edit/delete and registration
- `tasks/templates/` — All Django templates (Bootstrap-powered)
- `tasks/static/css/custom.css` — Custom CSS

