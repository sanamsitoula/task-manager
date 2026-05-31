# Task Manager

A full-stack CRUD application for managing tasks, built with Flask, PostgreSQL, Docker, and Jenkins CI/CD.

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Backend   | Python Flask + SQLAlchemy |
| Database  | PostgreSQL 16 (Alpine) |
| Frontend  | Vanilla HTML/CSS/JS |
| API Docs  | Swagger UI (OpenAPI 3.0) |
| Container | Docker + Docker Compose |
| CI/CD     | Jenkins (Declarative Pipeline) |

## Quick Start

```bash
git clone https://github.com/sanam.ctaula/task-manager.git
cd task-manager
docker compose up -d
```

The app will be available at **http://localhost:5000**.

| Service | URL |
|---------|-----|
| Web UI  | http://localhost:5000 |
| API     | http://localhost:5000/api/health |
| API Docs| http://localhost:5000/docs |

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET    | `/api/health` | Health check |
| GET    | `/tasks` | List all tasks |
| POST   | `/tasks` | Create a task |
| GET    | `/tasks/<id>` | Get a task |
| PUT    | `/tasks/<id>` | Update a task |
| DELETE | `/tasks/<id>` | Delete a task |

## Project Structure

```
task-manager/
├── app/
│   ├── __init__.py        # Flask application factory
│   ├── config.py          # App configuration
│   ├── models.py          # SQLAlchemy Task model
│   ├── routes.py          # API routes (CRUD + UI + Swagger spec)
│   ├── templates/
│   │   ├── index.html     # Task Manager web UI
│   │   └── swagger.html   # Swagger UI page
│   ├── init.sql           # DB schema + seed data
│   └── requirements.txt   # Python dependencies
├── tests/
│   └── test_api.py        # 7 pytest tests (in-memory SQLite)
├── docker-compose.yml     # db + app + jenkins services
├── Dockerfile             # python:3.12-slim image
├── Jenkinsfile            # Declarative CI/CD pipeline
├── wsgi.py                # Gunicorn entry point
└── .gitignore
```

## Setup Guide

### Prerequisites

- [Docker Desktop](https://docs.docker.com/get-docker/)
- [Git](https://git-scm.com/)
- (Optional) [Python 3.12+](https://www.python.org/) for local development

### 1. Clone and Run

```bash
git clone https://github.com/sanam.ctaula/task-manager.git
cd task-manager
docker compose up -d
```

Wait ~10 seconds for the database to initialize, then visit http://localhost:5000.

### 2. Verify

Check the health endpoint:

```bash
curl http://localhost:5000/api/health
```

List tasks:

```bash
curl http://localhost:5000/tasks
```

### 3. Run Tests Locally (without Docker)

```bash
pip install -r app/requirements.txt
python -m pytest tests/ -v
```

Tests use an in-memory SQLite database, no PostgreSQL needed.

### 4. Run Locally with PostgreSQL

```bash
pip install -r app/requirements.txt
set DATABASE_URL=postgresql://taskuser:taskpass@localhost:5432/taskdb
python -m flask --app app run
```

### 5. Jenkins CI/CD

The `Jenkinsfile` defines a declarative pipeline:

1. **Checkout** — pull from Git
2. **Install** — `pip install -r app/requirements.txt`
3. **Test** — `python -m pytest tests/ -v`
4. **Build** — `docker compose build app`
5. **Deploy** — `docker compose up -d db app`

To use Jenkins:

```bash
docker compose up -d jenkins
```

Open http://localhost:8080 and unlock Jenkins using the initial admin password:

```bash
docker exec task-manager-jenkins-1 cat /var/jenkins_home/secrets/initialAdminPassword
```

Install the suggested plugins, create a pipeline job pointing to this GitHub repo, and Jenkins will read the `Jenkinsfile`.

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `DATABASE_URL` | `postgresql://taskuser:taskpass@db:5432/taskdb` | PostgreSQL connection string |

### Commands

| Command | Description |
|---------|-------------|
| `docker compose up -d` | Start all services |
| `docker compose up -d --build app` | Rebuild and restart app |
| `docker compose down` | Stop all services |
| `docker compose logs -f app` | Follow app logs |
| `python -m pytest tests/ -v` | Run tests |
