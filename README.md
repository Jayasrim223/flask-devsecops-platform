# Flask DevSecOps Platform

A Dockerized Flask application with a `/health` endpoint, Gunicorn, Pytest, and GitHub Actions CI.

## Features
- Flask web app
- Health check endpoint
- Automated tests with Pytest
- Dockerized with Gunicorn
- CI with GitHub Actions

## Run locally
```bash
python run.py
```

## Run with Docker
```bash
docker build -t flask-devsecops-platform:1.0 .
docker run -p 5000:5000 flask-devsecops-platform:1.0
```

## Test
```bash
python -m pytest
```
