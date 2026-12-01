# Django ORM Food Order Management System

A minimal Django application for managing food orders with SQLite, Django's
ORM, and the built-in Django Admin interface.

## Requirements

- Python
- Django installed in the selected Python environment

The repository's `env1` virtual environment is ignored by Git. Activate it
before running the application:

```powershell
.\env1\Scripts\Activate.ps1
```

## Run locally

```powershell
python -m django --version
python manage.py migrate
python manage.py runserver
```

Open <http://127.0.0.1:8000/> or <http://127.0.0.1:8000/admin/> to use the
default Django Admin interface. The first migration seeds five sample orders
only when the database has no orders.

Create an administrator with `python manage.py createsuperuser`, then sign in
to add, edit, or delete food orders.

Run checks and tests with:

```powershell
python manage.py check
python manage.py test
```
