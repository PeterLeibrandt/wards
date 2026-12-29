# Phase 1: App frame and ward board (fictional data)

**At the end of this phase:** The new app opens on a Vercel link and looks like the prototype. You can manage wards, cubicles and patients. Everything is fictional and stays in your browser.

**Steps:** 5. **Prompts to paste:** 5. **Review gate:** Gate 1, after step 1.5.

Work through the steps in order. Paste one prompt, wait for the report, then paste the next. You can keep all the test scripts for the gate, unless the report asks you to look sooner. The standing rules in [00_overview.md](00_overview.md) apply to every step.

## Step 1.1: Workspace, test tools and the first link

**Goal:** Set up a safe place to build, so the live Render demo is not touched.

### Prompt to paste

```text
Start step 1.1 of docs/plan/01_shell_and_ward_board.md. Create the branch build/wards-v2 and do not change main or the live Render demo. Set up the unit tests, the Playwright browser tests and the shared look of the prototype (colours, buttons, form fields, pop-ups). Then guide me click by click through connecting Vercel to this repository. Report as the plan describes.
```

### What Claude Code will do

- Create the branch `build/wards-v2`. The current demo stays on `main`.
- Add `frontend/src/ui/` with the prototype's colours, buttons, badges, fields and pop-up window.
- Add Vitest (rules) and Playwright (screens), plus a GitHub check that runs both on every push.
- Add `vercel.json`, a permanent "Fictional data only" banner, and guidance for the Vercel sign-up.

### Automated checks before reporting

All of these must pass:

- Existing 38 backend tests still pass.
- New unit and browser tests pass on desktop and phone width.
- The production build finishes without errors.
- No secret, `.env` file or departmental file is in the commit.

### My test script

- [ ] **1.** Open the Vercel link I give you.  
  *Expected:* The page opens with the fictional-data banner at the top.
- [ ] **2.** Open the same link on your phone.  
  *Expected:* Text is readable and nothing runs off the side.
- [ ] **3.** Open the old Render demo.  
  *Expected:* It still shows the old sign-in page.
- [ ] **4.** **Must not be allowed or appear.** Look for any patient or staff name on the new page.  
  *Expected:* There is none.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 1.1, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 1.1 checks again, and tell me which lines to repeat.
```

### Done when

The Vercel link opens on computer and phone, and the Render demo is unchanged.

**Commit message:** `Set up build workspace, tests and shared look`

## Step 1.2: Fictional data and the swappable data layer

**Goal:** Put all fake data in files you can edit, behind one doorway that the real database can later replace.

### Prompt to paste

```text
Do step 1.2 of docs/plan/01_shell_and_ward_board.md. Build the data layer and the fictional data files exactly as listed in docs/plan/10_test_matrix.md. Every record belongs to a hospital and a department. Screens may only get data through this layer. Also write docs/data-dictionary.md, the first draft of the database design, in plain language.
```

### What Claude Code will do

- Add `frontend/src/data/` with one set of functions per area (patients, theatre, calls, clinic, outreach, stock, reports).
- Add `frontend/src/data/mock/*.json` with the standard fictional patients, staff and reference month.
- Keep changes in this browser only, with a **Reset demo data** button.
- Put South African time, age groups and the "Other needs text" rule in one shared file.
- Draft `docs/data-dictionary.md`.

### Automated checks before reporting

All of these must pass:

- Unit tests: a time between midnight and 02:00 keeps the correct South African date; age 12 is paediatric and 13 is adult; "Other" without text is refused.
- A check fails the build if a screen reads the fake files directly.
- Reset returns exactly the standard data.

### My test script

- [ ] **1.** Open `frontend/src/data/mock/patients.json` on GitHub.  
  *Expected:* You can read the fake patients: initials, no names.
- [ ] **2.** Press **Reset demo data** on the link and confirm.  
  *Expected:* A message says the demo data was restored.
- [ ] **3.** **Must not be allowed or appear.** Press **Reset demo data**, then **Cancel**.  
  *Expected:* Nothing changes.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 1.2, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 1.2 checks again, and tell me which lines to repeat.
```

### Done when

Fake data is readable, resettable and used only through the data layer.

**Commit message:** `Add fictional data files and swappable data layer`

## Step 1.3: Tabs, wards, cubicles and hospital lists

**Goal:** Recreate the prototype's frame and its setup screens.

### Prompt to paste

```text
Do step 1.3 of docs/plan/01_shell_and_ward_board.md. Build the header, tabs, global search box and the setup screens for the hospital, wards, cubicles and transfer hospitals. They must look and behave like the prototype. Follow docs/handoff/decisions_3_28Dec.md for the ward names, the choice of hospitals and who may change what.
```

### What Claude Code will do

- Build the tabs Ward board, Theatre, Clinic, Calls, Outreach, Stock and Reports. Unfinished tabs say "Coming in phase N".
- Build ward and cubicle setup for all doctors. Start with Ward 1 to 12, Chilli 1 to 4, ICU and NICU.
- Build hospital setup for super users: hospital name, province, and the transfer-in and transfer-out lists. The transfer-in list is also the outreach site list.
- Add a searchable list of public hospitals in all nine provinces, from a named public source, with "Add a hospital that is not listed".
- Block removal of anything in use; offer "Hide" instead.
- Add a simple **View as** switch for the fictional staff, so roles can be tried from now on.
- Limit all other setup to super users.

### Automated checks before reporting

All of these must pass:

- Browser tests for every setup action.
- Side-by-side screenshots against the prototype at desktop and phone width.
- Sync rows S27 and S28 (first part).

### My test script

- [ ] **1.** Click each tab.  
  *Expected:* Each opens. Unfinished ones say which phase brings them.
- [ ] **2.** As Dr Bravo, open ward setup and add cubicle `Cubicle 9` to Ward 2.  
  *Expected:* Cubicle 9 appears on the Ward 2 board.
- [ ] **3.** As Dr Alpha, add transfer-in hospital `Demo Site West`.  
  *Expected:* It appears in the hospital list.
- [ ] **4.** Open the hospital list and choose each province in turn.  
  *Expected:* Each province shows its hospitals.
- [ ] **5.** **Must not be allowed or appear.** Try to delete Cubicle 1, which has a patient.  
  *Expected:* It is refused, with a reason.
- [ ] **6.** **Must not be allowed or appear.** Add `Cubicle 9` to Ward 2 again.  
  *Expected:* It is refused as a duplicate.
- [ ] **7.** **Must not be allowed or appear.** As Dr Bravo, try to change the hospital name.  
  *Expected:* There is no such option.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 1.3, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 1.3 checks again, and tell me which lines to repeat.
```

### Done when

All tabs open, setup changes appear on the board, and items in use cannot be deleted.

**Commit message:** `Add app frame, wards, cubicles and hospital lists`

## Step 1.4: Ward board, admission and diagnosis

**Goal:** Admit a patient and see the card on the board.

### Prompt to paste

```text
Do step 1.4 of docs/plan/01_shell_and_ward_board.md. Build the ward board (stage view and cubicle view with drag and 'Move to'), admission, editing and the diagnosis fields, matching the prototype and the decisions documents, above all docs/handoff/decisions_5_29Dec.md, then decisions_4 and decisions_3. Record every admission and ward field in docs/plan/15_data_fields.md. Use docs/plan/14_diagnosis_list.md for the diagnosis choices.
```

### What Claude Code will do

- Build cards, badges, stage and cubicle views, press-and-hold drag and the **Move to** list.
- Build every field in parts 1 and 2 of the [field list](15_data_fields.md), all visible, with a count of what is still missing on each card.
- Build admission: initials, optional file and X-ray numbers, sex, age, arrival time, separate injury date, admitting doctor, and casualty or transfer in with the hospital.
- Allow one or more injuries, with every optional detail in the diagnosis list, including Gustilo-Anderson and AO/OTA. All can be edited while the patient is admitted.
- Follow the form order in [decisions_5](../handoff/decisions_5_29Dec.md): identifiers, injury, health background, plan. Name and surname sit beside the initials and follow the identity setting.
- Build the four statuses, and the activity list on each card.
- Build one shared warning window for final and important decisions. Cubicle moves have no warning: a 0.3 second hold on touch, and Undo after using the button.
- Offer the mechanism list in decisions_5, and keep "Place of accident" apart from "Bone and part of the bone".
- Show the **More options** section at the bottom for identity details. It is open in the demo for invented data and has one setting that hides and locks it for real use.
- Badge patients whose main department is another one, and count them as ours.
- Flag a card with no file or X-ray number.
- Refuse a second open admission with the same file or X-ray number and initials. Only warn when initials, sex and age match.
- Build admission source, reason for admission, current location and the needed fields from the [specification check](16_spec_check.md).
- Build the small task list on the card.

### Automated checks before reporting

All of these must pass:

- Unit tests for every required field and every "Other" box.
- Browser tests for admit, edit, drag and Move to, with mouse and touch.
- A test compares the forms with parts 1 and 2 of the field list and fails if a field is missing.
- With the identity setting off, the section, name and surname are hidden and the data layer refuses their values. Off is the default.
- Sync rows S01, S02 and S36 (ward board part).

### My test script

- [ ] **1.** Admit `J.J.`, male, 25, X-ray `X-9001`, from Casualty, surgical management, now in the ward, fracture, tibia shaft, left, to Ward 2.  
  *Expected:* The card appears under Admissions, with the correct diagnosis.
- [ ] **2.** Drag J.J. to Cubicle 1.  
  *Expected:* The card moves. After a page refresh it is still there.
- [ ] **3.** On your phone, use **Move to** to choose Cubicle 2.  
  *Expected:* The card moves.
- [ ] **4.** Admit `K.K.`, female, 12, the same way, but tick **No X-ray** and leave the file number empty.  
  *Expected:* It saves with Paediatric and Missing identifier badges.
- [ ] **5.** Open J.J. and add: mid-shaft, open, Gustilo-Anderson II, injured yesterday, transferred from Demo Site North.  
  *Expected:* All of it saves and shows on the card.
- [ ] **6.** **Must not be allowed or appear.** Enter the name `John Smith`.  
  *Expected:* It is refused: demo names must start with Demo. `Demo Jabu` is accepted.
- [ ] **7.** **Must not be allowed or appear.** Admit someone with mechanism **Other** and no text.  
  *Expected:* Save is blocked and the missing box is named.
- [ ] **8.** **Must not be allowed or appear.** Try to enter a full name such as `John Smith` as initials.  
  *Expected:* It is refused: initials only.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 1.4, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 1.4 checks again, and tell me which lines to repeat.
```

### Done when

Patients can be admitted, edited and moved on computer and phone.

**Commit message:** `Add ward board, admission and diagnosis`

## Step 1.5: Transfers, discharge, closed records and card photos

**Goal:** Finish the patient's journey on the ward.

### Prompt to paste

```text
Do step 1.5 of docs/plan/01_shell_and_ward_board.md. Build ward transfer, hospital transfer, discharge, death and other closure, the Closed section, photos on the patient card, and follow-up notes after discharge. Run every phase 1 check, deploy, and give me the link and the Gate 1 list.
```

### What Claude Code will do

- Build all ways of closing an admission, with date, time and the ICU question.
- Keep one continuous stay when a patient changes ward.
- Build Closed: discharges, transfers by hospital, deaths and other.
- Add photos to the card, kept in this browser and labelled fictional.
- After discharge, lock the card for everyone, except for follow-up or post-operative notes and their images. Before discharge, show what is still missing.
- Let a returning patient who needs a bed have a new card, linked to the old one.
- Build the follow-up fields in part 5 of the [field list](15_data_fields.md).
- Run the complete phase 1 test set.

### Automated checks before reporting

All of these must pass:

- Unit test: 23 hours 59 minutes is 0 days and 24 hours is 1 day.
- Browser tests for each closure type.
- Sync rows S03, S04, S05 (ward part) and S42.

### My test script

- [ ] **1.** Transfer J.J. to Chilli 1.  
  *Expected:* A window first shows J.J., from Ward 2 to Chilli 1, and asks if you are sure. After confirming, J.J. is in Chilli 1 under Admissions, and no longer in Ward 2.
- [ ] **2.** Discharge J.J., ICU **No**.  
  *Expected:* A window warns that this is final. After confirming, J.J. leaves the board and appears under Closed, Discharges.
- [ ] **3.** Open J.J. under Closed and add follow-up note `Demo wound clean` with a photo of a desk object.  
  *Expected:* Both are saved on the card.
- [ ] **4.** **Must not be allowed or appear.** As Dr Bravo, then as Dr Alpha, try to change J.J.'s diagnosis after discharge.  
  *Expected:* It is locked for both.
- [ ] **5.** Transfer K.K. to another hospital.  
  *Expected:* K.K. appears under that hospital's transfers.
- [ ] **6.** **Must not be allowed or appear.** Close a patient as **Other** without text.  
  *Expected:* It is refused.
- [ ] **7.** **Must not be allowed or appear.** Enter a discharge time before the admission time.  
  *Expected:* It is refused.

### If a check fails

Paste this, with the gaps filled in and a screenshot if you can:

```text
Step 1.5, test line __ failed. I clicked or typed: __. I expected: __. I saw: __. Find the cause, fix only this, add a test so it cannot return, run the step 1.5 checks again, and tell me which lines to repeat.
```

### Done when

Every closure type works and all phase 1 checks pass.

**Commit message:** `Add transfers, discharge, closed records and card photos`

## Gate 1: your review

1. Open the link in the report. Do the test scripts above in order. Press **Reset demo data** first.
2. Write down what is wrong and what you would like changed. Keep the two lists apart.
3. Paste one of these:

```text
Gate 1 approved. Update the plan with anything we learned, then wait for my next prompt.
```

```text
Gate 1 not approved. Wrong: __. Wanted changes: __. Fix what is wrong first, tell me which changes affect the plan or the hours, run all phase 1 checks again and send me a new link.
```
