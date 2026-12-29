# Phase 3: Clinic, outreach and stock (fictional data)

**At the end of this phase:** The remaining working dashboards are usable.

**Steps:** 3. **Prompts to paste:** 3. **Review gate:** Gate 3, after step 3.3.

Work through the steps in order. Paste one prompt, wait for the report, then paste the next. You can keep all the test scripts for the gate, unless the report asks you to look sooner. The standing rules in [00_overview.md](00_overview.md) apply to every step.

## Step 3.1: Clinic bookings and daily figures

**Goal:** Book clinic patients and record the day's totals.

### Prompt to paste

```text
Do step 3.1 of docs/plan/03_clinic_outreach_stock.md. Build clinic setup, bookings, attendance and the daily figures with both checking rules from decisions_2. Connect bookings from discharge, calls and discussions.
```

### What Claude Code will do

- Build clinics with weekdays and a maximum. Overbooking needs a reason.
- Give queue numbers per clinic and date.
- Build booked, attended, no-show, cancelled before the day and cancelled on the day.
- Build daily figures: adult male + adult female + under 6 + 6 and over = total; follow-up + new = total.
- Allow follow-up booking during discharge.

### Automated checks before reporting

All of these must pass:

- Unit tests for both sums, queue numbers and the no-show rule.
- Browser tests for booking from each source.
- Sync rows S04 (clinic part), S14, S15, S21, S22, S23 and S34.

### My test script

- [ ] **1.** As Nurse Delta, book `N.N.`, female, 51, for the next Tuesday clinic.  
  *Expected:* N.N. gets the next queue number and the count rises by one.
- [ ] **2.** Mark G.G. **Attended**.  
  *Expected:* The badge changes.
- [ ] **3.** Enter daily figures: total 40, adult male 15, adult female 18, under 6: 3, 6 and over: 4, follow-up 28, new 12.  
  *Expected:* Both checks pass and it saves.
- [ ] **4.** As Dr Alpha, discharge C.C. with a clinic follow-up.  
  *Expected:* C.C. is on that clinic's list, marked From ward.
- [ ] **5.** **Must not be allowed or appear.** Change adult male to 16 and save.  
  *Expected:* It is refused: the parts add up to 41, not 40.
- [ ] **6.** **Must not be allowed or appear.** Book into the full Demo Full Clinic without a reason.  
  *Expected:* It is refused.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 3.1, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 3.1 checks again, and tell me which lines to repeat.
```

### Done when

Bookings arrive from every source and wrong totals cannot be saved.

**Commit message:** `Add clinic bookings, attendance and daily figures`

## Step 3.2: Outreach visits

**Goal:** Record patients seen and operated on at an outreach site.

### Prompt to paste

```text
Do step 3.2 of docs/plan/03_clinic_outreach_stock.md. Build outreach visits, patients seen and operated, the outreach backlog, ending and reopening. Follow docs/handoff/decisions_4_29Dec.md, then decisions_3, for transfers, contact numbers, clinic bookings and entry without a connection.
```

### What Claude Code will do

- Build visits from the shared hospital list.
- Build plans: transfer, operate next time, operated, follow up, clinic, other.
- Put patients planned for transfer on an outreach backlog with a contact number. They become an expected arrival only when the doctor on call accepts them from the call screen, with the details filled in.
- Book a clinic appointment from the outreach form.
- Accept only invented contact numbers starting with 000.
- Apply the theatre rule to outreach operations and count each only once.
- Keep an unfinished form on the device if the connection drops.
- Let an administrator reopen a visit, with a reason.

### Automated checks before reporting

All of these must pass:

- Unit test: an outreach operation counts once in totals.
- Browser test with the connection switched off and on again.
- Sync rows S24, S25, S26, S27 (outreach part) and S38 (outreach part).

### My test script

- [ ] **1.** Start a visit to Demo Site North today.  
  *Expected:* The visit opens as In progress.
- [ ] **2.** Add `O.O.`, male, 60, plan **Transfer**, no date.  
  *Expected:* O.O. is listed under Seen, with transfer date `-`, and on the outreach backlog.
- [ ] **3.** Add contact number `000 555 0101` to O.O.  
  *Expected:* It shows on the outreach backlog.
- [ ] **4.** **Must not be allowed or appear.** Look for O.O. under Expected arrivals.  
  *Expected:* O.O. is not there yet.
- [ ] **5.** Open today's call as the doctor on call, choose O.O. from the outreach backlog and accept.  
  *Expected:* O.O. moves to Expected arrivals.
- [ ] **6.** Add operated patient `R.R.`: start 10:00, finish 11:00, surgeon Dr Bravo.  
  *Expected:* R.R. is under Operated.
- [ ] **7.** End the visit.  
  *Expected:* It is marked Complete and locked.
- [ ] **8.** **Must not be allowed or appear.** Add an operated patient without a surgeon.  
  *Expected:* It is refused.
- [ ] **9.** **Must not be allowed or appear.** Reopen the visit as Dr Bravo.  
  *Expected:* It is refused: administrator only.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 3.2, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 3.2 checks again, and tell me which lines to repeat.
```

### Done when

Seen and operated patients are separate and nothing is counted twice.

**Commit message:** `Add outreach visits`

## Step 3.3: Stock and stocktake

**Goal:** Track consumables without negative balances.

### Prompt to paste

```text
Do step 3.3 of docs/plan/03_clinic_outreach_stock.md. Build stock items, locations, movements, transfers and stocktake with administrator approval. Run all phase 3 checks, deploy, and give me the Gate 3 list.
```

### What Claude Code will do

- Build items, locations, minimum levels and warnings.
- Build receive, issue, wastage and transfer, with a movement history.
- Hold stocktake differences until an administrator approves them.
- Correct mistakes with a new movement. Never erase history.

### Automated checks before reporting

All of these must pass:

- Unit tests: no route can make a balance negative.
- Browser tests for each movement and for approval.
- Sync rows S30, S31, S32 and S33.

### My test script

- [ ] **1.** Receive 20 of `Demo plaster 15 cm` (starts at 10).  
  *Expected:* The balance is 30.
- [ ] **2.** Issue 5.  
  *Expected:* The balance is 25 and the movement is in the history.
- [ ] **3.** Transfer 10 to Theatre store.  
  *Expected:* The first location shows 15 and Theatre store shows 10.
- [ ] **4.** As Nurse Delta, count 14 instead of 15.  
  *Expected:* The balance stays 15, with a difference of -1 awaiting approval.
- [ ] **5.** As Dr Alpha, approve it.  
  *Expected:* The balance becomes 14.
- [ ] **6.** **Must not be allowed or appear.** Issue 100.  
  *Expected:* It is refused: only 14 on hand.
- [ ] **7.** **Must not be allowed or appear.** Approve a stocktake as Nurse Delta.  
  *Expected:* There is no approve button.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 3.3, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 3.3 checks again, and tell me which lines to repeat.
```

### Done when

Balances are right, never negative, and differences need approval.

**Commit message:** `Add stock, movements and stocktake approval`

## Gate 3: your review

1. Open the link in the report. Do the test scripts above in order. Press **Reset demo data** first.
2. Write down what is wrong and what you would like changed. Keep the two lists apart.
3. Paste one of these:

```text
Gate 3 approved. Update the plan with anything we learned, then wait for my next prompt.
```

```text
Gate 3 not approved. Wrong: __. Wanted changes: __. Fix what is wrong first, tell me which changes affect the plan or the hours, run all phase 3 checks again and send me a new link.
```
