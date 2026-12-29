# Phase 5: Real database, sign-in, wards and theatre

**At the end of this phase:** The same screens now use a real database, shared between people, with each hospital kept apart. Still fictional data.

**Steps:** 4. **Prompts to paste:** 4. **Review gate:** Gate 5, after step 5.4.

Work through the steps in order. Paste one prompt, wait for the report, then paste the next. You can keep all the test scripts for the gate, unless the report asks you to look sooner. The standing rules in [00_overview.md](00_overview.md) apply to every step.

## Step 5.1: Database and hospital separation

**Goal:** Create the database tables and make the database itself keep hospitals apart.

### Prompt to paste

```text
Do step 5.1 of docs/plan/05_database_security_wards_theatre.md. Build the database tables from docs/data-dictionary.md with hospital separation inside PostgreSQL. Keep the old name, ID number, birth date, contact and next-of-kin columns, but control them with one setting that is off by default and on only for the demo, as in docs/handoff/decisions_4_29Dec.md. Include every field in docs/plan/15_data_fields.md. Delete nothing.
```

### What Claude Code will do

- Add Alembic migrations for all areas, extending the existing tables where they fit.
- Add initials and optional identifiers. Keep the old identity columns, no longer required. The database refuses values in them unless the demo setting is on.
- Put a hospital and a department on every record and every staff membership.
- Change the one-doctor call into the shared call.
- Turn on row-level security on every hospital table, using a login that cannot switch it off.
- Keep a change history that cannot be edited.

### Automated checks before reporting

All of these must pass:

- Migrations run forward on a copy of the current database, and on an empty one.
- `alembic check` finds no difference.
- On real PostgreSQL, with the program's own filter removed on purpose, Hospital A still reads and changes nothing in Hospital B.
- A test fails if anyone adds a hospital table without this protection.

### My test script

- [ ] **1.** Read the short report I give you.  
  *Expected:* It lists each table and says "protected" beside it.
- [ ] **2.** Read the list of columns locked when the demo setting is off.  
  *Expected:* Names, ID number, birth date, contact and next of kin are on it, and nothing was deleted.
- [ ] **3.** **Must not be allowed or appear.** Look at the Hospital B attempt in the report.  
  *Expected:* Read, change and delete were all refused.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 5.1, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 5.1 checks again, and tell me which lines to repeat.
```

### Done when

The database keeps hospitals apart on its own, and refuses names and ID numbers.

**Commit message:** `Add full database design with hospital isolation`

## Step 5.2: Sign-in, staff approval and connecting Vercel to Render

**Goal:** Let real test accounts sign in on the Vercel link.

### Prompt to paste

```text
Do step 5.2 of docs/plan/05_database_security_wards_theatre.md. Connect the Vercel screens to the Render backend and database, using free plans, and add open sign-up with an email confirmation link and hospital setup, as in docs/handoff/decisions_4_29Dec.md. Tell me about the limits first. Wait for my yes before creating anything that costs money, and before deleting the old demo database.
```

### What Claude Code will do

- Pass `/api` through Vercel to Render, so the sign-in cookie stays on one address.
- Adapt the existing same-address check and the visitor-address limit, which now sit behind two services.
- Reuse the existing registration, approval and sessions. Add role change, removal and administrator-issued password reset.
- Add sign-up with the password typed twice and an emailed link that confirms the address and returns to sign-in. Links expire and work once. Add "Forgot password" the same way.
- Choose a free email-sending service that works from Render's free plan, and tell Peter its limits first.
- Write a one-page staff procedure for registering, completing cards before discharge, a forgotten password and leaving the department.
- Let anyone confirmed create a new, empty hospital and become its super user, then set up its wards, cubicles and transfer hospitals.
- Let a super user give or remove super user rights. Refuse to remove the last one.
- Show when a hospital is already in the app. Joining it needs its super user's approval.
- Limit sign-ups and new hospitals per address, to stop abuse.
- Move sign-in limits into the database, so a restart does not clear them.
- Create fictional Hospital A and Hospital B, and load the standard fictional records.

### Automated checks before reporting

All of these must pass:

- All existing sign-in tests pass.
- Attack tests: forged address, missing security header, too many attempts, a reused or expired email link, a new hospital's creator trying to reach another hospital, expired session, removed user.
- The browser never receives the database address or password.
- Sync row S37 (access part).

### My test script

- [ ] **1.** Register a nurse account with an email address you can open and a password you use nowhere else. Press the link in the email.  
  *Expected:* It returns you to sign-in. After signing in and choosing Hospital A, it says Awaiting approval.
- [ ] **2.** As Hospital A's administrator, approve the account.  
  *Expected:* The nurse can sign in and sees only nurse screens.
- [ ] **3.** Remove the nurse's access.  
  *Expected:* The nurse's next click is refused.
- [ ] **4.** **Must not be allowed or appear.** Press the same email link a second time.  
  *Expected:* It is refused as already used.
- [ ] **5.** **Must not be allowed or appear.** Sign in with a wrong password.  
  *Expected:* It is refused, without saying which part was wrong.
- [ ] **6.** **Must not be allowed or appear.** As a Hospital A user, paste a Hospital B address.  
  *Expected:* Access is refused.
- [ ] **7.** Sign up with another address and create `Demo Hospital C` with one ward and one cubicle.  
  *Expected:* You are its super user, and it holds no patients.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 5.2, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 5.2 checks again, and tell me which lines to repeat.
```

### Done when

Two test users can sign in on different devices and removed users are locked out.

**Commit message:** `Connect Vercel and Render with staff sign-in`

## Step 5.3: Wards and admissions on the real database

**Goal:** Make the ward board shared between users.

### Prompt to paste

```text
Do step 5.3 of docs/plan/05_database_security_wards_theatre.md. Switch the ward board, admissions, transfers and closures from fake data to the real database without changing the screens.
```

### What Claude Code will do

- Add the backend services and connect the existing data-layer functions.
- Refuse to overwrite someone else's newer change.
- Give record numbers from the database, so two people never get the same one.
- Refresh the board automatically.

### Automated checks before reporting

All of these must pass:

- The phase 1 browser tests pass unchanged against the real backend.
- Two people admitting at the same moment both succeed.
- Role and isolation tests cover every new address.
- Sync rows S01 to S05, S20 (link by time), S27, S28, S36 and S42 on the real database.

### My test script

- [ ] **1.** Sign in on your computer and phone as two different doctors.  
  *Expected:* Both show the same board.
- [ ] **2.** Admit `J.J.` on the phone.  
  *Expected:* J.J. appears on the computer within 15 seconds.
- [ ] **3.** Open J.J. on both. Save a change on the phone, then a different one on the computer.  
  *Expected:* The computer says the card has changed and asks you to reload.
- [ ] **4.** **Must not be allowed or appear.** As the nurse, paste the ward board address.  
  *Expected:* Access is refused.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 5.3, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 5.3 checks again, and tell me which lines to repeat.
```

### Done when

Phase 1 works for several users at once, with no lost changes.

**Commit message:** `Move ward board and admissions to the database`

## Step 5.4: Theatre and images on the real system

**Goal:** Make theatre shared and store images privately.

### Prompt to paste

```text
Do step 5.4 of docs/plan/05_database_security_wards_theatre.md. Switch theatre and operation images to the real system. Use private image storage as I decided. Run all phase 5 checks, deploy, and give me the Gate 5 list.
```

### What Claude Code will do

- Connect theatre and waiting-list screens. The backend itself enforces the status changes, required reasons and locks.
- Store images outside the database in a private store, reached only through the backend.
- Check the real file type and remove location details again on the server.
- Give short-lived links only to doctors of that department in that hospital.
- Retry an interrupted upload without making a duplicate.

### Automated checks before reporting

All of these must pass:

- Phase 2 theatre and image tests pass on the real backend.
- A nurse, a Hospital B doctor, a signed-out person and an expired link are all refused the image.
- A renamed program file and an oversized file are refused.
- Sync rows S06 to S12 on the real database.

### My test script

- [ ] **1.** Add a photo of a desk object to a fictional operation on your phone.  
  *Expected:* It appears on the computer.
- [ ] **2.** Copy the image's address, sign out, and open it after 10 minutes.  
  *Expected:* Access is refused.
- [ ] **3.** Switch the phone to flight mode during an upload, then back.  
  *Expected:* It offers Retry, and only one image is saved.
- [ ] **4.** **Must not be allowed or appear.** Rename a text file to `photo.jpg` and add it.  
  *Expected:* It is refused.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 5.4, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 5.4 checks again, and tell me which lines to repeat.
```

### Done when

Theatre works for several users and images open only for the right doctors.

**Commit message:** `Move theatre and images to the real system`

## Gate 5: your review

1. Open the link in the report. Do the test scripts above in order.
2. Write down what is wrong and what you would like changed. Keep the two lists apart.
3. Paste one of these:

```text
Gate 5 approved. Update the plan with anything we learned, then wait for my next prompt.
```

```text
Gate 5 not approved. Wrong: __. Wanted changes: __. Fix what is wrong first, tell me which changes affect the plan or the hours, run all phase 5 checks again and send me a new link.
```
