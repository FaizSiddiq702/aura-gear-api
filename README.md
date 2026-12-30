# Aura Gear API

Backend for the B2B catalogue site of a riding gear manufacturer. Visitors browse products and ask for samples or bulk quotes. Admins manage the catalogue, page content and inquiries.

Built with Python 3.13, FastAPI, SQLAlchemy 2, Alembic and MySQL 8.

## What it does

**Public**
- Categories, subcategories and products, with filters, name search and paging
- Page content, testimonials and gallery
- Inquiry form for samples and bulk orders

**Admin**
- Login with short-lived access tokens and longer refresh tokens
- Create, update and delete for all content
- Inquiry workflow: `new`, `in_review`, `quoted`, `closed`, `archived`
- Image upload to local disk or S3

## Run it

You need Python 3.12 or newer, and Docker for MySQL.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env        # then set JWT_SECRET, the file shows how to generate one
docker compose up -d --wait
alembic upgrade head
ADMIN_EMAIL=you@example.com ADMIN_PASSWORD='at least 12 characters' python -m scripts.seed
uvicorn app.main:app --reload --port 8001
```

API docs: http://localhost:8001/docs. Log in with `POST /api/v1/admin/auth/login`, then paste the access token into **Authorize**.

## Tests

```bash
pytest
```

Tests use SQLite by default and need no setup. To run them on MySQL, set `TEST_DATABASE_URL` to an empty test database, because every table is cleared after each test. CI runs both.

## Layout

```
app/api/routes   HTTP routes: public, auth, admin
app/services     Catalogue rules, login, shared create/update/delete
app/models       Database tables
app/schemas      Request and response shapes
app/utils        Paging and image storage
alembic          Database migrations
```

## Decisions worth knowing

- **Visibility is decided in one place.** Every public product read starts from `products_query()` in `catalog_service.py`, so a draft product or a product in a hidden category cannot appear through a list, a direct link or the inquiry form.
- **Admins are read from the database on every request.** It costs one query, and disabling an account works at once instead of when the token expires.
- **Uploads don't trust the client.** The file type is read from the first bytes, the name is generated, and the folder is limited to simple names.
- **The app won't start without a real `JWT_SECRET`.** There is no default to forget about.
- **A product with inquiries can't be deleted.** The API answers 409. Set its status to `archived` instead.

Every response has the same shape:

```json
{ "success": false, "data": null, "error": { "code": "NOT_FOUND", "message": "Product not found", "details": null } }
```

## Known limits

- No rate limiting on login or the inquiry form
- Refresh tokens can't be revoked one by one. Disabling the admin blocks all of that admin's tokens
- All admins have the same rights. The `role` column is stored but not used yet
- Product and category images are managed by admins but not returned by the public catalogue yet
- In S3 mode the bucket policy has to allow public reads
