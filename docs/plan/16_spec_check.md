# Screen specification compared with our decisions

29 December 2026. [SCREEN_SPEC.md](../handoff/SCREEN_SPEC.md) gives the detail for every form. The Word and text versions have identical wording. Most of it agrees with the plan. This page lists only the differences.

**Order when documents disagree:** [decisions_5](../handoff/decisions_5_29Dec.md), this page, decisions_4, decisions_3, the screen specification, decisions_2, decisions_1, the prototype. Peter answered part 2 on 29 December: agreed, except where a line says **Changed**.

## 1. Peter already answered these differently, so the later answer stays

| Specification | What we build |
| --- | --- |
| 1, 3.1: no names anywhere | Identity fields are open in the demo with invented data, and hidden for real use. |
| 2.2, 9.2: count from takeover, or while another department is primary? | The patient is ours, counted from when Orthopaedics accepts. |
| 2.6, 4.5: correct a discharged card through Edit | Locked for everyone after discharge. Notes and images only. |
| 4.1, 5.1, 6.1, 8.2: "Postponed" | Removed. Done, cancelled or awaiting. |
| 4.1, 8.3: only administrators set up wards and cubicles; Ward 2 and Chilli 1 | All doctors can. Ward 1 to 12, Chilli 1 to 4, ICU, NICU. |
| 5.4: only the uploader and administrator replace or delete an image | Any doctor of that department in that hospital, with a reason. |
| 5.4: images are never printed | They can be ticked for a patient's case report. Never on lists or in statistics. |
| 6.1: an administrator can end a call | Only the team before 10:00. The super user completes it after the automatic close. |
| 6.5: typed totals for old months | Left out (decisions_1). |
| 7.4, 8.3: nurses export the backlog list | They cannot. |
| 7.5: photo of the on-call form | Not needed. One row per patient, using the admission details. |
| 8.1, 8.3: only administrators edit stock items | Doctors manage their own stock lists (decisions_2). Approving a stocktake stays with the administrator. |
| 9.1: outreach transfers become expected arrivals automatically | They go on the outreach backlog until the doctor on call accepts them. |
| 9.2: no offline entry | An unfinished outreach form is kept on the device and sent later. Nothing more. |
| 9.2: South African hosting now | Free hosting abroad for the demo, then a local server before real patients. |

## 2. New differences: what I suggest

| No. | Specification | Suggestion | Why |
| --- | --- | --- | --- |
| 1 | 2: more fields are needed to save than the five we agreed | Follow the specification. Needed: initials, sex, age, ward, X-ray number or "No X-ray", admission date and time, source, received from, admitting doctor, reason for admission, current location. Ward, date, time and doctor are filled in already. | The arrival time becomes optional. Length of stay runs from the admission time. |
| 2 | 2.1, 3.2: sex starts as Male, level as Proximal | Start both empty | If someone forgets to choose, the study data would be wrong and nobody would notice. |
| 3 | 4.7: a returning patient is not admitted again | Clinic visits are follow-up notes, as written. If the patient truly needs a bed again, make a **new card linked to the old one**. | The old card is locked, so a second stay would have nowhere to go. |
| 4 | 5.2: a completed operation cannot be edited by a doctor | **Changed:** fully locked for doctors once confirmed done, after a warning. | Details are collected before confirming. |
| 5 | 4.1: a cancelled operation returns the card to New admission | **Changed:** the patient stays in the ward and goes back to Awaiting operation. Stopping the wait is a separate step with a reason. | The patient is still admitted and still waiting. |
| 6 | 3.4: AO/OTA code must be two digits, a letter and a number | Accept the 2018 codes too, such as 2R3 for the distal radius. Offer it for every bone. Doctor-chosen, never compulsory. | The strict rule would refuse correct modern codes. |
| 7 | 5.5: a Theatre tab | Add it. It lists bookings by date, status and ward. | The prototype has no such tab, although the specification describes one. |
| 8 | 4.3: "keep the prototype's task list" | Build a small list: task, patient, person, due date, done or dropped, and who marked it. | The prototype has no task list. This follows FR-019 in Ben's requirements. |
| 9 | 2: under a minute, not a full clinical assessment | Needed fields first. Other injury details below. **Changed:** health background, such as HIV and smoking, is visible on the main form. | It is needed at handover. |
| 10 | 2.6: refuse a second open admission | Refuse when a file or X-ray number and the initials match. Only warn when initials, sex and age match. | Different patients can share initials. |
| 11 | 5.2: finish must be after start | Allow a finish on the next day | Operations can pass midnight (decisions_1). |

## 3. Taken from the specification

- Five admission sources, reason for admission, and current location.
- "Not classifiable" for AO/OTA, with the doctor, time and X-ray stored separately.
- Images at most 1600 pixels, 10 per operation, HEIC allowed where it can be converted, no video.
- A reason when an expected arrival is dismissed.
- Follow-up outcomes: infection, return to theatre, complications.
- Report groups: supracondylar is worked out from a distal humerus fracture at 12 or younger, and a doctor can change it. Ankle means malleolar only. Clavicle, hand, foot, pelvis and spine count as Other. This answers the three questions on the diagnosis list.
- All the tests written in the specification, changed only where parts 1 and 2 differ.

Kept for later: individual bed numbers, one-off clinic dates, limiting doctors to certain wards, and the image-learning model.
