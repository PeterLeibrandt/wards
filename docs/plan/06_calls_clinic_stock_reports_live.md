# Phase 6: Remaining dashboards on the real system

**At the end of this phase:** Every dashboard uses the shared database.

**Steps:** 4. **Prompts to paste:** 4. **Review gate:** Gate 6, after step 6.4.

Work through the steps in order. Paste one prompt, wait for the report, then paste the next. You can keep all the test scripts for the gate, unless the report asks you to look sooner. The standing rules in [00_overview.md](00_overview.md) apply to every step.

## Step 6.1: Calls on the real database

**Goal:** Make the call screen live for everyone on call.

### Prompt to paste

```text
Do step 6.1 of docs/plan/06_calls_clinic_stock_reports_live.md. Switch calls to the real database with automatic closing at 10:00 and automatic screen refresh, as I decided.
```

### What Claude Code will do

- Connect calls, entries, discussions, arrivals and handover.
- Close an overdue call on the first activity after 10:00, always recorded as 10:00.
- Refresh the open call every 15 seconds while it is on screen.

### Automated checks before reporting

All of these must pass:

- Phase 2 call tests pass on the real backend.
- Two doctors pressing Start or Patient arrived together create only one record.
- Closing works even if the server was asleep at 10:00.
- Sync rows S13, S14, S16 to S20, S38 and S41 on the real database.

### My test script

- [ ] **1.** Start a call on the computer and join on the phone as another doctor.  
  *Expected:* Both show one call and two doctors.
- [ ] **2.** Add a patient on the phone.  
  *Expected:* The patient appears on the computer within 15 seconds.
- [ ] **3.** Sign off on both, on the test server's demo clock after 08:00.  
  *Expected:* The call closes after the second sign-off.
- [ ] **4.** **Must not be allowed or appear.** Leave the page without signing off.  
  *Expected:* The call stays open.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 6.1, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 6.1 checks again, and tell me which lines to repeat.
```

### Done when

Two devices share one live call and handover works.

**Commit message:** `Move calls to the database with live refresh`

## Step 6.2: Clinic and outreach on the real database

**Goal:** Make clinic and outreach shared.

### Prompt to paste

```text
Do step 6.2 of docs/plan/06_calls_clinic_stock_reports_live.md. Switch clinic and outreach to the real database, including my decision on entry without a connection.
```

### What Claude Code will do

- Connect clinic setup, bookings, attendance and daily figures.
- Connect outreach visits and operations.
- Clear any unfinished form from the device once it is sent or the user signs out.

### Automated checks before reporting

All of these must pass:

- Phase 3 clinic and outreach tests pass on the real backend.
- Two people booking the last place: the second is asked for an overbooking reason.
- Sync rows S15 and S21 to S26, and S34, on the real database.

### My test script

- [ ] **1.** As the nurse, book `N.N.` for the next clinic.  
  *Expected:* The booking appears for the doctor too.
- [ ] **2.** On the phone, start an outreach entry, turn on flight mode and press Save.  
  *Expected:* It says the entry is waiting and nothing is lost.
- [ ] **3.** Turn flight mode off.  
  *Expected:* The entry is saved once.
- [ ] **4.** **Must not be allowed or appear.** As the nurse, open N.N.'s patient card.  
  *Expected:* There is no way to open it.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 6.2, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 6.2 checks again, and tell me which lines to repeat.
```

### Done when

Clinic and outreach work for several users and survive a dropped connection.

**Commit message:** `Move clinic and outreach to the database`

## Step 6.3: Stock on the real database

**Goal:** Make stock shared and safe when two people use it together.

### Prompt to paste

```text
Do step 6.3 of docs/plan/06_calls_clinic_stock_reports_live.md. Switch stock to the real database.
```

### What Claude Code will do

- Connect items, movements, transfers and stocktake approval.
- Lock the balance during each movement, so it cannot go negative.

### Automated checks before reporting

All of these must pass:

- Phase 3 stock tests pass on the real backend.
- Two people issuing the last item together: only one succeeds.
- Sync rows S30 to S33 on the real database.

### My test script

- [ ] **1.** Issue 5 plasters on the phone.  
  *Expected:* The computer shows the lower balance after refresh.
- [ ] **2.** As the nurse, submit a stocktake difference.  
  *Expected:* The administrator sees it awaiting approval.
- [ ] **3.** **Must not be allowed or appear.** Issue more than the balance.  
  *Expected:* It is refused.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 6.3, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 6.3 checks again, and tell me which lines to repeat.
```

### Done when

Balances stay correct when several people use stock.

**Commit message:** `Move stock to the database`

## Step 6.4: Reports on the real database

**Goal:** Produce every report from shared records.

### Prompt to paste

```text
Do step 6.4 of docs/plan/06_calls_clinic_stock_reports_live.md. Switch reports, downloads and search to the real database. Remove the fake-data switch from the deployed app. Run the complete test set, deploy, and give me the Gate 6 list.
```

### What Claude Code will do

- Calculate on the server from the same tested rules.
- Check access again for each download, and record who downloaded what.
- Keep fake data for tests only.

### Automated checks before reporting

All of these must pass:

- The reference month gives the same answers as in phase 4.
- All sync, role and isolation tests pass on the real system.
- Surgeon activity is refused to other doctors at the server, not only hidden.
- Sync rows S08, S22, S23, S25, S29, S35, S39 and S40 on the real database.

### My test script

- [ ] **1.** Open September 2026.  
  *Expected:* The same figures as at Gate 4: 4 admissions, 17 patient-days, 30% cancelled, 15% no-show.
- [ ] **2.** Download the three report formats.  
  *Expected:* They open and match the screen.
- [ ] **3.** As the nurse, export the clinic and stock reports.  
  *Expected:* Both download.
- [ ] **4.** **Must not be allowed or appear.** As Dr Bravo, open the address of Dr Charlie's activity.  
  *Expected:* Access is refused.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 6.4, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 6.4 checks again, and tell me which lines to repeat.
```

### Done when

Everything runs on the real database and the figures match phase 4.

**Commit message:** `Move reports, exports and search to the database`

## Gate 6: your review

1. Open the link in the report. Do the test scripts above in order.
2. Write down what is wrong and what you would like changed. Keep the two lists apart.
3. Paste one of these:

```text
Gate 6 approved. Update the plan with anything we learned, then wait for my next prompt.
```

```text
Gate 6 not approved. Wrong: __. Wanted changes: __. Fix what is wrong first, tell me which changes affect the plan or the hours, run all phase 6 checks again and send me a new link.
```
