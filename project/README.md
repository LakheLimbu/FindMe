# FindMe - Django Job Portal

This is a Django 5 job portal application built with Django templates (no JavaScript frameworks). It includes custom user model with roles (candidate, employer), Jobs and Assessments apps, and uses SQLite.

Quick start:

1. Create and activate a virtualenv and install requirements:

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Run migrations and create superuser:

```powershell
python manage.py migrate
python manage.py createsuperuser
```

3. Run development server:

```powershell
python manage.py runserver
```

Media files (CV uploads) are stored in `media/` during development.
