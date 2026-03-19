.PHONY: dev migrate worker test build

dev:
	docker-compose up

migrate:
	alembic upgrade head

makemigrations:
	alembic revision --autogenerate -m "migration"

worker:
	celery -A workers.celery_app.celery_app worker --loglevel=info

api:
	uvicorn api.main:app --host 0.0.0.0 --port 8000 --reload

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
