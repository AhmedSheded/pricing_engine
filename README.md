# Hotel Pricing Engine

A production-ready backend for hotel price recommendations using Django REST Framework and PySpark ETL.

## Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and configure.
3. Run migrations: `python manage.py migrate`
4. Start server: `python manage.py runserver`
5. For ETL: See `etl/README.md` (note: inline in docs/ETL.md)

## Testing

Run `pytest` for unit/integration tests.

## Deployment

See docs/DEPLOYMENT.md for AWS setup.