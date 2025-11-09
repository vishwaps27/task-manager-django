# Task Manager API (Django + DRF)

This is a complete Django REST Framework implementation of the Task Manager API with JWT auth, Swagger docs, pagination, filtering and role-based permissions.

## Quick setup

1. Create virtualenv & install requirements

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\\Scripts\\activate
pip install -r requirements.txt
```

2. Run migrations

```bash
python manage.py migrate
```

3. Create superuser (optional)

```bash
python manage.py createsuperuser
```

4. Run server

```bash
python manage.py runserver
```

## API endpoints

- `POST /api/auth/register/` - register new user (username, password)
- `POST /api/auth/login/` - obtain JWT (`username`, `password`) -> returns `access` and `refresh`
- `POST /api/auth/refresh/` - refresh access token
- `GET /api/tasks/` - list tasks (authenticated). Admin sees all, users see their own.
- `POST /api/tasks/` - create task (authenticated)
- `GET /api/tasks/{id}/`, `PUT /api/tasks/{id}/`, `DELETE /api/tasks/{id}/`

## Filtering & Pagination

- Pagination: `?page=2` (page size is 10 by default)
- Filter by completed: `?completed=true` or `?completed=false`
- Search: `?search=keyword` (searches title and description)

## API docs

- Swagger UI: `/swagger/`
- ReDoc: `/redoc/`

## Running tests

```bash
python manage.py test
```

Notes:
- For production, set `DEBUG=0`, configure `ALLOWED_HOSTS`, use a production database, and secure SECRET_KEY.
