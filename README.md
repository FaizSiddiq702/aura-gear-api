# AuraGearBackend
Backend FastAPI application for Aura Gear.

## Setup
- Copy `.env.example` to `.env` and set database credentials
- Install dependencies: `pip install -r requirements.txt`

## Media Storage
- Local uploads are stored in `UPLOAD_DIR` (default `uploads/`) and served at `/uploads/*`.
- Set `STORAGE_MODE=cloud` and configure `S3_BUCKET`, `S3_REGION`, `S3_ACCESS_KEY`, `S3_SECRET_KEY` to upload to S3.

## Run (dev)
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Migrations
- Initialize DB: `alembic revision --autogenerate -m "init"`
- Apply migrations: `alembic upgrade head`

## Seed
```bash
python scripts/seed.py
```

## Tests
```bash
pytest
```
