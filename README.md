# DRF N+1 Demo

A small Django REST Framework project that demonstrates the N+1 query problem and how to fix it with `select_related`, `prefetch_related` and `annotate`.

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

| Endpoint | Fix | Example response item |
| --- | --- | --- |
| `GET /api/books/` | `select_related('author')` | `{ "id": 1, "title": "Some Book", "author_name": "Some Author" }` |
| `GET /api/authors/` | `prefetch_related('books')` | `{ "id": 1, "name": "Some Author", "books": ["Some Book"] }` |
| `GET /api/authors/book-count/` | `annotate(Count('books'))` | `{ "id": 1, "name": "Some Author", "book_count": 1 }` |

To see the N+1 behavior, swap in the `.all()` queryset (kept as a comment in each view) and compare the number of queries.
