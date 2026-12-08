# DRF N+1 Demo

A small Django REST Framework project that demonstrates the N+1 query problem and how to fix it with `select_related`.

## Prerequisites

- Python 3.12 or newer
- pip

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser   # optional, to add data via /admin/
python manage.py runserver
```

## Usage

Add some authors and books through the admin at `http://127.0.0.1:8000/admin/`, then call:

```
GET http://127.0.0.1:8000/api/books/
```

Example response item:

```json
{ "id": 1, "title": "Some Book", "author_name": "Some Author" }
```

To see the N+1 behavior, swap in `Book.objects.all()` (kept as a comment in the view) and compare the number of queries.
