# Issue Tracker

A full-stack application for tracking and managing issues.

## Tech Stack

**Backend:** FastAPI, SQLAlchemy, PostgreSQL, Alembic
**Frontend:** React, Vite
**DevOps:** Docker, Docker Compose

## Prerequisites

- Docker
- Docker Compose

## Quick Start

1. Clone the repository:
```bash
git clone <repository-url>
cd issue-tracker
```

2. Start the application with Docker Compose:
```bash
docker-compose up --build
```

3. Access the application:
- **Frontend:** http://localhost:5173
- **Backend API:** http://localhost:8000
- **API Docs:** http://localhost:8000/docs

## Local Development (without Docker)

### Backend

1. Create virtual environment:
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env
```

4. Run the backend:
```bash
uvicorn app.main:app --reload
```

### Frontend

1. Install dependencies:
```bash
cd frontend
npm install
```

2. Run the development server:
```bash
npm run dev
```

## Project Structure

```
issue-tracker/
├── backend/
│   ├── app/
│   │   ├── routers/
│   │   ├── services/
│   │   ├── repositories/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── core/
│   │   └── main.py
│   ├── tests/
│   ├── alembic/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── pyproject.toml
├── frontend/
│   ├── src/
│   ├── Dockerfile
│   ├── package.json
│   └── vite.config.js
├── infra/
│   └── terraform/
├── docker-compose.yml
├── .github/
│   └── workflows/
└── README.md
```

## Database Migrations

```bash
# Create a new migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head
```

## Testing

```bash
# Run backend tests
cd backend
pytest

# Run with coverage
pytest --cov=app
```

## Linting & Type Checking

```bash
cd backend

# Format with ruff
ruff format .

# Lint with ruff
ruff check .

# Type check with mypy
mypy app
```

## License

MIT
