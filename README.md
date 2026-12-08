
# Python Task Manager

A full-stack task management application built using
Python FastAPI, PostgreSQL, HTML, CSS and JavaScript.

## Architecture

- Frontend: HTML, CSS, JavaScript
- Backend: Python FastAPI
- Database: PostgreSQL
- ORM: SQLAlchemy
- Testing: Pytest
- CI/CD: Azure DevOps YAML
- Hosting: Ubuntu VM

## Project Structure

python-task-manager/
  backend/
  frontend/
  database/
  infrastructure/
  scripts/
  docker-compose.yml

## Local Setup

### 1. Start PostgreSQL

docker compose up -d

### 2. Install backend dependencies

cd backend

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt

### 3. Start backend

uvicorn app.main:app --reload

### 4. Start frontend

python3 -m http.server 5500 --directory frontend

## API Documentation

http://localhost:8000/docs

## Health Check

http://localhost:8000/health

## Future Deployment

Deployment through Azure DevOps YAML pipeline
to an Ubuntu virtual machine.

