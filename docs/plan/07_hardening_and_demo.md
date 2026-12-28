# Phase 7: Safety checks and the February demo

**At the end of this phase:** The demo is safe, rehearsed and recoverable. This does not approve real patient data.

**Steps:** 3. **Prompts to paste:** 3. **Review gate:** Gate 7, after step 7.3.

Work through the steps in order. Paste one prompt, wait for the report, then paste the next. You can keep all the test scripts for the gate, unless the report asks you to look sooner. The standing rules in [00_overview.md](00_overview.md) apply to every step.

## Step 7.1: Security, speed and weak-connection check

**Goal:** Look for weaknesses before others see it.

### Prompt to paste

```text
Do step 7.1 of docs/plan/07_hardening_and_demo.md. Review the whole app for security, privacy, speed and weak connections. Fix what you find, and list anything left with its risk.
```

### What Claude Code will do

- Review access, sessions, uploads, downloads and logs.
- Check outside packages for known weaknesses.
- Test on a slow phone connection and with a year's worth of fictional records.
- Check text size, contrast and keyboard use.

### Automated checks before reporting

All of these must pass:

- The complete test set passes.
- No serious known weakness is left unexplained.
- On a simulated slow 3G connection the ward board is usable within 5 seconds after the first visit.
- Logs contain no patient details, passwords or image links.

### My test script

- [ ] **1.** Read the findings list.  
  *Expected:* Each item is fixed, or explained with its risk.
- [ ] **2.** Use the ward board on mobile data.  
  *Expected:* It opens and can be used.
- [ ] **3.** **Must not be allowed or appear.** Leave the app untouched for 15 minutes, then click.  
  *Expected:* You must sign in again.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 7.1, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 7.1 checks again, and tell me which lines to repeat.
```

### Done when

No serious weakness is open and weak connections are handled.

**Commit message:** `Fix security, speed and connection findings`

## Step 7.2: Demo data, backup and restore

**Goal:** Prepare a demo that can be rebuilt quickly.

### Prompt to paste

```text
Do step 7.2 of docs/plan/07_hardening_and_demo.md. Prepare the demo hospitals, accounts and three months of fictional data. Take a backup, restore it into a separate test database, and prove the figures match. Do not overwrite the demo database.
```

### What Claude Code will do

- Load invented data for two demo hospitals.
- Write a one-page restore guide.
- Practise the restore in a separate database.
- Confirm that the demo database will not expire before the show-and-tell. The free plan makes no backups, so keep a separate copy.

### Automated checks before reporting

All of these must pass:

- Counts and report figures match after the restore.
- The data contains no real names, file numbers or departmental content.

### My test script

- [ ] **1.** Open the demo.  
  *Expected:* Every dashboard has believable fictional content.
- [ ] **2.** Read the restore result.  
  *Expected:* Record counts before and after are equal.
- [ ] **3.** **Must not be allowed or appear.** As a Hospital A user, search for `H.H.`.  
  *Expected:* Hospital B's patient is not found.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 7.2, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 7.2 checks again, and tell me which lines to repeat.
```

### Done when

The demo can be rebuilt and a restore has been proven.

**Commit message:** `Add demo data and tested restore guide`

## Step 7.3: Rehearsal and handover

**Goal:** Practise the show-and-tell and close open points.

### Prompt to paste

```text
Do step 7.3 of docs/plan/07_hardening_and_demo.md. Write a 20-minute demo script covering every module, a one-page guide for doctors and one for nurses, and a backup plan for no internet. Run everything once more and give me the Gate 7 list.
```

### What Claude Code will do

- Write the demo script with exact clicks.
- Write the two user guides.
- Prepare a recorded or screenshot version for no internet.
- List what must happen before any real patient data.

### Automated checks before reporting

All of these must pass:

- The complete test set passes on the final version.
- The demo script itself runs as a browser test.

### My test script

- [ ] **1.** Follow the demo script with a timer.  
  *Expected:* It finishes in about 20 minutes with no surprises.
- [ ] **2.** Give a colleague the nurse guide.  
  *Expected:* They can book a patient and enter daily figures without help.
- [ ] **3.** **Must not be allowed or appear.** Look for the fictional-data banner on every tab.  
  *Expected:* It is never missing.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 7.3, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 7.3 checks again, and tell me which lines to repeat.
```

### Done when

You have rehearsed successfully and accepted the demo version.

**Commit message:** `Add demo script, user guides and final checks`

## Gate 7: your review

1. Open the link in the report. Do the test scripts above in order.
2. Write down what is wrong and what you would like changed. Keep the two lists apart.
3. Paste one of these:

```text
Gate 7 approved. Update the plan with anything we learned, then wait for my next prompt.
```

```text
Gate 7 not approved. Wrong: __. Wanted changes: __. Fix what is wrong first, tell me which changes affect the plan or the hours, run all phase 7 checks again and send me a new link.
```
