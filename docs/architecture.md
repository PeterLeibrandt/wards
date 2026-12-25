# Architecture — Sprint 1
Status: implementation starting point. Reference: Functional Requirements v0.4 and Conceptual ERD v0.2 (25 Dec 2026).

## Modular monolith
React -> HTTP JSON /api/v1 -> FastAPI -> SQLAlchemy -> PostgreSQL.
The dev server proxies /api to the backend. Production hosting, TLS and sign-in deployment decisions remain separate; no real clinical data is permitted during demonstration.
Backend routers validate requests and authorize actions; service layer owns workflow rules and transaction boundaries; database layer persists and constrains data. Each future module (patients, wards, calls, theatre, clinic, outreach, stock, reports) lives in the same app and database.

## Authorization design before any clinical routes
- One account per staff member; Argon2id password hashing, no plaintext passwords. Normalize account email consistently.
- Proposed web auth: server-side revocable session, HttpOnly cookie, SameSite and secure cookies under HTTPS; CSRF protection on mutations. Localhost only during initial development. Do not store auth tokens in browser localStorage.
- Every authorized request uses server-verified account and approved hospital membership. Role-level plus hospital-level checks prevent cross-hospital access. Admin is a doctor with additional rights. Medical interns, medical officers, registrars and consultants all have doctor access; the older `doctor` role remains valid for existing accounts but cannot be requested.
- Nurses get restricted clinic/stock/statistics routes, never patient card or ward endpoints. No clinical endpoint should be implemented without a permission dependency.
- Record significant actions in append-only audit events. Reject silent overwrites and unauthorized direct API calls. Use fictional data only.

## Planned Sprint 1 API
Prefix: /api/v1. System, staff authentication, membership review, patient registration and unit operations are implemented.
| Method | Path | Responsibility |
|---|---|---|
| GET | /health | API process health |
| GET | /ready | PostgreSQL connectivity (not migration completeness) |
| GET | /auth/hospitals | List active hospital names and IDs for registration |
| POST | /auth/register | Create a staff account with pending membership |
| POST | /auth/login | Create session |
| POST | /auth/logout | Revoke session |
| GET | /auth/me | Current account, approved memberships and separate request statuses |
| GET | /hospitals/{hospital_id}/requests | Hospital administrators list pending staff |
| POST | /hospitals/{hospital_id}/requests/{membership_id} | Hospital administrators decide a pending request |
| GET/POST | /hospitals/{hospital_id}/wards | Read configured wards / admin create |
| POST | /hospitals/{hospital_id}/wards/{ward_id}/cubicles | Admin create cubicle |
| POST | /hospitals/{hospital_id}/patients/search | Search by name, file or ID in the request body |
| POST | /hospitals/{hospital_id}/patients | Register a patient with an issued file number |
| GET/PUT | /hospitals/{hospital_id}/patients/{patient_id} | View or replace demographics with a version check |
| POST | /hospitals/{hospital_id}/outreach-sites | Administrator adds a shared transfer site |
| POST | /hospitals/{hospital_id}/calls | Open a call for the signed-in doctor |
| GET | /hospitals/{hospital_id}/calls/{call_id} | List admissions attributed to that call |
| POST | /hospitals/{hospital_id}/calls/{call_id}/close | Close own call or close as administrator |
| GET/POST | /hospitals/{hospital_id}/patients/{patient_id}/admissions | History or new admission, including current location |
| GET | /hospitals/{hospital_id}/ward-board | Current placement and active admissions |
| POST | /hospitals/{hospital_id}/admissions/{admission_id}/moves | Close old placement, open new; atomic |
| POST | /hospitals/{hospital_id}/admissions/{admission_id}/close | Close admission and placement; atomic |
| POST | /hospitals/{hospital_id}/admissions/{admission_id}/notes | Append consultation or progress note |
| POST | /hospitals/{hospital_id}/admissions/{admission_id}/plan | Replace operational management plan |
| POST | /hospitals/{hospital_id}/admissions/{admission_id}/injuries/{injury_id}/study | Edit optional study fields, including after discharge |
Hospital identity in the URL never grants access. Each patient operation requires an active doctor with approved membership at that active hospital. Requests return 401 for unauthenticated, 403 for forbidden, 404 for inaccessible resource identity, 409 for conflicts and 422 for invalid payloads.

## Patient identity

Each patient has a stable UUID and a permanent manually entered file number unique within the hospital, including unidentified patients. The issue year is independent of the admission year. Demographic edits retain both identifiers. Optional national ID and passport fields belong to the card. Referral details belong to each future admission. Searches, views, registrations and edits create append-only events. Search terms are excluded from event data and URLs.

## Membership review
Only an active doctor with approved administrator membership at the requested hospital may review staff. The server checks the session and membership for every request. An administrator can approve or reject the requested role. The decision cannot promote the applicant to administrator or change the role.

The decision endpoint accepts `{"decision":"approved"}` or `{"decision":"rejected"}`. A transaction locks the application, updates its status and inserts a review referencing both memberships within the hospital. PostgreSQL blocks updates, deletes and truncation of review history. A repeated decision returns 409. A request belonging to a different hospital returns 404 to an otherwise authorized reviewer.

## Unit operations

All approved doctors in the hospital share active admissions. The admitting membership records provenance. The source, physical location and primary treating discipline are independent. An external source references a configured outreach site. An internal source names its referring ward or department. An active admission always has a current stay, even while awaiting a bed. Changing the primary discipline can start a new stay at the same location.

The database allows one active admission per hospital and patient, one open stay per admission and one open call per hospital. The initial stay starts at admission. Each transfer closes and opens stays at one timestamp. Discharge closes both records. The board computes elapsed time from admission to discharge or the time of refresh. Changes require the current version. Notes retain author, time and type.

The call register uses an admission reference and admission time. Calls cover the interval from opening inclusive to closing exclusive. A hospital-specific transaction lock serializes call changes and attribution. Starting a call records the signed-in doctor. Closing a call never closes admissions. The board selector shows the latest 100 calls. No roster or outreach scheduling module is included.

## Diagnosis and theatre workflow

Migration `0007_theatre` adds nullable fracture fields and the append-only `theatre_entries` table. All routes below use the approved doctor permission and the hospital-scoped admission lock. Under `/api/v1/hospitals/{hospital_id}/admissions/{admission_id}` the supported requests are

| Method | Path | Responsibility |
|---|---|---|
| POST | /injuries | Add a diagnosis to an active admission |
| PUT | /injuries/{injury_id} | Replace one diagnosis and its study fields |
| POST | /theatre | Create a booking for a dated procedure |
| POST | /theatre/{booking_id} | Reschedule, postpone, cancel or complete a booking |

Each decision requires the current admission version and creates an audit event. The latest snapshot per booking determines its status. A booking consumes the admission's awaiting flag and retains the prior proposal in the snapshot. Distinct procedures can run concurrently on the same admission. The same procedure name cannot be open twice. Completion and cancellation are final. Discharge requires resolving open bookings.

The server assigns each active admission to one stage. A confirmed booking takes priority over waiting or postponed procedures, followed by a completed procedure, then under care. This means cancelling the only booking returns a patient to under care unless an earlier procedure was completed. The theatre list shows individual procedures even when multiple procedures share one board card. Operative details are returned on the patient history only.

## Build order
1. Prove connections and the foundation migration.
2. Bootstrap fictional hospital and admin using a local CLI with interactive password input; authentication, approval and authorization tests.
3. Add patient identities/identifiers, wards/cubicles, admissions/injuries, ward stays, audit. Use hospital-scoped composite FKs, partial unique index for one active admission and one active placement, transaction locks when moving/closing, and nullable unknown values.
4. Add secured API and React forms for the full patient journey. Test access denial, duplicate active admission, ward transfers, history and discharge.
Clinical follow-up and other modules build on this. Do not import patient data.
