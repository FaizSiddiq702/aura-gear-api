# AuraGearBackend
Backend FastAPI application for Aura Gear.

## Setup
```bash
# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your database credentials
```

## Media Storage
- Local uploads are stored in `UPLOAD_DIR` (default `uploads/`) and served at `/uploads/*`.
- Set `STORAGE_MODE=s3` and configure `S3_BUCKET`, `S3_REGION`, `S3_ACCESS_KEY`, `S3_SECRET_KEY` to upload to S3.

## Run (dev)
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8001
```

## Migrations
```bash
# Apply migrations
alembic upgrade head

# Create new migration
alembic revision --autogenerate -m "description"
```

## Seed Admin User
```bash
PYTHONPATH=. python scripts/seed_admin.py
```

## Tests
```bash
pytest
```

## Quality Gates
```bash
# Format check (if using black/ruff)
# Lint check
# Unit tests
pytest -v
```
