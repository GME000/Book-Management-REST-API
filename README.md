# Book Management REST API

A minimal Django REST Framework project implementing a Book API with JWT authentication, filtering, searching, ordering, pagination, and throttling.

## Quick start

Install dependencies:

```bash
pip install -r requirements.txt
```

Run migrations and start server:

```bash
python manage.py migrate
python manage.py runserver
```

Obtain tokens:

- `POST /api/token/` with username/password to get `access` and `refresh`
- `POST /api/token/refresh/` with `refresh` to get new `access`

API endpoints:

- `GET /books/` list books
- `GET /books/<id>/` retrieve a book
- `POST /books/` create (authenticated)
- `PUT/PATCH /books/<id>/` update (authenticated)
- `DELETE /books/<id>/` delete (authenticated)

Supports query params: `?search=...&ordering=...&page=...&category=...&author=...`