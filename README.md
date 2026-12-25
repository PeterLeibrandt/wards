# Ward Operations Dashboard — local starter
Themba Hospital Orthopaedics | Sprint 1 foundation | demo only, fictional data only.

This archive contains a React/Vite status page, versioned FastAPI health/readiness endpoints, SQLAlchemy foundation models and an initial Alembic migration. **No clinical functionality or login is implemented yet**. Do not use real patient records or expose this starter on the public internet.

## Directory layout
    backend/      FastAPI app, SQLAlchemy models, Alembic migrations, tests
    frontend/     React + Vite
    docs/         Sprint 1 architecture and planned API contracts

Target: `C:\development\project\wards`. Extract the archive contents into this directory only if empty (if it contains a repository or existing files, review them before merging). Open the directory in your editor. Git can be initialized after inspection; no remote repository is created by this archive.

## 1. Verify local prerequisites (PowerShell)
    python --version
    node --version
    npm --version
    psql --version

Use Python 3.11+ (3.12 recommended), a supported Node version compatible with Vite 6 (Node 22 LTS recommended), and local PostgreSQL. If `psql` isn't on PATH, use pgAdmin or the installed PostgreSQL bin directory instead.

## 2. Backend setup
From the project root, open PowerShell:
    cd backend
    python -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    Copy-Item .env.example .env

Create a dedicated local PostgreSQL database `wards_dev` and a login role `wards_app` that owns it. In pgAdmin you can create both using the UI (set your own strong local development password). Edit backend/.env with that role/password. If the password contains reserved URL characters, URL-encode them. Don't share or commit the .env file.

Run the initial migration only on your new local database:
    .\.venv\Scripts\python.exe -m alembic upgrade head
    .\.venv\Scripts\python.exe -m unittest discover -s tests -v
    .\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

Open http://127.0.0.1:8000/docs and check /api/v1/health (200). /api/v1/ready returns 200 only if a database connection can be made; 503 if not configured/unavailable. The Alembic migration creates hospitals, users and hospital_memberships; no accounts or passwords are seeded.

## 3. Frontend setup
In another PowerShell terminal inside the project root:
    cd frontend
    npm ci
    npm run dev

Open http://127.0.0.1:5173. The connection status page should show React running and FastAPI/PostgreSQL connected when configured. The Vite development proxy routes /api to localhost:8000; do not bypass the API to access the database.

## Next milestone
Build and test authentication plus hospital-scoped membership checks before exposing patient records. Then add the patient/admission/ward schema and secure workflow endpoints. Follow docs/architecture.md. The prototype, requirements and design documents remain separate project references; this starter includes no real data.

## Starter verification
The React production build passed, and the React dev-server proxy successfully reached FastAPI. Six automated tests passed (API system behavior and SQLAlchemy constraints using in-memory SQLite). Alembic generated the PostgreSQL migration SQL successfully. No PostgreSQL server was available in the build environment: applying the migration and checking readiness against your Windows database are the next local verification steps.
