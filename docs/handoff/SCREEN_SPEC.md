# Ward Operations Dashboard: screen and form specification (admission form first)

Dec 29, 2026 · @Peter Leibrandt

## 1. How to use this document and the rules that apply everywhere

This document describes every screen and form of the Ward Operations Dashboard as built in the working prototype (`ward_dashboard_v3`), plus the decisions made since. Claude Code builds each form from the field tables below. Where the prototype and this document differ, this document wins, and the differences are marked **NEW**.

**Status tags used in the tables**

- **In prototype**: already built and tested in the prototype; reproduce it.
- **NEW**: decided in conversation, not yet in the prototype.
- **To decide**: needs Peter’s answer before it is built.

**Rules that apply to every form**

1. Patients are identified by **initials only** (POPIA). No full names, anywhere, including exports and printed lists.
2. **Paediatric means 12 years and under.** Adult means 13 and over.
3. Every option called **Other** shows a free-text box, and the form cannot be saved until it is filled.
4. All dates and times are **Africa/Johannesburg (SAST, UTC+02:00)**, never UTC.
5. A required field blocks saving and says in plain words what is missing. Optional fields never block saving.
6. Data entered once appears wherever else it is needed. Nothing is typed twice (see section 9).
7. Hospital isolation: a user only sees data of hospitals where they have an approved membership. The rule is enforced in the backend, not only hidden in the screen.
8. Fictional data only until the hospital approves live use.

**Field notation**: *Required* blocks saving. *Optional* does not. *Type* is the control: text, number, date, time, dropdown, buttons (one choice), checkbox, multi-entry.

## 2. The admission form (“New admission”)

**Purpose.** Record a patient who comes under Orthopaedics, in under a minute, with the operational data needed for ward rounds, theatre planning, tracking and reports. It is not a full clinical assessment: no history, examination or investigation write-up.

**Opened from** the “New admission” button on the ward board. Anyone with doctor or administrator rights can open it, at any time, whether or not they are on call. It also opens from a call entry (“Admit to ward”) and from an expected arrival (“Patient arrived”). In those cases the fields already known are pre-filled.

**Result of saving.** The patient appears on the ward board in the chosen ward’s *Admissions* bucket with no cubicle. A cubicle is assigned afterwards by dragging the card or from the card menu. Case numbers are sequential per hospital. If “Taken to theatre on admission” is ticked, a theatre booking is created automatically.

### 2.1 Who and where

| Field | Type | Rule | Status |
| --- | --- | --- | --- |
| Admit to ward | dropdown of the hospital’s wards | Required. Defaults to the ward currently open. | In prototype |
| Initials | text | Required. Initials only, for example T.K. | In prototype |
| X-ray number(s) | multi-entry list, or the checkbox “No X-ray” | Required: at least one number, or “No X-ray” ticked. | In prototype |
| Hospital file number | text | Optional. Separate from the X-ray number. An initials-only card is allowed and flagged. | In prototype |
| Sex | buttons: Male, Female | Required. Defaults to Male. | In prototype |
| Age (years) | number, 0 or more | Optional in the prototype. Reports need age for the paediatric split (12 and under), so **To decide**: make it required. | In prototype / To decide |
| Admission date | date | Required. Defaults to today (SAST). | In prototype |
| Admission time | time | Required, defaults to now. Length of stay runs from this time: each full 24 hours counts as one day, under 24 hours is 0 days, and the hours are kept. | **NEW** |

### 2.2 Source, responsibility and location

| Field | Type | Rule | Status |
| --- | --- | --- | --- |
| Admission source | dropdown | Required. Options: Casualty; Orthopaedic OPD; Other hospital; Other ward or department in this hospital; Elective admission. | Prototype has local, ward transfer and hospital; the five options are **NEW** |
| Received from | dropdown or text | Required when the source is another hospital or ward. For hospitals, the list is the hospital’s *transfer-in hospitals* (the same list outreach sites use), editable by an administrator. For wards, the list of wards. | In prototype (hospital list) |
| Admitting doctor | dropdown of doctors with membership | Required. Defaults to the signed-in doctor. Surgeons not in the system are entered through “Other” with the name as text. | **NEW** |
| Linked call | automatic | If the admission is made while a call is open, it links to that call. An elective admission done on someone else’s call can be added to that call, showing who admitted it and where from. The call refers to the admission by ID and time; it does not own the patient. | **NEW** |
| Reason for admission | dropdown | Required. Options: Surgical management; Conservative management; Treating sepsis; Pain control or observation; Other (text required). | **NEW** |
| Current location | dropdown | Required. Options: Orthopaedic ward (cubicle assigned later); Casualty; Another department or ward; Awaiting a bed. A patient can be admitted under Orthopaedics while still physically elsewhere. | **NEW** |
| Primary discipline | dropdown | Orthopaedics (default) or another department. **To decide**: whether the patient counts as an orthopaedic admission while another department is primary, or only from the moment Orthopaedics takes over. This changes length of stay and patient-days. | **To decide** |
| Emergency case | checkbox | Optional. Counts in emergency statistics. | In prototype |

### 2.3 Diagnosis and injury

The diagnosis block is described in full in section 3. It captures: category (Fracture, Soft tissue, Other), bone, level of the bone, side, a diagnosis note, mechanism of injury, and the optional AO/OTA classification.

| Field | Type | Rule | Status |
| --- | --- | --- | --- |
| Injury date | date | Optional. Cannot be after the admission date. Shows “days before admission” on the record. | In prototype |
| Arrival time | time | Optional. | In prototype |
| Fracture type | buttons: Not recorded, Closed, Open | Optional. Defaults to Not recorded. | In prototype |
| Gustilo grade | dropdown: I, II, IIIA, IIIB, IIIC, Not graded | Shown only when the fracture is Open. | In prototype |
| Polytrauma | checkbox | Optional. | In prototype |
| Clinical summary | multi-line text | Optional. Brief note on presentation. No identifying details. | In prototype |

### 2.4 Theatre on admission and waiting list

| Field | Type | Rule | Status |
| --- | --- | --- | --- |
| Taken to theatre on admission | checkbox | If ticked, a theatre booking for the admission date is created. | In prototype |
| Procedure | text | Required when the box above is ticked. | In prototype |
| Urgency | buttons: Emergency, Elective | Defaults to Emergency. | In prototype |
| Awaiting an operation | checkbox | Puts the patient on the backlog list until an operation is marked Done. Records the date they started waiting. | In prototype |
| Proposed date of operation | date | Optional, only when awaiting. | In prototype |
| Reason not yet operated | dropdown | Options: No theatre time; No bed or ICU space; Patient not fit for surgery; Awaiting implant; Awaiting investigations or blood; Soft tissue not ready; Awaiting consent or family; Surgeon or anaesthetist unavailable; Other (text required). Defaults to Not recorded. | In prototype |

### 2.5 Extras

| Field | Type | Rule | Status |
| --- | --- | --- | --- |
| Pre-op or admission images | upload, several allowed | Optional. Photos only, no faces or identifying tags. Stored on the case as category *pre-op*. | In prototype (browser only) |
| Custom fields | as configured | The administrator can add fields (text, number, date, yes/no, choice list) that apply to admissions. A choice starting with “Other” asks for text. | In prototype |
| On-call date | date | Defaults to the admission date. Replaced by the automatic call link once calls are built. | In prototype |

### 2.6 Buttons and messages

- **Add to board** is disabled until the required fields are filled. Under it, a line lists what is still needed, for example: “Needed: initials, and an X-ray number or No X-ray”.
- Cancel closes the form without saving.
- After saving, an administrator or doctor can correct the record with **Edit**. Every edit is recorded in the audit trail (who, when, what changed).
- **Duplicate check**: a second open admission for the same patient in the same hospital is refused with a message. Matching uses file number or X-ray number plus initials.

### 2.7 Tests for this form

1. Open the form, fill only initials, press Add: it is disabled and says an X-ray number or “No X-ray” is needed.
2. Tick “No X-ray”, save: the patient appears in the Admissions bucket of the chosen ward.
3. Choose bone “Other bone” and leave the text empty: saving is blocked until it is filled.
4. Choose Open fracture: the Gustilo dropdown appears. Choose Closed: it disappears.
5. Tick “Awaiting an operation” with reason “Other”: the text box is required. The patient appears on the backlog list.
6. Tick “Taken to theatre on admission” with no procedure: blocked. With a procedure: a booking appears in Theatre.
7. Log in as a nurse: the New admission button and the ward board are not available.

## 3. Diagnosis block: bones, levels, soft tissue, other, AO/OTA

The same diagnosis block is used on the admission form, the edit form, outreach patients and call entries. The patient’s diagnosis label is built from it automatically, for example *Fracture, Tibia (Distal), Left*. Nobody types the label.

### 3.1 Step by step

1. **Category** (buttons, required): Fracture, Soft tissue, Other.
2. If **Fracture**: choose the **bone**. If the bone is a long bone, also choose the **level**. Then choose the **side**. Then optionally the diagnosis note, mechanism and AO/OTA classification.
3. If **Soft tissue**: choose the limb (Upper or Lower) and the side (Left or Right).
4. If **Other**: type the other diagnosis (required). No bone, side or mechanism is asked.

### 3.2 Option lists (as in the prototype)

| Field | Options | Rule |
| --- | --- | --- |
| Long bones | Humerus, Radius, Ulna, Femur, Tibia, Fibula | These bones ask for a level. |
| Other bones | Clavicle, Pelvis, Ankle (malleolar), Hand / metacarpal, Foot / metatarsal, Spine, Other bone | No level asked. “Other bone” requires the bone typed in. |
| Level of a long bone | Proximal, Shaft, Distal | Required for long bones, defaults to Proximal. |
| Side of fracture | Not recorded, Left, Right, Both, N/A | Optional. Defaults to Not recorded. |
| Soft tissue limb | Upper limb, Lower limb | Required for soft tissue. |
| Soft tissue side | Left, Right | Required for soft tissue. |
| Mechanism of injury | Fall, Road traffic accident, Direct blow / trauma, Sports injury, Assault, Penetrating injury, Other, Unspecified | “Other” requires text. Not shown for the category Other. |
| Diagnosis note | free text | Optional. Examples: post ex-fix, post ORIF, sepsis. |

### 3.3 Report categories (how a diagnosis counts in statistics)

The monthly report counts admissions in four fracture groups plus Other: **Supracondylar fracture, Major long bone, Minor long bone, Ankle, Other**. The prototype lets the user pick the bone only, so the group must be worked out automatically. Proposed mapping, **to be confirmed by Peter**:

| Report group | Rule |
| --- | --- |
| Supracondylar fracture | Humerus, level Distal, patient aged 12 or under (paediatric). **To decide**: or a separate “Supracondylar” choice for the surgeon to pick. |
| Major long bone | Femur, Tibia, Humerus (all levels), except those counted as supracondylar. |
| Minor long bone | Radius, Ulna, Fibula. |
| Ankle | Ankle (malleolar). |
| Other | Everything else: clavicle, pelvis, hand, foot, spine, other bone, soft tissue and Other. |

The report also shows *fractures by bone and level* for long bones, for example “Tibia, distal”, and *fractures by operation*: the percentage of each fracture type operated and which operations were done (cohorted by admission month).

### 3.4 AO/OTA classification (optional, for academic use)

**NEW.** An optional block, shown below the diagnosis note when the category is Fracture. The surgeon classifies the fracture themselves, after reviewing the X-ray. It never blocks saving, and it can be added or changed later from the patient card by a doctor.

| Field | Type | Rule |
| --- | --- | --- |
| Classified by | automatic | The signed-in doctor and the date and time. Shown on the card. |
| Bone | pre-filled from the diagnosis | Humerus 1, Radius/Ulna 2, Femur 3, Tibia/Fibula 4. Not offered for bones outside these. |
| Segment | pre-filled from the level | Proximal 1, Diaphysis (shaft) 2, Distal 3. Tibia/Fibula distal also offers Malleolar 44. |
| Type | buttons: A, B, C | The meaning of A, B and C depends on the segment: shaft A simple, B wedge, C complex; proximal and distal A extra-articular, B partial articular, C complete articular. The form shows the meaning beside each letter. |
| Group | buttons: 1, 2, 3 | Optional. |
| Subgroup / qualification | text | Optional. Free text for the finer code or the universal modifiers. |
| Resulting code | automatic, editable | For example 42A1 (Tibia shaft, type A, group 1). The surgeon can overwrite it by typing the code. |
| Not classifiable / unsure | checkbox | Records that the surgeon looked and could not classify. |

Validation: the code must match the pattern bone-and-segment digits followed by a letter A, B or C and an optional group digit. An unknown code is refused with a message and can be saved only as free text in the note.

**Check before building.** The AO/OTA compendium differs between bones (for example proximal femur 31 uses different types). Peter or another surgeon must confirm the exact option lists against the current compendium before they are fixed in the app. Until then the code is free text with the pattern check above.

**Later, not now.** X-ray images attached to a classification can later be used to train an image-classification model. Therefore: keep the classification, who made it, when, and the X-ray(s) it relates to as separate stored fields, never only inside a note. Images and their classification must never leave the system without separate approval.

### 3.5 Tests for the diagnosis block

1. Choose Fracture, Tibia: the level dropdown appears. Choose Clavicle: it disappears.
2. Choose “Other bone” and leave the text empty: blocked. Fill it: allowed, and the label shows the typed bone.
3. Choose Soft tissue: bone and mechanism fields behave as listed. Choose Other: only the typed diagnosis appears.
4. Choose Mechanism “Other”: text required.
5. Enter AO/OTA 42A1 on a tibia shaft fracture: saved, with doctor and time. Enter “99Z9”: refused.
6. Leave AO/OTA empty: the admission saves normally.
7. Report: a distal humerus fracture in a child aged 6 counts under Supracondylar (if the proposed rule is confirmed).

## 4. Ward board, cubicles and the patient card

**Purpose.** The doctors’ main working screen: every inpatient of the hospital’s wards, where they lie, and what is happening to them. It replaces the Trello board.

### 4.1 Layout

- A ward selector at the top. At Themba: Ward 2 and Chilli 1. Wards and cubicles are configured by an administrator, so other hospitals can have their own.
- The board has four columns. A card moves between them automatically from its latest theatre booking, never by hand:

| Column | A patient is here when |
| --- | --- |
| New admission / Under care | No theatre booking yet, or the last booking was cancelled |
| Awaiting procedure | A booking exists with status Awaiting or Postponed |
| Booked for theatre | The last booking is Booked |
| Post-op | The last booking is Done |

- Patients are also grouped by **cubicle** (for example Cubicle A). New admissions sit in the *Admissions (no cubicle yet)* group until placed. Moving a patient to another cubicle is drag and drop, or a menu on the card. A move closes the old placement and opens the new one, at the same moment.
- Cubicle level is tracked. Individual bed numbers are not (**To decide**).

### 4.2 What a card shows

Case number; initials; sex and age; diagnosis label; days in ward so far; badges for Emergency, Open fracture (with Gustilo grade), Polytrauma, Awaiting op (backlog), and Paediatric (age 12 or under); the next theatre booking date and procedure; the number of images.

### 4.3 Actions on a card

| Action | What it does | Who |
| --- | --- | --- |
| Open full record | Shows every field, the theatre history, notes and images. | Doctors, administrator |
| Edit | Corrects admission details. Recorded in the audit trail. | Doctors, administrator |
| Theatre | Opens the theatre bookings for this patient (section 5). | Doctors, administrator |
| Photos & files | Uploads photos (category Pre-op or Wound/update) and documents, each with an optional note. | Doctors, administrator |
| Notes | Adds an inpatient note, free text, marked *Consultation* or *Progress*. **NEW** | Doctors, administrator |
| Tasks | Adds a task for the unit (for example repeat X-ray). **To decide**: the prototype’s task list is kept; fields to be listed by Peter. | Doctors, administrator |
| Transfer | Opens the transfer window (4.4). | Doctors, administrator |
| Discharge | Opens the discharge confirmation (4.5). | Doctors, administrator |
| Close case | For a death or another closure (4.6). | Doctors, administrator |

### 4.4 Transfer

- **To another ward** of the same hospital: choose the ward, confirm. The case moves to that ward’s *Admissions* group until a cubicle is assigned.
- **To another hospital**: choose from the hospitals the unit transfers out to, add an optional note (reason, handover), confirm. This closes the case with today as the transfer date. It appears under Transfers for that hospital.
- Both lists can be edited from the same window by an administrator.

### 4.5 Discharge

- A confirmation window states the case and today’s date.
- It also offers the optional *clinic follow-up booking* (section 7.1): the patient is booked into a clinic on the spot, so the booking appears in the clinic’s list.
- Confirming stamps the discharge date and moves the case to closed. Corrections later go through Edit.
- **Length of stay** = discharge time minus admission time. Each full 24 hours is one day, under 24 hours is 0 days, and the hours are also kept. For patients still in hospital it runs to now.

### 4.6 Close case (mortality or other closure)

| Field | Type | Rule |
| --- | --- | --- |
| Outcome | dropdown: Mortality, Other closure | Required. |
| Specify the other closure | text | Required when Other closure is chosen. Example: absconded, discharged against medical advice. |
| Required ICU during admission | checkbox | Optional. Counts in the monthly report. |
| Discharge or outcome summary | multi-line text | Optional. |

### 4.7 After discharge

A discharged or transferred-out patient who returns is not re-admitted. They are seen as a **follow-up** record: an optional note with an optional link to a clinic appointment (free text). Follow-up outcome fields (infection, return to theatre, complications) are optional and kept for the later study.

### 4.8 Tests

1. Admit a patient: the card is in Admissions, column *New admission*.
2. Create a theatre booking: the card moves to *Booked for theatre*. Mark it Done: it moves to *Post-op*.
3. Cancel the booking: the card returns to *New admission* and shows on the backlog list.
4. Drag to Cubicle B: it appears there and leaves Admissions.
5. Discharge with a clinic booking: the clinic list for that date shows the patient.
6. Transfer to Ward 2 from Chilli 1: the patient disappears from Chilli 1 and appears in Ward 2 Admissions.
7. Close case, Mortality with ICU ticked: counted under mortality (and ICU) in the monthly report.
8. As a doctor from another hospital: none of these patients can be seen or opened, even by typing the address.

## 5. Theatre and operations (including intra-operative images)

**Purpose.** Plan operations, record what was done, and feed the backlog, the board and the reports. An operation is one shared record type: the same record is used for ward patients and for patients operated at outreach.

### 5.1 Booking an operation

Opened from “Theatre” on a card. A patient can have several bookings over time.

| Field | Type | Rule | Status |
| --- | --- | --- | --- |
| Booked for (theatre date) | date | Required. May be a future date. | In prototype |
| Procedure | text | Required. | In prototype |
| Surgeon | text or doctor | Optional at booking; often confirmed at surgery. | In prototype |
| Consultant or supervisor present | text | Optional. | In prototype |
| Urgency | buttons: Emergency, Elective | Defaults to Emergency. | In prototype |
| Pre-op images | upload | Optional. | In prototype |

**Status** of a booking: Awaiting, Booked, Done, Cancelled, Postponed. Only Booked, Done and Cancelled are set from the buttons; Postponed is set when a booked operation is moved to a later date, keeping the original listing date.

### 5.2 Marking an operation Done

A confirmation window. A completed operation needs **only** a start time, a finish time and a lead surgeon. Everything else is optional, for every operation including outreach.

| Field | Type | Rule | Status |
| --- | --- | --- | --- |
| Start time | time | Required. The operation is counted in the month and after-hours rule of its start time. | In prototype |
| Finish time | time | Required. Must be after the start time. | In prototype |
| Lead surgeon | doctor, or Other with text | Required. Exactly one lead surgeon. Surgeons are doctors: system users are picked from the list; a surgeon who is not a user is entered through “Other” with the name typed. | One field in prototype; **lead + assistants NEW** |
| Assistants | multi-select of doctors, or Other with text | Optional. Any number. | **NEW** |
| Theatre or room | text | Optional. | In prototype |
| Patient in room (time) | time | Optional. | In prototype |
| Anaesthesia | dropdown: General, Spinal, Regional block, Local, Sedation | Optional. | In prototype |
| ASA grade | dropdown: I, II, III, IV, V | Optional. | In prototype |
| Antibiotic prophylaxis | dropdown: Not recorded, Given, Not given, Not applicable | Optional. | In prototype |
| Blood loss (ml) | number | Optional. | In prototype |
| C-arm used | checkbox | Optional. | In prototype |
| Intra-operative complication | text | Optional. Leave blank if none. | In prototype |
| Implant company | dropdown of companies, or “No implant used” | Optional. The administrator edits the company list. | In prototype |
| Which implant | text | Shown when a company is chosen. | In prototype |
| Intra-operative images | upload, several | Optional. See 5.4. | **NEW** |
| Custom theatre fields | as configured | Optional. A choice starting with “Other” asks for text. | In prototype |

**After-hours** is worked out automatically from the start time: a weekday between 16:00 and 08:00, or any time on a weekend or public holiday. The public holiday list is kept per hospital by the administrator. Nobody ticks it.

**Locking.** Once confirmed, the booking cannot be edited again. A mistake is corrected by an administrator with a reason, recorded in the audit trail. To repeat a procedure, create a new booking.

### 5.3 Cancelling an operation

| Field | Type | Rule |
| --- | --- | --- |
| Cancellation reason | dropdown | Required. Options: Time constraint; Emergency case took priority; Patient unavailable; Patient refused; Medical reason; No anaesthetic availability; Surgeon unavailable; Equipment unavailable; Theatre unavailable; Bed unavailable; No blood or products; Patient not adequately prepared; Other. |
| Specify the reason | text | Required when the reason is Other. |
| **Does the patient still need surgery?** | buttons: Yes, No | **NEW.** Required. **Yes**: the patient stays on the waiting list from the original listing date. **No**: the wait ends and a reason is required: Declined; Managed without surgery; Died; Transferred; Other (text required). |

### 5.4 Intra-operative images (NEW)

A doctor can attach images to a completed operation, either in the Done window or afterwards from the operation record.

| Rule | Detail |
| --- | --- |
| Allowed files | JPEG, PNG and HEIC photos. Fluoroscopy or X-ray screenshots as images. Not video in the first version. |
| Size | Reduced on upload to a sensible size (about 1600 px on the long side) so uploads work on poor connections. Maximum 10 files per operation (**To decide**). |
| Privacy | Location and device data (EXIF) removed on upload. The form warns: no faces, no name tags, no wristbands, no patient labels. Initials only. |
| Who sees them | Doctors and administrators of that hospital only. Never nurses. Never another hospital. |
| Each image | Has a type (Pre-op, Intra-op, Fluoroscopy, Post-op, Other with text), an optional note, who uploaded it, and when. |
| Delete or replace | Allowed for the uploader and the administrator. The audit trail keeps the fact, the person and the time. |
| Where they show | The operation record, the patient card (a thumbnail strip) and the full record. They are not printed on lists and not in the statistics. |
| Storage | Kept outside the database in private file storage, delivered only through signed, short-lived links. Region and cost to be decided. In the first demo phase, images are held in the browser only and labelled fictional. |

### 5.5 Theatre list screen

The Theatre tab lists all bookings by date, filterable by status and ward. Booked operations of today and the next days show first. A booking leaves the list when it is Done or Cancelled, and stays visible in the patient’s history.

### 5.6 Tests

1. Book an operation for tomorrow: the card moves to *Booked for theatre* and the booking is on the theatre list.
2. Mark Done with start, finish and a lead surgeon only: accepted. Leave out the lead surgeon: blocked.
3. Add two assistants, one of them typed under Other: both appear on the record.
4. Start at 17:30 on a Tuesday: shown as after-hours. Start at 10:00 on a Saturday: also after-hours. Start at 10:00 on a Tuesday: not.
5. Cancel with reason Other and empty text: blocked. Answer “No” to “still needs surgery”: a reason is required, and the patient leaves the backlog.
6. Upload an intra-op photo with location data: it is saved without it. A nurse cannot see or fetch it.
7. Edit a confirmed Done booking as a doctor: refused. As an administrator with a reason: allowed and logged.

## 6. Calls, referrals and expected arrivals

**Purpose.** Record what happens during the on-call duty: patients seen in casualty, referral discussions with other hospitals, and the patients expected to arrive. It feeds admissions, the call statistics and the handover.

### 6.1 The call (NEW model, from the 25 December decisions)

- A **call** is a standalone duty record that runs **08:00 to 08:00, every day including weekends**. Doctors on call join it. There is **one open call per hospital**, shared by all doctors on call.
- A doctor presses **Start call**. If the start was forgotten, the call is recorded as starting at 08:00 that day and the real button-press time is kept as well.
- **Ending.** Each doctor signs off from 08:00. The call closes when the last doctor signs off, or automatically at 10:00. An administrator can end or reopen a call and must give a reason. The outgoing team can still finish entries after 08:00, but nothing new starts on the old call (handover only).
- **Pending matters move on.** Expected arrivals not yet arrived, and operations still Booked or Postponed, carry over to the next call.
- A **new admission can be made from the ward dashboard at any time**, whether or not the doctor is on call. If a call is open, the admission links to it.
- The call holds activity records by ID and time. It does not own the patients.
- Call type is worked out from the date: Weekday call, Weekend call or Public holiday call.

### 6.2 Adding an entry to a call

Two kinds of entry, chosen first:

- **Patient seen** (in casualty).
- **Referral discussion** (a phone discussion with another hospital).

| Field | Type | Rule | Status |
| --- | --- | --- | --- |
| Kind | buttons: Seen, Discussion | Required. | In prototype |
| Initials | text | Required. | In prototype |
| Sex, age | buttons, number | Required for the paediatric and sex statistics. | In prototype |
| Source | dropdown | Hospital from the transfer-in list, or casualty. | In prototype |
| Diagnosis | the diagnosis block (section 3) | Required. | In prototype |
| Receiving doctor | doctor | Required. Defaults to the signed-in doctor. | **NEW** |
| Time | time | Defaults to now. | In prototype |
| Outcome (patient seen) | dropdown: Admit to ward; Discharge from casualty; Refer or transfer out; Died; Left before being seen | Required. | In prototype |
| Advice (discussion) | dropdown: Managed at referring hospital; Transfer accepted; Send to clinic; Transfer declined | Required. | In prototype |
| Taken to theatre on admission, and procedure | checkbox, text | When the outcome is Admit. | In prototype |
| Clinic booking | optional | When the outcome or advice is clinic. | In prototype |
| Custom call fields | as configured | Optional. | In prototype |

**What each outcome does**

- *Admit to ward* opens the admission form pre-filled (section 2). The entry links to the ward case.
- *Transfer accepted* creates an **expected arrival**.
- *Send to clinic* creates a clinic booking.
- *Died* and *Left before being seen* only count in statistics.

### 6.3 Expected arrivals

A list of patients whose transfer was accepted and who have not yet arrived or been dismissed. It is built by looking up the call entries, never by copying them. Each row has **Patient arrived** (opens the admission form pre-filled, links back to the originating call) and **Dismiss** (needs a reason). An expected arrival from an earlier call stays visible on the next call until resolved.

### 6.4 Referrals

The referral sources (Sabie, Matikwana, Tonga) are the transfer-in hospitals. An administrator can add or rename them. Referrals counts by source appear in the call statistics, the clinic statistics (peripheral referrals) and the outreach site list.

### 6.5 Legacy totals

Historical months before the system started can be entered as monthly totals (marked legacy). They appear in reports but have no patient rows.

### 6.6 Tests

1. Start a call. Add a patient seen with outcome “Admit to ward”: the admission form opens pre-filled and, once saved, the entry shows the ward case.
2. Add a discussion with advice “Transfer accepted”: the patient appears under Expected arrivals.
3. Press Patient arrived: the admission form opens pre-filled, and the entry leaves the expected list.
4. End the call as the only doctor: it closes. With two doctors on call, it stays open until the second signs off.
5. Leave a call open overnight: it closes at 10:00 by itself, and the expected arrival is still visible on the new call.
6. As an administrator end a call and reopen it: both need a reason and are in the audit trail.
7. Admit a patient from the ward dashboard with no call open: allowed, with no call link.
8. As a nurse: the Calls tab is not available.

## 7. Clinic (OPD), outreach, backlog list and printable forms

### 7.1 Clinic bookings

**Purpose.** Plan and run the outpatient clinics. Doctors and nurses both use it.

- Clinics are configured by an administrator: name, weekday(s) and capacity. At Themba: Tuesday clinic (80) and Friday clinic (60). They repeat weekly. One-off dates are **To decide**.
- A booking comes from a discharge, a call entry (“Send to clinic”) or directly in the clinic screen.

| Field | Type | Rule | Status |
| --- | --- | --- | --- |
| Clinic and date | dropdown, date | Required. The date must fall on a weekday of that clinic. | In prototype |
| Patient | initials, file number, sex, age | A nurse can add a **new** clinic patient here, with minimal details only. A doctor can pick an admitted or discharged patient. | In prototype |
| Reason | dropdown: Post-op review; Plaster change or removal; Wound check; New referral; Other (text required) | Required. | In prototype |
| Order number | automatic | The place in the day’s list. | In prototype |
| Overbooked | automatic | Shown when the day’s capacity is exceeded; a reason is required to book beyond capacity. | In prototype |
| Status | buttons | Booked, Seen, No-show, Cancelled. | In prototype |

- **No-show rate** = no-shows divided by patients booked for the clinic day. A booking cancelled **before** the day is removed from the list and does not count. A same-day cancellation stays in the count.
- Nurses can view the clinic lists and statistics, and export them. They cannot open admitted patients.

### 7.2 Daily clinic figures (typed in)

After each clinic, a nurse or doctor types the day’s figures. They are not calculated from bookings.

| Field | Rule |
| --- | --- |
| Clinic date | Required. |
| Total patients seen | Required. Must equal follow-up plus new. Must also equal adult male plus adult female plus paediatric. |
| Follow-up, New cases | Required. |
| Male, Female (adults) | Required. |
| Paediatric under 6, Paediatric over 6 | Required. Paediatric means 12 and under. |
| Peripheral referrals | One number per source (Sabie, Matikwana, Tonga). |

If the figures do not reconcile, the form says which rule fails and does not save.

### 7.3 Outreach

**Purpose.** Record a visit to a peripheral hospital: the patients seen, the plan for each, and the patients operated there. The sites are the hospitals that transfer patients to us.

1. **Start outreach** (button): choose the site from the transfer-in hospital list, the date and the team. This opens the outreach page for that visit.
2. **Add patient seen**: initials, file number (optional), sex, age, injury date, diagnosis block, open fracture, and a plan.
3. **Add operated patient**: the same fields, with the operated date. Appears in the *Operated at outreach* section.
4. **Plan** (dropdown): Transfer to Themba; Operate at next outreach; Operated at outreach; Manage at site or follow up; Refer to clinic; Other (text required).
5. **Proposed date of transfer**: optional. Printed as “-” when blank.
6. **End outreach** closes the visit; **Reopen outreach** allows corrections. Nothing is lost when a visit is ended.

Operations at outreach use the same operation record as theatre (section 5): lead surgeon, start time and finish time are enough. Offline entry at outreach sites is **To decide**.

### 7.4 Backlog list

**Purpose.** The printed and on-screen list of every ward patient and the reason each is still in hospital, replacing the paper “orthopaedic backlog” form.

- Grouped by ward and cubicle. Each row shows: number, initials, file number, age, sex, diagnosis, date admitted, days in hospital, and the column *Operation done or not / why still in hospital*.
- That column says one of: awaiting operation (with the reason); booked for theatre (with the date); operated (post-op recovery); cancelled (with the reason); or no operation planned.
- Filter by ward, and “awaiting operation only”. Export to PDF (portrait or landscape) and Excel. Initials only, with a blank name column for hand-writing.
- Nurses can export it, but cannot open the underlying patients.

### 7.5 Printable forms and exports

| Form | Contents | Formats |
| --- | --- | --- |
| Orthopaedic backlog list | As in 7.4 | PDF, Excel |
| Outreach list | Sections *Seen* and *Operated*, columns: No., Initials, File number, Age, Sex, Date of injury, Diagnosis, Plan, Proposed date of transfer | PDF, Excel |
| Monthly report | See section 8 | Excel, PowerPoint, PDF |
| On-call form | **To decide**: needs the paper form photo | PDF |

The paper forms are in the reference folder as photographs. The printed columns must follow them.

### 7.6 Tests

1. Book a patient into Tuesday clinic on a Wednesday: refused. On a Tuesday: accepted with an order number.
2. Book the 81st patient on Tuesday: needs an overbooking reason.
3. Type clinic figures where the total is 40 but follow-up plus new is 38: refused with the reason.
4. Cancel a booking the day before: the no-show rate does not change. Cancel it on the day: it still counts.
5. Start outreach for a site, add a patient seen with plan “Other” and empty text: blocked. Leave the transfer date blank: the printed list shows “-”.
6. End outreach, then reopen: the patients are still there.
7. Print the backlog list for Ward 2: patients are grouped by cubicle and show initials only.
8. As a nurse: export the backlog list and the clinic report. The ward board is not available.

## 8. Stock, reports and statistics, users and roles, hospital isolation

### 8.1 Stock

**Purpose.** Keep a running balance of consumables by location. Used by doctors and nurses.

- **Locations** (editable): Ward 02 store, Theatre store, Clinic store.
- **Categories**: Plaster / casting; Dressings; Sutures; Theatre disposables; Clinic consumables; Equipment; Other (text required).
- **Items** have a name, category, unit and a re-order level. Low stock is highlighted.
- **Movements** (each is a ledger line with date, person, quantity and a note): Received; Issued or used; Wastage or expired; Transferred out; Transferred in; Stock-take adjustment.
- **Rules**: a balance can never go below zero; a movement that would do so is refused. A stock-take difference is not applied until an **administrator approves** it. How often stock is counted and by whom is decided after February.
- Nurses and doctors can record movements. Only an administrator approves stock-take differences and edits items and locations.

### 8.2 Reports and statistics

**Principle.** Reports are produced automatically from the data entered. Nothing in a report is typed in by hand, except the daily clinic figures and the written commentary.

**Monthly report** (Excel, PowerPoint, PDF), following the department’s real August deck:

| Section | Contents |
| --- | --- |
| Clinic (Tuesday and Friday) | Total, follow-up, new, male, female, paediatric under 6 and over 6, peripheral referrals by site. The reconciliation rules in 7.2 hold. |
| Theatre | Total booked, cancelled (with reasons), emergency, male and female, by ward, after-hours operations. |
| Ward 2 | Admissions, discharges, transfers between wards and into and out of hospital by site, emergency theatre, operations done, cancelled, awaiting, ICU, mortality, each by sex. |
| Chilli 1 | Admissions, male and female, under 6 and over 6, transfers, and the diagnosis groups from 3.3. |
| Calls | Patients seen, discussed, admitted, discharged, referred out, died, left before being seen, by call type. |
| Outreach (NEW) | Visits, patients seen, patients operated, plans, by site. |
| Fractures by operation (NEW) | For each fracture type, the percentage operated and which operations, cohorted by **admission month**, with an “as at” date. |
| Challenges and quality improvement | Written commentary **per section** (each section has its own key). |

**Counting rules**

- Operations are counted in the month of their **actual start**.
- Length of stay: from admission time; every full 24 hours is one day; under 24 hours is 0 days; hours also kept.
- **Total patient-days** is the sum of each patient’s stay. Ward averages are not added together.
- **Cancellation rate** = cancelled (including postponed) divided by total booked.
- **No-show rate** = no-shows divided by patients booked for the clinic day (see 7.1).
- Paediatric = 12 and under.
- Surgeon activity (operations per surgeon) is visible only to that surgeon and the administrator, and each can download their own.

**Other screens**: an on-screen period summary; a data-quality list of admissions missing key fields (so gaps are fixed before the report is run).

### 8.3 Users, roles and what each can do

Staff register themselves; an administrator approves them and sets their role and hospital. One account per person. The review queue and the doctor grades are already in the repository.

| Area | Doctor | Administrator | Nurse | Oversight (later) |
| --- | --- | --- | --- | --- |
| Ward board, patient cards, images, tasks | Yes | Yes | **No** | Statistics only |
| New admission, edit, transfer, discharge | Yes | Yes | **No** | No |
| Theatre bookings and operations | Yes | Yes | **No** | Statistics only |
| Calls, referrals, expected arrivals | Yes | Yes | **No** | Statistics only |
| Outreach | Yes | Yes | **No** | Statistics only |
| Clinic lists and bookings | Yes | Yes | Yes (new clinic patient with minimal details only) | Statistics only |
| Clinic and stock reports (view, export) | Yes | Yes | Yes | Yes |
| Backlog list export | Yes | Yes | Yes (export only) | No |
| Stock movements | Yes | Yes | Yes | No |
| Approve stock-take differences | No | Yes | No | No |
| Surgeon activity | Own only | All | No | No |
| Configure wards, cubicles, hospitals, clinics, custom fields, public holidays, implant companies | No | Yes | No | No |
| Approve users, set roles | No | Yes | No | No |
| End or reopen a call, correct a locked operation | No | Yes (with a reason) | No | No |

An administrator is a doctor with extra rights. The oversight role is designed for but not built in the first version.

### 8.4 Hospital isolation

- Every record belongs to one hospital. A user sees only the hospitals where their membership is approved. A hospital named in an address or request never grants access by itself; the server checks the membership every time.
- Responses for other hospitals look as if the record does not exist.
- Within a hospital, doctors see all wards and all patients of that hospital: the whole unit shares every patient. Whether any doctor should be limited to certain wards is **To decide**.
- The protection is applied in the backend, and, as a second layer, in the database (row-level security), so a coding mistake cannot expose another hospital’s data.
- Every significant action (create, edit, transfer, discharge, close, image upload and delete, role change, call end or reopen) is written to an audit log that cannot be edited: who, when, what.

### 8.5 Tests

1. Log in as a doctor of Hospital A and request a patient of Hospital B by number: it behaves as not found.
2. Log in as a nurse and open the ward board address directly: refused, not only hidden.
3. Record a stock issue that would take the balance below zero: refused.
4. Enter a stock-take difference as a nurse: it waits for administrator approval and does not change the balance.
5. Run the monthly report for a month with known fictional data: every number matches the hand count in the test sheet.
6. A surgeon opens surgeon activity: sees only their own operations. The administrator sees all.

## 9. How the screens stay in step, and decisions still open

### 9.1 Cross-screen synchronisation

Data is entered once and appears everywhere it is needed. Claude Code must confirm each row against the prototype’s code and test it.

| When this happens | These update automatically |
| --- | --- |
| A patient is admitted | Ward board (Admissions group); backlog list; ward and unit admission counts; patient-days; call entry shows the linked ward case |
| “Taken to theatre on admission” is ticked | A theatre booking is created; the card moves to *Booked for theatre*; theatre list |
| “Awaiting an operation” is ticked | Backlog list; waiting-time figures; Awaiting badge |
| A theatre booking is created | Board column; theatre list; backlog reason (“booked for theatre”) |
| An operation is marked Done | Board column *Post-op*; patient leaves the backlog; operation counts by start month; after-hours count; fracture-by-operation table; surgeon activity; implant usage |
| An operation is cancelled | Board column returns; backlog shows the cancel reason (or the patient leaves it if they no longer need surgery); cancellation rate |
| A patient is moved to another cubicle or ward | Board; backlog grouping; ward counts; transfer counts |
| A patient is discharged | Length of stay; discharge counts; clinic booking if one was made; patient-days stop |
| A patient is transferred out | Case closes; transfer counts by hospital; patient-days stop |
| A case is closed (death or other) | Mortality and ICU counts; length of stay |
| A call entry has the outcome Admit | Admission form pre-filled; call statistics; ward case linked |
| A call discussion is “Transfer accepted” | Expected arrivals; referral counts by source |
| “Patient arrived” is pressed | Admission form pre-filled; the entry leaves the expected list |
| A call ends | Pending arrivals and unfinished operations carry to the next call |
| A clinic booking is made, seen or marked no-show | Clinic list; no-show rate; clinic statistics |
| Daily clinic figures are typed | Monthly clinic section; reconciliation checks |
| An outreach patient is added or operated | Outreach list and statistics; operations by start month; “Transfer to Themba” plans appear as expected arrivals |
| A stock movement is recorded | Balance; low-stock highlight; stock report |
| A diagnosis is entered or changed | Diagnosis label; report group (3.3); fracture counts by bone and level; AO/OTA classification record |
| Any change | Audit log |

### 9.2 Decisions still open

| # | Decision | Needed before | Proposed |
| --- | --- | --- | --- |
| 1 | Does Orthopaedics count a patient as admitted while another department is the primary discipline, or only from when Orthopaedics takes over? | Admission screen | Count from when Orthopaedics takes over; record the earlier period as “referred, not yet ours” |
| 2 | Is age required on the admission form? | Admission screen | Yes, because the paediatric split depends on it |
| 3 | Supracondylar: derive from distal humerus under 13, or a separate choice? | Reports | Derive, with a manual override |
| 4 | Exact AO/OTA option lists per bone, to be confirmed by a surgeon | AO/OTA block | Free-text code with a pattern check until confirmed |
| 5 | Bed numbers, or cubicle level only | Ward board | Cubicle level |
| 6 | Should any doctor be limited to certain wards? | Roles | No: every doctor sees all patients of their hospital |
| 7 | Intra-operative images: file limit, storage place and region, video | Theatre | 10 images, private storage, South African region if available, no video |
| 8 | Hosting region, sign-in method, how the call screen updates live, how the 10:00 auto-close runs | Backend | To be settled with Ben |
| 9 | Offline entry at outreach sites | Outreach | Not for February; plan for later |
| 10 | The on-call form layout (photo needed) | Printed forms | Peter to send the photo |
| 11 | One-off clinic dates (not only weekly) | Clinic | Add later |
| 12 | Task list fields on the patient card | Ward board | Peter to list |
| 13 | Ward names and spelling (Ward 2, Chilli 1) | Setup | Confirm |

### 9.3 Where the sources are

- The prototype (`ward_dashboard_v3.jsx`) is the visual and behavioural standard.
- The decisions are in the two decisions documents and in `PROJECT_LEDGER.md`.
- Ben’s requirements v0.1 and v0.3 and the ERD are in the reference folder.
- This document should be added to the repository as `docs/handoff/SCREEN_SPEC.md` and kept up to date.
