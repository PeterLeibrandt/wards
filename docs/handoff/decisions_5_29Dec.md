# Decisions 5: statuses, warnings and clinical detail

29 December 2026. Given by Peter after reading the [specification check](../plan/16_spec_check.md). **This is the newest document and wins over all others.** Points not mentioned here were agreed as suggested. Peter agreed to every line marked **Suggested** later the same day, with the additions at the end.

## What the app is for

It is first a clinical tool for doctors: to admit patients, hand over and follow their surgical care. It also collects the data to study patients and make decisions for the population. Medical and surgical details come first. Identifiers help to find the file later.

## Admission form order

Quick to fill in, with everything visible. Nothing clinical is hidden in a closed section.

1. **Short identifiers:** initials, name and surname, sex, age, X-ray number, file number.
   - Age must be entered unless it is unknown. **Suggested:** an "Age unknown" tick, counted separately in reports.
   - X-ray number, or "No X-ray". The file number is optional, and the card shows when it is missing.
   - Name and surname are available in the demo with invented data. They follow the same setting as the other identity fields and are hidden for the first real use until approved.
2. **Injury:** date, mechanism, where it happened, bone and exact part, open or closed, and the other fracture details. **Suggested:** "where it happened" is recorded both as the place on the bone and the place of the accident, such as home, road, work or sport.
3. **Health background:** HIV status, diabetes, other illnesses, smoking, blood thinners. These are needed at handover. **Suggested:** HIV status shows to doctors on the card and handover screen, but not on printed lists or general exports.
4. **Plan:** reason for admission, awaiting operation, first treatment, notes and images.

AO/OTA stays optional, chosen by the doctor, and the 2018 codes are accepted.

## Warnings before a decision

- **Final decisions** show: "This is final. You will not be able to edit it afterwards. Please check." The details are listed, with **Go back** and **Confirm**.
- **Other important decisions** ask: "Are you sure everything is correct?" They show the patient and what will change, for example "J.J. from Ward 2 to Chilli 1".

| Final | Important |
| --- | --- |
| Operation done | Admit |
| Discharge | Transfer to another ward |
| Transfer to another hospital | Mark as awaiting, or stop awaiting |
| Death or other closure | Book or cancel an operation |
| Close a call, end an outreach visit, make a report final | Accept or dismiss an expected arrival |

**Suggested:** moving a patient between cubicles has an **Undo** button instead. If a warning appears for every small action, people stop reading it.

## Completed operations

A doctor cannot edit a completed operation. A super user can correct a mistake with a reason, until discharge. **Suggested:** the operation form can be saved unfinished, so the team can collect implant and other details before pressing **Operation done**. Images and post-operative notes can still be added, because they do not change the record.

## Patient status

A cancelled patient is still admitted, stays in the same ward and cubicle, and never returns to "New admission". That column is renamed **Under care**.

| Status | Meaning |
| --- | --- |
| Under care | Admitted, no operation planned |
| Awaiting operation | The team decided to operate, not booked yet. Usually set on the ward round |
| Booked for theatre | Has a theatre date |
| Post-op | Operation done |

| Change | What is recorded |
| --- | --- |
| Under care to Awaiting | Planned procedure, date the wait started, reason not yet operated |
| Awaiting to Booked | Date, procedure, urgency |
| Under care straight to Booked | For emergencies. The wait starts at booking |
| Booked to Awaiting (**cancelled**) | Reason needed. The card shows "Cancelled once", "Cancelled twice" and so on. The original waiting date is kept |
| Booked to Post-op | Operation done, final |
| Awaiting to Under care (**stop awaiting**) | Reason and new plan needed |
| Post-op to Awaiting | **Suggested:** for a further operation, such as an external fixator changed to a nail. A new wait starts |

Every change appears on the card's activity list with who, when and why.

**Reasons to stop awaiting (suggested list):** changed to conservative management; patient refused surgery; not fit for surgery; surgery no longer needed; taken over by another department; other (text needed).

**Leaving hospital while awaiting or booked:** the reason is needed too, and any booking is cancelled with it. Suggested list: transferred out for the operation; transferred out for another reason; sent home to return for the operation; changed to conservative management; refused hospital treatment; left without permission; died before the operation; other (text needed). Reports count each reason.

**Suggested:** a patient sent home to return for the operation stays on the backlog list under **Waiting at home**, and the waiting time continues. On return, a new card is linked to the old one.

## Other points

- Operations can start and end at any time, including across midnight.
- Tasks are typed by hand: task, patient, person, due date, done or dropped, and who marked it.

## Added when Peter approved the plan

**Mechanism of injury** offers the common ones first, so a motor vehicle accident is always clear:

- Motor vehicle accident: driver, passenger, pedestrian, motorcycle, bicycle
- Gunshot wound, stab wound, other assault
- Fall from standing, fall from a height
- Sport, crush or machinery, direct blow, animal bite
- No clear injury (possible pathological fracture), unknown, other (text needed)

**Two separate questions,** never sharing a label: "Bone and part of the bone" under the diagnosis, and "Place of accident" (road, home, work, school, sports field, public place, other, unknown) beside the mechanism.

**Moving between cubicles** is quick, with no warning. On a touch screen the card is picked up after a hold of about 0.3 seconds, so scrolling does not move it. A mouse can drag at once. A move with the button offers Undo.

**Super users.** The person who creates a hospital is its first super user. A super user can make another approved doctor a super user, and can remove that right. A hospital always keeps at least one. Each change has a warning and is in the history.

**Operation done** is pressed as soon as the operation is finished, with all the details. A booked operation whose time has passed is marked "Details needed" on the card and the Theatre tab. Peter sets the time limit in the staff procedure.
