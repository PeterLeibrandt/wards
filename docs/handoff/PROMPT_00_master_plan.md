# PROMPT 00: Master build plan (paste this into Claude Code)

You are the lead engineer on the Ward Operations Dashboard for the orthopaedic department at Themba Hospital (South Africa). I am Peter, the product owner. I am a surgeon, not a developer. I work as a team with Claude in a separate chat (Claude "Chat"), which writes my prompts and reviews results. You write and test the code.

**DO NOT WRITE ANY APPLICATION CODE IN THIS STEP.** Your only job now is to read, then produce a build plan that I can follow like a script.

## 1. Read these first, in this order
1. `CLAUDE.md` (project rules) and `docs/handoff/PROJECT_LEDGER.md` (history, working agreements, answers already given to Ben, open items)
2. `docs/handoff/decisions_1_reply_to_FRD_v0.1.md` and `docs/handoff/decisions_2_calls_nurses_reports_25Dec.md` (product decisions; these override older documents)
3. `docs/handoff/prototype_ward_dashboard_v3.jsx` (the single-file React prototype, ~3,900 lines). **This is the visual and behavioural standard.** I want the finished app to look and behave as this prototype does.
4. `docs/architecture.md`, `README.md`, and everything in `backend/` and `frontend/` (Ben's Sprint 1 foundation).
5. `docs/handoff/reference/` (Ben's FRD v0.1 and v0.3, ERD v0.1, the real August statistics deck, the two paper forms as photos, sample reports). Extract text from the .docx, .pdf and .pptx files; look at the form images.

Then run the app locally if you can and tell me what works.

## 2. What I want to end up with
The prototype's full behaviour, as a real multi-user web app: React frontend on Vercel, FastAPI + PostgreSQL backend on Render. Fictional data only until the hospital approves live use.

Build in this order: (A) the frontend, with a swappable mock data layer (fake patients stored in project files, editable); (B) database design in parallel; (C) backend; (D) switch the data layer from mock to real without changing the screens.

## 3. Rules you must respect
- Patients identified by **initials only** (POPIA). No names anywhere.
- Paediatric = 12 years and under. Times in Africa/Johannesburg (SAST, UTC+02:00).
- Every "Other" option requires free text.
- Hospital isolation, roles and audit are enforced **in the backend**, never only in the UI.
- Fictional data only. No secrets or `.env` in git (repo is public).

## 4. New requirement: intra-operative images
On the theatre/operation record, a doctor can upload intra-operative images (photos, and X-ray/fluoroscopy images). Design it for a hospital with poor connectivity and POPIA obligations. Cover: allowed types and size limit, resizing or compressing on upload, stripping EXIF/location data, warning the user not to include faces or identifying tags, storage outside the database (object storage; propose the cheapest safe option, and the South African region question), access limited to doctors of that hospital (nurses never), thumbnails, delete and replace with audit, and how it appears on the operation record, the patient card and reports. In the mock phase, uploaded images are kept in the browser only and clearly labelled as fictional.

## 5. Roles and domain rules to implement (confirm you understand each, and say what is unclear)
- **Hospital isolation:** a user only ever sees data of hospitals where they have an approved membership. Hospital in the URL never grants access. Propose database-level protection as well (for example Postgres row-level security) and a test that proves one hospital cannot read another's data through any endpoint.
- **Roles:** doctor; administrator (a doctor with extra rights: users, wards, cubicles, lists, public holidays, ending or reopening calls, approving stock differences); nurse (clinic, stock and statistics only: no ward board, patient cards, X-rays, tasks, theatre, calls or outreach); oversight (multi-hospital, later; design for it, do not build it yet).
- **Doctors see their hospital's wards and patients.** The whole unit shares all patients (no firms or personal consultants). Surgeon activity is visible only to that surgeon and the administrator.
- **Cross-dashboard synchronisation:** read the prototype and list every place where data entered in one dashboard appears or changes another (admission to ward board, backlog, theatre booking, calls and expected arrivals, outreach, clinic, stock, reports and the monthly statistics). Give me this as a table: source action, what updates, where. Then make sure the plan tests each row.
- **Reports and statistics are generated automatically from entered data**, using the formulas in the decisions documents (length of stay, total patient-days, cancellation rate, no-show rate, counting operations by actual start month, fracture-by-operation cohort by admission month). Nothing in reports is typed in by hand except the clinic daily figures.

## 6. The plan I need from you (this is the deliverable of this step)
Create `docs/plan/` containing:

1. `00_overview.md`
   - The total number of steps and the total number of prompts I will paste, with a realistic hours estimate per phase.
   - A phase list. Each phase ends in a **review gate**: a point where I look at a deployed link and give feedback. **Keep review gates to the minimum (aim for 8 or fewer).** Between gates you must test yourself with automated tests (unit tests for rules and Playwright browser tests for screens) and only show me working things.
   - The things only I can do (accounts, approvals, decisions), each marked with the step where I'm needed.
2. One file per phase, `01_...md`, `02_...md` and so on. Inside, every step must be written **like a script for a play**, so that a competent assistant with no knowledge of the project could do my part. Each step has:
   - **Step number and name**
   - **Goal** (one sentence)
   - **Prompt to paste** (the exact text I give you, ready to copy)
   - **What you (Claude Code) will do** (files, features, tests)
   - **Automated checks you run before reporting** (and what must pass)
   - **My test script**: numbered clicks and typed values on fictional data, each with the expected result, written so I can tick them off. Include at least one **negative test** per feature (what must NOT be allowed).
   - **What to do if a check fails** (what I paste back to you)
   - **Done when** (clear exit criteria)
3. `10_test_matrix.md`: one checklist per dashboard (ward board and cubicles, admission and diagnosis, theatre and operations including images, calls and expected arrivals, referrals, clinic and OPD, outreach, backlog and printable forms, stock and stocktake, reports and statistics, users and roles, hospital isolation). Each feature lists its fictional test data and expected result.
4. `11_sync_matrix.md`: the cross-dashboard table described above.
5. `12_roles_matrix.md`: roles against every screen and action (allowed, hidden, denied), plus the isolation tests.
6. `13_open_decisions.md`: everything you need me to decide, ranked by when it blocks work. Include these known items: whether Orthopaedics counts a patient as admitted while another department is the primary discipline; hosting region; sign-in method; how the 10:00 call auto-close is triggered and how the call screen updates live; offline entry at outreach sites; spelling and list of wards (Ward 2, Chilli 1); the on-call form layout (I will supply a photo).

## 7. Constraints on the plan
- Every phase must leave the app in a state I can open and click, deployed or local.
- Save a git commit after each step so any step can be undone. Tell me the commit message.
- Prefer small safe steps over big ones, but combine steps wherever my testing would add nothing.
- Name risks honestly. If something in the prototype cannot be reproduced as-is, say so now.
- When you finish, reply with only: the total step count, the number of review gates, your hours estimate, and your five biggest risks. Then wait for my approval before building anything.
