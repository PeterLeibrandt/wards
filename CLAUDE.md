# Ward Operations Dashboard (Themba Hospital Orthopaedics)

## What this is
Single-file React prototype `ward_dashboard_v3.jsx` (~3,900 lines): ward, theatre, clinic, calls, outreach and stock dashboard for the orthopaedic department. Stack: React hooks, lucide-react, recharts, SheetJS (xlsx). Inline styles with colour constants `C`. All state is in-memory in the top-level App (no backend yet).

## Goal
1. Rebuild as a multi-hospital app: React on Vercel, FastAPI + PostgreSQL on Render (Supabase is NOT used; see the addendum), with hospital isolation, role rules and an oversight role.
2. Pitch to many hospitals for data collection for the Oxford/UCT NIHR Global Injury adult long-bone/ankle fracture study (UCT HREC 212/2024; REDCap is used). A REDCap-aligned export is wanted once the CRFs / data dictionary are available.

## Hard rules
- POPIA: patients are identified by INITIALS plus X-ray number only. Never store full names. (Open question: printed forms show names on paper; the documents currently show initials.)
- Paediatric = 12 years and younger.
- Every "Other" option must show a required free-text box (diagnosis, bone, mechanism, close case, clinic reason, stock category, custom select options starting with "Other", cancellation, delay reason, outreach plan).
- Dates and times are Africa/Johannesburg (UTC+2). Note `todayISO()` uses UTC.

## Data model (key records)
- `Case` (ward record): id, wardId, cubicleId, patientName (initials), xrayNumbers[], noXray, fileNo (optional hospital file number), sex, age, diagnosis (label), diagnosisDetail {category fracture|softTissue|other, bone, position, fracSide (Left/Right/Both/N/A), note, limb, side, mechanism, plus Other texts}, admissionDate, callDate, injuryDate, openFracture, gustilo, polytrauma, dischargeDate, outcome, theatreBookings[], awaitingSurgery, awaitingSince, proposedOpDate, delayReason, delayOther.
- Theatre booking: status Booked/Done/Cancelled, bookingDate, procedure, surgeon, urgency, times, cancelReason/cancelNote, implants etc.
- Calls: `calls` (legacy totals have `legacy:true`; register calls have status open/ended, team[], log[]) and `callPatients` (kind seen|discussion; outcomes admit/discharge/referOut/died/lwbs; expected arrivals = accepted, not arrived, not dismissed).
- Clinics: `clinicSettings` [{id, name, weekdays[], capacity}] and `clinicBookings` (clinicId, orderNo, overbooked + reason, status).
- Outreach: `outreachSessions` [{id, siteId, site (from hospitals.in = transfer-in hospitals), date, team, status open|complete}] and `outreachPatients` [{sessionId, initials, fileNo, sex, age, injuryDate, diagnosisDetail, openFracture, plan transfer|operateOutreach|operated|followUp|clinic|other, planNote, proposedTransferDate (optional, shows "-"), operatedDate}].
- Hospitals: `hospitals.in` (transfer-in, also the outreach sites) and `hospitals.out`.

## Features built
Board with cubicles and drag; call register with End call/Reopen and expected arrivals; configurable clinics; length-of-stay reporting (admission to discharge, or to report date); Reports tab with Excel, PowerPoint (pptxgenjs from CDN at click time) and PDF (hand-written `makePdf`, A4, with a landscape option) for a one-month report; printable forms: Orthopaedic Backlog list (all ward patients, grouped by cubicle, with the reason each is still in hospital) and Outreach list (Seen / Operated sections); Outreach tab (start a visit, add patients and operated patients, End/Reopen).

## Pending / ideas
- Outreach counts not yet in the monthly report.
- Clinics repeat weekly only; custom theatre fields are not covered by the "Other" rule; with two open calls "Patient arrived" registers on the most recent one.
- Admit expected outreach transfers straight to the ward.
- Postgres schema + row-level security + Vercel/Render deploy; REDCap export (after February).

## Working notes
- Test by bundling with esbuild (`--jsx=automatic`) and driving with Playwright. Stub lucide/recharts/xlsx for quick runs; serve HTML with `<meta charset="utf-8">`.
- Keep edits small and re-run a smoke test after each change.

## Addendum (28 Dec 2026): how this repo is built
- Repo: `wards` (frontend/ React+Vite, backend/ FastAPI + SQLAlchemy + Alembic + PostgreSQL; Ben's Sprint 1 foundation already there). Deploy target: Render only, automatically from `main` (no Vercel for now, see decisions_6).
- The prototype `docs/handoff/prototype_ward_dashboard_v3.jsx` is THE visual and behavioural standard. Screens in `frontend/` must look and behave the same. If they differ, the repo is wrong.
- Decisions live in `docs/handoff/decisions_*.md`. They override Ben's earlier documents where they differ.
- Build order: frontend with a swappable mock data layer first, then wire to the real backend.
- Fictional data only. No real patient data, no secrets, no .env in git. The repo is public.
- New requirement: upload intra-operative images on the theatre/operation record (see docs/handoff/PROMPT_00_master_plan.md).
- Hospital isolation, role rules and audit are enforced in the BACKEND, never only in the UI.
