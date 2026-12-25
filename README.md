# Ward Operations Dashboard — local starter

Themba Hospital Orthopaedics | Sprint 1 foundation | demo only, fictional data only.

The local demo supports staff registration, membership review, patient files and a shared orthopaedic ward board. Use fictional records only. Keep development services on localhost; the hosted demo is described below.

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

## Staff sign-in

After upgrading to the latest migration, run `.\.venv\Scripts\python.exe -m app.modules.auth.bootstrap` from backend only for an empty installation. Existing demo administrators can sign in as `admin@example.org` at http://127.0.0.1:5173.

Sign in, refresh to verify your approved memberships, then sign out and refresh again. Each device has an independent session. Authenticated API activity refreshes the 15-minute idle window, up to 12 hours from login. System status checks do not extend your session.

Login, logout and membership review POST requests require the `X-Wards-Request: 1` header. The React page supplies this header. The Vite proxy preserves the original host for same-origin checks.

## Try membership review

1. Sign in as the administrator in a normal window. Use a private window for the applicant so each account has its own session.
2. In the private window, choose **Register as staff**. Use a new fictional email such as `nurse.demo@example.org`, choose Demo Orthopaedic Hospital and select Nurse. The other roles are Medical Intern, Medical Officer, Registrar Doctor and Consultant. Choose a demo password of 15–128 characters.
3. Sign in as the applicant. Check that the hospital shows **Awaiting approval**.
4. In the normal window, choose **Review staff requests** or **Refresh requests**. Check the applicant's email, role and hospital before approving. Confirm the decision.
5. Refresh the private window. The nurse should see the approved role without administrator controls.
6. To test rejection, repeat with another new fictional address and choose **Reject**. The applicant should see a rejected status without hospital access.

Registration is for new accounts. Reusing an existing email leaves its password and memberships unchanged. The current demo supports one decision per request. Reapplication and adding hospitals to existing accounts are future work.

## Try patient registration

1. Sign in as an approved doctor of any grade, select **Patient files** for the right hospital and search by the full fictional file number.
2. If there is no match, choose **Register patient**. Enter a fictional file such as `26/000456` and select **Unknown**. Leave unknown values blank.
3. On the card, choose **Edit patient**, change the identity to **Known**, enter fictional names and save. Search by surname or file number and check that the same card opens.
4. Search accepts parts of names in either order, complete South African ID numbers and complete file numbers. A duplicate file number is blocked within that hospital. Review possible ID or name and birth date matches before saving separately.

The Files department issues the permanent number. Enter two year digits, a slash and the issued digits, including leading zeros. Older year prefixes are valid. File numbers cannot be edited on the card. ID numbers are checked for 13 digits only. No patient records are merged automatically.

## Try an admission and transfer

1. As an administrator, open **Ward board → Setup**. The migration adds Ward 2 and Chilli 1 to the existing Demo Orthopaedic Hospital. New hospitals start with an empty setup. Add a cubicle such as Cubicle A to Ward 2. Add a fictional transfer hospital to the list shared with future outreach workflows.
2. Optionally choose **Start my call**. A second approved doctor in a private window can admit patients onto the current call. Opening a call is never required to admit.
3. Choose **+ Admit patient**, search by fictional file number, open the card and choose **Admit patient**. Leave the time blank for the current server time or enter a time in South African local time.
4. Select **Internal** and a referring department. Add a diagnosis, reason and location. Try **Other ward** with a fictional department as the primary discipline. Choose **Admit**.
5. Check the board and the call register. Closing a call leaves the admission open. The register uses admission time to attribute backdated admissions, including elective admissions.
6. Select the patient, add a consultation note, then **Move** to Ward 2 and Cubicle A. Change the primary discipline to Orthopaedics on takeover. Check location history and length of stay. You can also discharge from the original ward without moving.
7. **Update plan** supports surgical management, awaiting operation, proposed date and delay reason. **Discharge** ends the current placement and admission. Reopen the file through Patient files to edit optional AO/OTA and follow-up outcome fields.

Refresh the board for changes from other doctors. A stale card cannot overwrite a more recent update. Reopen or refresh the admission before retrying. Only fictional data belongs in this local demo.

## Ward-round views

Open **Ward board** and choose **List**, **Stage**, **Cubicle** or **Theatre**. The layout, search, filters and register selection stay in memory while you open a card and return to the board. Staff home and sign-out clear them.

- **Stage** groups active admissions into Under care, Awaiting procedure, Booked for theatre and Post-op. A proposed date does not establish a theatre booking. Call registers also show discharged admissions.
- **Theatre** lists confirmed procedures by scheduled date, plus the backlog of postponed and awaiting procedures. The date filter applies to confirmed bookings. Select a row to open the patient card.
- **Cubicle** groups cards by ward and cubicle, with separate groups for locations such as casualty or awaiting bed. Select a destination on an active card and confirm the file number and location. This keeps the primary discipline. For a handover to a different discipline use **Open patient card → Move**.
- Search filters the selected register by file, name, initials, diagnosis, location, admitting doctor, source or plan. **Stats** uses active admissions within the filtered results. The average stay is elapsed time at the last refresh.

## Try a theatre case

Use fictional data only. Upgrade the local development database to `0007_theatre` before starting the updated API.

1. As an approved doctor, open an active patient's card. Choose **Edit diagnosis** or **+ Add diagnosis**. Fractures support a bone, a long-bone position and an optional Gustilo grade for open fractures. Study fields remain editable after discharge.
2. Use **Update plan** to select surgical management and awaiting operation. Entering a proposed date keeps the patient in Awaiting procedure.
3. Choose **Theatre → + New booking**. Check the planned procedure, theatre date and urgency. Confirm and check **Ward board → Stage** and **Theatre**.
4. Try **Postpone** with a reason. The procedure returns to the backlog. **Rebook** confirms a new date while retaining the original entry. A cancelled booking is final and requires a new booking to proceed.
5. Choose **Record operation** and enter the actual surgeon, procedure, start and finish in SAST. The times must fall after admission and no later than now. Confirming completion locks the booking. Review the history and Post-op column.
6. Complete or cancel any remaining open bookings before discharge. The theatre history remains on the card.

## Hosted demo (Render)

Fictional data only. `render.yaml` defines one web service and one PostgreSQL database. The `Dockerfile` builds React, serves it from FastAPI at a single address, and applies migrations at each start. Render deploys each push to `main`.

1. In Render choose **New → Blueprint**, connect this repository and apply. Check the current plan limits and prices first. Free databases expire.
2. When the service is live, copy the database's **External Database URL** from Render. From `backend` on your own computer run `.\.venv\Scripts\python.exe -m app.modules.auth.bootstrap --hosted`. Paste the URL at the hidden prompt, confirm the database name, then choose the administrator's email and a password not used anywhere else. This only works on an empty installation and saves nothing on your computer.
3. Sign in at the Render address.

Settings: `DATABASE_URL` comes from the Render database. `CLIENT_IP_HEADER` names the header holding the visitor's address. Set it only when the hosting proxy always overwrites that header. Leave it unset locally.

Sign-in limits over 15 minutes: 5 failures per visitor and account, 30 per visitor, 100 per account. Registration allows 10 requests per visitor per hour. Counts are kept in memory, so run one server process; a restart clears them.

## Verification

Run the backend tests above and `npm run build` from frontend. The tests use SQLite. On PostgreSQL, check `alembic current` and `alembic check` using the backend virtual environment. Migration `0005_admissions` adds unit operations and append-only admission events. Migration `0006_doctor_grades` adds the doctor grades; existing `doctor` memberships keep working.
