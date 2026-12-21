# TaskMaster - Django To-Do List

## Setup

1. Install Python 3.10+.
2. Open a terminal in this folder.
3. Create and activate a virtual environment:
   - Windows: `py -m venv venv` then `venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv venv` then `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Create database tables: `python manage.py makemigrations todos` then `python manage.py migrate`
6. Start server: `python manage.py runserver`
7. Open http://127.0.0.1:8000/ and register an account.

## Included
- User registration, login and logout
- User-specific task data
- Create, edit, delete and complete tasks
- Priority, category and due date
- Search and status filtering
- Dashboard counts
- Django admin at `/admin/`

For production, set a strong secret key, set `DEBUG = False`, configure `ALLOWED_HOSTS`, HTTPS, and a production database.
