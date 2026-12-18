# Student Management System (Django)

A basic Django CRUD application for managing student records.

## Features
- Create student records
- Read/list and search student records
- Update student details
- Delete records with a confirmation page
- Form validation and unique roll number/email checks
- SQLite database and Django admin integration

## Setup

Use Python 3.10 or newer. From the folder containing `manage.py`:

```bash
python -m venv venv
```

Activate the environment:
- Windows: `venv\\Scripts\\activate`
- macOS/Linux: `source venv/bin/activate`

Install dependencies and prepare the database:

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

Optional admin account:

```bash
python manage.py createsuperuser
```

Then open http://127.0.0.1:8000/admin/.

## CRUD URLs
- `/students/add/` — Create
- `/students/` — Read, search and list
- `/students/<id>/edit/` — Update
- `/students/<id>/delete/` — Delete
