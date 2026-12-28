# Phase 4: Reports, printable forms and roles (fictional data)

**At the end of this phase:** The full prototype works on fictional data, with correct figures.

**Steps:** 3. **Prompts to paste:** 3. **Review gate:** Gate 4, after step 4.3.

Work through the steps in order. Paste one prompt, wait for the report, then paste the next. You can keep all the test scripts for the gate, unless the report asks you to look sooner. The standing rules in [00_overview.md](00_overview.md) apply to every step.

## Step 4.1: Calculations and the statistics screens

**Goal:** Work out every figure from entered records.

### Prompt to paste

```text
Do step 4.1 of docs/plan/04_reports_roles_sync.md. Build all calculations in one place and the statistics and Reports screens on top. Use the reference month in docs/plan/10_test_matrix.md as the proof. Follow decisions_2 where it differs from the prototype.
```

### What Claude Code will do

- Put every formula in one tested file.
- Build length of stay, waiting time, cancellations, no-shows, after-hours, fracture-by-operation and surgeon activity.
- Build the public holiday calendar, filled with South African holidays.
- Build report categories from docs/plan/14_diagnosis_list.md, and a data-quality list. Blank details show as Not recorded.
- Do not show the sum of ward averages; decisions_2 removed it.

### Automated checks before reporting

All of these must pass:

- The reference month gives exactly the hand-worked answers.
- Totals always equal the rows behind them.
- Sync rows S03, S05, S08, S22, S23, S25 and S35 (report part).

### My test script

- [ ] **1.** Open Reports and choose September 2026.  
  *Expected:* 4 admissions, 17 patient-days, unit average 4.3 days.
- [ ] **2.** Look at the ward averages.  
  *Expected:* Ward 2 is 6.0 and Chilli 1 is 2.5. No row adds them together.
- [ ] **3.** Look at theatre.  
  *Expected:* 10 booked, 6 done, 3 cancelled, 1 awaiting. Cancellation rate 30%.
- [ ] **4.** Look at after-hours operations.  
  *Expected:* 4 of 6.
- [ ] **5.** Look at the no-show rate.  
  *Expected:* 3 of 20, 15%.
- [ ] **6.** **Must not be allowed or appear.** As Dr Bravo, look for Dr Charlie's operations by surgeon.  
  *Expected:* You see only your own activity.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 4.1, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 4.1 checks again, and tell me which lines to repeat.
```

### Done when

Every reference figure matches.

**Commit message:** `Add calculations, statistics and reports screens`

## Step 4.2: Excel, PowerPoint, PDF and printed lists

**Goal:** Download the reports and the two paper lists.

### Prompt to paste

```text
Do step 4.2 of docs/plan/04_reports_roles_sync.md. Build the Excel, PowerPoint and PDF downloads, the backlog list, the outreach list and a case report for each patient card. Include challenges and quality-improvement text per section and the completeness check. Do not load any export tool from another website.
```

### What Claude Code will do

- Build the monthly operational report and the M&M report in three formats.
- Build patient-level Excel: seen, admitted and discussions, with a sheet per call.
- Build the backlog list by ward and cubicle, with a blank name column for handwriting.
- Build the outreach list with Seen and Operated sections.
- Build the case report from the card: injury, operations, notes and the images the doctor ticks. Initials only, as PDF.
- Mark a report Draft until missing items are fixed.

### Automated checks before reporting

All of these must pass:

- Each file is opened by a test and its figures compared with the screen.
- PDF and PowerPoint pages are turned into pictures and checked for cut-off text.
- A cell starting with = is stored as plain text.
- Sync rows S29 (export part) and S39.

### My test script

- [ ] **1.** Download September 2026 as Excel, PowerPoint and PDF, and open each.  
  *Expected:* All three show 4 admissions and 6 operations done.
- [ ] **2.** Type `Demo challenge` under Theatre challenges and download the PowerPoint again.  
  *Expected:* The text is on the theatre challenges slide.
- [ ] **3.** Download the backlog PDF for all wards.  
  *Expected:* Each ward starts a new page, grouped by cubicle, with initials and a blank name column.
- [ ] **4.** Download the outreach list for Demo Site North.  
  *Expected:* Seen and Operated are separate. S.S.'s transfer date is `-`.
- [ ] **5.** Open C.C. and download the case report with one image ticked.  
  *Expected:* The PDF shows the card's details and that image only.
- [ ] **6.** **Must not be allowed or appear.** Look for a contact number in any download.  
  *Expected:* There is none.
- [ ] **7.** **Must not be allowed or appear.** Try to make the October 2026 report final.  
  *Expected:* It is refused: one demo cancellation has no reason.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 4.2, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 4.2 checks again, and tell me which lines to repeat.
```

### Done when

All files open, match the screen and print cleanly.

**Commit message:** `Add Excel, PowerPoint, PDF and printed lists`

## Step 4.3: Roles, search and the full connection check

**Goal:** Show each role only its own screens and prove the dashboards agree.

### Prompt to paste

```text
Do step 4.3 of docs/plan/04_reports_roles_sync.md. Finish the role views, staff screens and global search. Then run every row of docs/plan/11_sync_matrix.md and docs/plan/12_roles_matrix.md automatically. Compare every screen with the prototype and list any difference. Deploy and give me the Gate 4 list.
```

### What Claude Code will do

- Complete the **View as** switch for every screen.
- Build staff registration, approval, role change and removal screens.
- Finish global search, showing age, sex, diagnosis and dates.
- Run one complete patient story across all dashboards.
- Save screenshots of every screen beside the prototype.

### Automated checks before reporting

All of these must pass:

- All sync rows S01 to S42 pass.
- Every cell of the roles table passes for the screens.
- No unexplained visual difference from the prototype.
- Sync rows S37 (screen part) and S40.

### My test script

- [ ] **1.** Choose **View as** Nurse Delta.  
  *Expected:* Only Clinic, Stock and Statistics are visible.
- [ ] **2.** Choose **View as** Dr Bravo.  
  *Expected:* All clinical tabs and ward setup are there, but no hospital setup or staff approval.
- [ ] **3.** Search `A.A.`.  
  *Expected:* The result shows age, sex, diagnosis and dates.
- [ ] **4.** Follow the patient story in the Gate 4 list.  
  *Expected:* Each dashboard shows what the list says.
- [ ] **5.** **Must not be allowed or appear.** As Nurse Delta, search `A.A.`.  
  *Expected:* No ward patient is found.
- [ ] **6.** **Must not be allowed or appear.** As Nurse Delta, paste the ward board address into the browser.  
  *Expected:* Access is refused.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 4.3, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 4.3 checks again, and tell me which lines to repeat.
```

### Done when

All connections and role views pass and you accept the screens as final.

**Commit message:** `Finish roles, search and full connection check`

## Gate 4: your review

1. Open the link in the report. Do the test scripts above in order. Press **Reset demo data** first.
2. Write down what is wrong and what you would like changed. Keep the two lists apart.
3. Paste one of these:

```text
Gate 4 approved. Update the plan with anything we learned, then wait for my next prompt.
```

```text
Gate 4 not approved. Wrong: __. Wanted changes: __. Fix what is wrong first, tell me which changes affect the plan or the hours, run all phase 4 checks again and send me a new link.
```
