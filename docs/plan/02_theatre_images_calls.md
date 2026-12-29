# Phase 2: Theatre, operation images and calls (fictional data)

**At the end of this phase:** Theatre and calls work together with the ward board.

**Steps:** 3. **Prompts to paste:** 3. **Review gate:** Gate 2, after step 2.3.

Work through the steps in order. Paste one prompt, wait for the report, then paste the next. You can keep all the test scripts for the gate, unless the report asks you to look sooner. The standing rules in [00_overview.md](00_overview.md) apply to every step.

## Step 2.1: Theatre bookings, operations and the waiting list

**Goal:** Book, complete and cancel operations.

### Prompt to paste

```text
Do step 2.1 of docs/plan/02_theatre_images_calls.md. Build theatre bookings, completed operations, cancellation and the waiting list. There is no 'postponed'. Follow the statuses, reasons and warnings in docs/handoff/decisions_5_29Dec.md. Record every theatre field in docs/plan/15_data_fields.md. Where the prototype and docs/handoff/decisions_*.md differ, follow the newest decisions.
```

### What Claude Code will do

- Build every field in part 3 of the [field list](15_data_fields.md).
- Build the Theatre tab: bookings by date, with filters for status and ward.
- Lock the operation once it is confirmed done. Only a super user can correct it, with a reason, until discharge. The form can be saved unfinished before that.
- Mark a booked operation "Details needed" when its time has passed.
- Build booking and completion with a lead surgeon, any number of assistants, several procedures and linked injuries.
- Require only start, finish and lead surgeon to complete. Allow a finish on the next day.
- On cancellation, keep the patient in the ward, return them to Awaiting operation with the original waiting date, and count the cancellation on the card.
- Build "Stop awaiting" with a reason and new plan, and ask for a reason when someone leaves hospital while awaiting or booked.
- Allow a further operation after Post-op, and a Waiting at home group.
- Build the awaiting-operation flag, proposed date and delay reason.
- Let the surgical team add procedure, implant and other details until they confirm the operation as done. Images and post-operative notes can be added later.
- Build setup for procedures, with a draft list to edit, implant companies and extra fields.

### Automated checks before reporting

All of these must pass:

- Unit tests: finish after midnight, waiting time after a cancellation, every "Other" box.
- Browser tests for every status change in decisions_5, with its reason, warning and activity line.
- Sync rows S06, S07, S08, S09, S10, S11 and S29.

### My test script

- [ ] **1.** Book A.A. for tomorrow, procedure `Tibial nail`.  
  *Expected:* The card shows Booked for theatre.
- [ ] **2.** Mark B.B.'s operation done: start 23:30, finish 01:15, surgeon Dr Bravo, assistant Dr Charlie, implant company **Other**, `Demo Implants`.  
  *Expected:* A window warns that this is final. After confirming, it saves as 1 hour 45 minutes. B.B. moves to Post-op.
- [ ] **3.** **Must not be allowed or appear.** As Dr Bravo, open B.B.'s operation again and change the implant.  
  *Expected:* It is locked.
- [ ] **4.** Cancel A.A.'s booking, reason **Time constraint**.  
  *Expected:* A.A. stays in the same cubicle, is Awaiting operation with the original waiting date, and shows "Cancelled once". The activity list shows the reason.
- [ ] **5.** Press **Stop awaiting** for A.A., reason **Changed to conservative management**, plan `Demo cast`.  
  *Expected:* A.A. is Under care and leaves the waiting list. The reason and plan are on the activity list.
- [ ] **6.** **Must not be allowed or appear.** Mark an operation done without a surgeon.  
  *Expected:* It is refused.
- [ ] **7.** **Must not be allowed or appear.** Cancel with reason **Other** and no text.  
  *Expected:* It is refused.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 2.1, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 2.1 checks again, and tell me which lines to repeat.
```

### Done when

All booking outcomes work and the board follows each one.

**Commit message:** `Add theatre bookings, operations and waiting list`

## Step 2.2: Images on the operation record

**Goal:** Add, view, replace and delete images on an operation.

### Prompt to paste

```text
Do step 2.2 of docs/plan/02_theatre_images_calls.md. Build images on the operation record in browser-only mode, following the image rules in that file. Label them clearly as fictional and never send them anywhere.
```

### What Claude Code will do

- Accept JPG, PNG and WebP photos, up to 10 MB before shrinking. iPhone HEIC photos get a clear message if the browser cannot convert them.
- Allow at most 10 images per operation. Shrink to at most 1600 pixels on the long side and make a small preview.
- Re-save the picture so location and camera details are removed.
- Warn before adding: no faces, tattoos, name bands, or names on X-rays.
- Tag each image as photo, X-ray or fluoroscopy, and before, during or after.
- Show images on the operation and patient card. They can be used in the case report built in step 4.2.
- Record every add, view, replacement and deletion, with a reason for the last two.

### Automated checks before reporting

All of these must pass:

- Unit test: a sample photo containing a GPS location has none after saving.
- Browser tests for add, view, replace and delete, and for a slow connection.
- The test fails if any image is sent over the network.
- Sync row S12.

### My test script

- [ ] **1.** Open B.B.'s operation, press **Add image**, and choose a photo of a desk object.  
  *Expected:* A warning about faces and names appears first.
- [ ] **2.** Confirm, choose **During operation**, and save.  
  *Expected:* A small preview appears, labelled fictional.
- [ ] **3.** Open B.B.'s patient card.  
  *Expected:* The same image is there.
- [ ] **4.** Delete it with reason `wrong picture`.  
  *Expected:* It disappears, and the history shows who, when and why.
- [ ] **5.** **Must not be allowed or appear.** Try to add a PDF.  
  *Expected:* It is refused, with the allowed types listed.
- [ ] **6.** **Must not be allowed or appear.** Switch to Nurse Delta and look for theatre or images.  
  *Expected:* Neither is there.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 2.2, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 2.2 checks again, and tell me which lines to repeat.
```

### Done when

Images work on the operation and card, with location removed.

**Commit message:** `Add images to the operation record`

## Step 2.3: Calls and expected arrivals

**Goal:** Run a shared 08:00 to 08:00 call from start to handover.

### Prompt to paste

```text
Do step 2.3 of docs/plan/02_theatre_images_calls.md. Build the shared call, joining and sign-off, patients seen, hospital discussions, expected arrivals and handover, following decisions_2 and docs/handoff/decisions_3_28Dec.md. The on-call form has one row per patient and a column for every admission detail. Leave out the prototype's totals-only calls. Run all phase 2 checks, deploy, and give me the Gate 2 list.
```

### What Claude Code will do

- Build one shared call per day, joined by several doctors, each signing off separately.
- Record a late start as 08:00 and keep the real button time.
- Close at the last sign-off, or automatically at 10:00. After an automatic close, a notice on the super user's dashboard asks them to check and complete it. Before 10:00 they cannot. Reopening needs a reason.
- Let the next call start from 08:00 even if the old one is open.
- Build patients seen, discussions, expected arrivals, Patient arrived and Did not arrive.
- Build the handover screen: injury date, mechanism, place, diagnosis, health background, status and tasks. Doctors only.
- Hand over expected arrivals and unfinished operations to the next call.
- Add a demo clock, so you can test 08:00 and 10:00 without waiting.

### Automated checks before reporting

All of these must pass:

- Unit tests at 07:59, 08:00, 09:59 and 10:00, and across month end.
- Browser tests with two doctors on one call.
- Sync rows S13, S14 (call part), S16, S17, S18, S19, S20, S38 (call part) and S41.

### My test script

- [ ] **1.** Set the demo clock to today 08:20 and press **Start call** as Dr Alpha.  
  *Expected:* The call shows 08:00 as its start and 08:20 as the button time.
- [ ] **2.** Switch to Dr Bravo and join.  
  *Expected:* The same call shows both doctors.
- [ ] **3.** Add patient `L.L.`, male, 40, X-ray `X-9002`, outcome **Admit** to Ward 2.  
  *Expected:* L.L. is on the call list and the ward board, once each.
- [ ] **4.** Press **Patient arrived** for F.F.  
  *Expected:* The form is already filled in. After saving, F.F. leaves Expected arrivals.
- [ ] **5.** Add a discussion: `M.M.`, female, 30, transfer accepted.  
  *Expected:* M.M. appears under Expected arrivals.
- [ ] **6.** Set the demo clock to tomorrow 08:05 and press **Start call** as Dr Charlie.  
  *Expected:* The new call starts, although the old one is still open.
- [ ] **7.** **Must not be allowed or appear.** As Dr Alpha at 08:05, try to close the old call for the team.  
  *Expected:* It is refused until 10:00.
- [ ] **8.** Set the demo clock to tomorrow 10:00.  
  *Expected:* The old call is closed. M.M. and any unfinished operations are on the new call.
- [ ] **9.** Open the dashboard as Dr Alpha and complete the closed call from the notice.  
  *Expected:* The notice disappears and the history shows who completed it.
- [ ] **10.** **Must not be allowed or appear.** Try to edit the closed call as Dr Bravo.  
  *Expected:* It is locked.
- [ ] **11.** **Must not be allowed or appear.** Reopen it as Dr Alpha without a reason.  
  *Expected:* It is refused.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 2.3, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 2.3 checks again, and tell me which lines to repeat.
```

### Done when

A complete call can be run and handed over, with nothing lost.

**Commit message:** `Add shared calls, expected arrivals and handover`

## Gate 2: your review

1. Open the link in the report. Do the test scripts above in order. Press **Reset demo data** first.
2. Write down what is wrong and what you would like changed. Keep the two lists apart.
3. Paste one of these:

```text
Gate 2 approved. Update the plan with anything we learned, then wait for my next prompt.
```

```text
Gate 2 not approved. Wrong: __. Wanted changes: __. Fix what is wrong first, tell me which changes affect the plan or the hours, run all phase 2 checks again and send me a new link.
```
