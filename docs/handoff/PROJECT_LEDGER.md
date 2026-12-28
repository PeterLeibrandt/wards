# Project ledger (carried over from the Claude Chat sessions, 28 Dec 2026)

Read this together with `CLAUDE.md`, `decisions_1_*.md` and `decisions_2_*.md`. This file holds what those do not: history, working agreements, answers already given to Ben, and what is still open.

## 1. Who and what
- Peter Leibrandt: surgical registrar (South Africa), founder of iCurator Health, product owner. Not a developer. Wants to test and give feedback as few times as possible.
- Ben: collaborator who wrote the Functional Requirements (v0.1, v0.3, v0.4) and the ERD (v0.1, v0.2) and the Sprint 1 repo foundation. Peter has now taken over the build direction; Ben still reviews.
- Product: Ward Operations Dashboard for Themba Hospital orthopaedics. Replaces a Trello workflow, runs alongside the paper file. Wards: Ward 2 and Chilli 1 (spelling to confirm). Transfers in from other wards and hospitals.
- Long term: multi-hospital use with an oversight role; data for the Oxford/UCT NIHR Global Injury long-bone/ankle study (UCT HREC 212/2024, REDCap). The research export is NOT in the February scope, but data must be captured in structured form.
- Target: show-and-tell in February 2027 (date and attendees not set), fictional data only, every operational module testable.

## 2. Working agreements
- The prototype `prototype_ward_dashboard_v3.jsx` is the visual and behavioural standard. Peter likes how it looks and behaves. If the repo differs, the repo is wrong.
- Frontend first with a swappable mock data layer; real backend after the screens and structure are agreed; then switch the data layer.
- Few review gates for Peter; you test yourself (unit + Playwright) before showing anything.
- Commit after every step so any step can be undone.
- Repo `PeterLeibrandt/wards` is PUBLIC: no secrets, no `.env`, no real patient data, ever.
- Stack: React + Vite (Vercel), FastAPI + SQLAlchemy + Alembic + PostgreSQL (Render). Supabase is not used. Check current Vercel and Render pricing and whether either has a South African region before any real data (not checked yet).
- Two separate chats work as a team: Claude Chat (writes prompts, reviews) and Claude Code (writes and runs code).

## 3. What exists
- Prototype (about 3,900 lines): ward board and cubicles, admission and diagnosis (with fracture side, note, file number), awaiting-operation flag and delay reasons, theatre bookings, calls register with expected arrivals, configurable clinics, outreach (start visit, add patients seen, add operated patients, end/reopen), backlog list, printable forms (backlog and outreach, PDF and Excel), monthly report (Excel, PowerPoint, PDF), stock.
- Ben's Sprint 1 repo: React status page; FastAPI health/ready; models for hospitals, users and memberships; Alembic migration 0001; registration and bootstrap helpers; `docs/architecture.md` (planned API under /api/v1, session cookie auth, Argon2id, audit events).
- Reference files in `docs/handoff/reference/`: Ben's FRD v0.1 and v0.3, ERD v0.1, the real August statistics deck (report layout baseline), two paper form photos (outreach list, backlog list), earlier planning notes, sample monthly report built from fictional data. NOT included on purpose: Trello and WhatsApp screenshots (contain real patient names and X-rays).

## 4. Answers already sent or drafted for Ben (admission design, 26 Dec)
1. Sources: casualty, OPD, other hospital (picked from the transfer-in hospital list, which is also the outreach site list), other department or ward, elective.
2. No firms or personal consultants yet; the whole unit owns all patients. Each admission records who admitted it and where from. Admission can be made from the ward dashboard at any time, on call or not; if made during an open call it links to that call. An elective admission done on someone else's call can be added to that call with the admitting doctor and source shown. The call refers to activity by ID and time, it does not own the patient.
3. Diagnosis: structured lists plus a free-text diagnosis note. AO/OTA and follow-up outcome fields optional.
4. Add a "reason for admission" (for example treating sepsis, conservative management, surgical management). Awaiting-operation flag, proposed date and delay reason stay.
5. Modular for many hospitals; at Themba Ward 2 and Chilli 1; cubicle-level tracking (bed numbers not decided).
6. A patient can be admitted under Orthopaedics while physically in casualty, another department or awaiting a bed. Another department can also be the primary discipline, with the patient moved to an orthopaedic ward later or discharged from that ward.
7. Operational information only (rounds, theatre planning, tracking, plus necessary admission data). Not a full clinical admission assessment.

## 5. New requirement (28 Dec)
Upload intra-operative images on the theatre/operation record. See `PROMPT_00_master_plan.md` section 4.

## 6. Open items (ranked by when they block work)
1. Whether Orthopaedics counts a patient as admitted while another department is primary (affects length of stay and patient-days).
2. Bed numbers: cubicle only, or beds too.
3. Hosting region (South Africa?), sign-in method, how the call screen updates live, how the 10:00 call auto-close runs.
4. Offline entry at outreach sites (never answered).
5. On-call form photo: Peter must resend it (not found in the chat).
6. Excel layout for patients seen/admitted/discussed; the "on USC" note on the backlog form.
7. February date and attendees.
8. Ward spelling and list (Chilli 1 or Chile 1).
9. Outreach counts in the monthly report (not built); fracture-by-operation table in the report (not built).
10. Ben's ERD gaps: commentary stored once per month needs a section key; no diagnosis-to-report-category mapping; call model needs the standalone call entity and a backdated start.

## 7. Known prototype quirks
- `todayISO()` uses UTC; must use Africa/Johannesburg.
- Clinics repeat weekly only; custom theatre fields are not covered by the "Other needs text" rule; with two open calls "Patient arrived" registers on the most recent one.
- PowerPoint export loads pptxgenjs from a CDN at click time (must become an npm dependency).
- All prototype state is in memory in the top-level App component.
