# Alert Monitoring Service

Production-style backend service built using FastAPI.

## Tech Stack
- Python 3.11
- FastAPI
- SQLAlchemy
- SQLite
- Docker
- Pytest

## Features
- Create alert via REST API
- Retrieve all alerts
- Health check endpoint
- Layered architecture (routes, services, models)
- Dockerized deployment

## Run Locally

pip install -r requirements.txt
uvicorn app.main:app --reload

Open: http://127.0.0.1:8000/docs

## Run with Docker

docker build -t alert-service .
docker run -p 8000:8000 alert-service
