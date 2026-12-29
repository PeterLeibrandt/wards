# Reply to Functional Requirements v0.1: product owner decisions

Themba Hospital Orthopaedics · Dec 24, 2026

**Status: decisions agreed with the doctor. Requirement IDs refer to Ben’s v0.1.**

# 1. Summary

v0.1 matches how we work. The items below add to it, change it, or answer its open decisions. Items marked *to confirm* were proposed but not yet decided.

# 2. Changes and additions to requirements

## Admissions and closure (FR-010, FR-017, FR-059)

- Record the **arrival time** as well as the injury date, so days from injury to admission can be calculated.
- Record the **receiving or admitting doctor** on each admission.
- At closure, record whether the patient **needed ICU** during the admission.
- A card with initials only is allowed, flagged as missing an identifier. File number and X-ray number are separate and neither is required (D-01).

## Theatre (FR-023 to FR-029)

- A completed operation requires only: **start time, finish time and a lead surgeon**. This applies to every operation, including those done at outreach.
- Each operation has **one lead surgeon and any number of assistants**. All are doctors.
- Doctors who are system users are linked, so the operation counts toward their own activity. Anyone else is entered by name through “Other”, and the text is required.
- The finish time may fall on the next calendar day.
- Optional details: procedure(s), anaesthesia type, ASA grade, antibiotic prophylaxis, C-arm use, blood loss, theatre room, consultant, and the implant supplier fields from the prototype.
- **Procedures come from a list**, with “Other” plus required text. An operation may have **more than one procedure**.
- Each operation is **linked to the injury or injuries it treats**, so fracture type can be compared with the operation done.
- **Cancellation:** when a booking is cancelled, the system asks whether the patient still needs surgery.
  - If yes: the patient stays on the waiting list with the original waiting start date, and is rebooked later.
  - If no: the doctor selects a reason (patient declined, managed without surgery, died, transferred, other with text) and the waiting period ends.

## Calls (FR-030 to FR-036)

- One open call per hospital. Every doctor on call that day joins the same call and sees the same live screen from their own device.
- Each patient entry records the **receiving doctor**. An expected arrival links back to the call that created it.
- Each call runs **08:00 to 08:00**, including weekends and holidays. Each day is a separate call.
- Each doctor **signs off from 08:00** on the next day. The call closes when the last doctor has signed off. It **ends automatically at 10:00 at the latest**. An administrator can also end or reopen it, with a recorded reason.
- After 08:00, new patients go to the new call. The old call stays open only so the outgoing team can finish entries and hand over.
- A call ends only when the doctors end it. Leaving the call page never ends it. The Calls tab returns a doctor on call to the open call.
- **Expected arrivals** appear automatically on the call page of the next call, and on the dashboard of the doctors on call.
- No import of summary-only historical call totals. Totals are calculated from detailed entries (D-07).

## Clinics (FR-038)

- A doctor can book the follow-up clinic during the discharge step. The booking is linked to that admission.

## Outreach (FR-043 to FR-048)

- Outreach sites are the same list as the transfer-in hospitals. There is one list, not two.
- The proposed transfer date is optional. It prints as “-” when blank.
- An operation done at outreach follows the theatre rule above: start time, finish time and lead surgeon.
- The outreach list distinguishes patients seen from patients operated on.

## Reports (FR-053 to FR-061)

- **Backlog list:** all current ward patients, grouped by ward and cubicle, with the reason each is still in hospital. Printed lists use initials, with a blank name column for handwriting (D-06).
- **Length of stay:** report an average per ward, an average across all patients in the unit, and a unit total made by adding up the ward averages.
- **Patient-level downloads:** for any date or period, an Excel file with separate sheets for patients seen, patients admitted and hospital discussions, with one sheet per call or day. Totals must reconcile to these rows.
- **Monthly operational report:** in addition to the M&M report, a one-month report covering calls, admissions, wards, theatre, clinic, stock and data quality. It exports to Excel, PowerPoint and PDF, built from the same records as the other reports.
- **Fracture type against operation:** a table of each fracture type (bone, segment, open or closed). It shows how many were operated, how many are waiting, how many were managed without surgery and how many died or were transferred before surgery. Within the operated group, it breaks down which operations were done.

## Surgeon activity (new requirement)

- Each surgeon’s operations (as lead or assistant) are visible only to that surgeon and the administrator.
- The surgeon can view and download their own activity separately. The administrator can do the same for any surgeon.

## Public holiday calendar (new requirement)

- An administrator keeps a per-hospital list of public holidays. It is pre-filled with South African public holidays and is used for the after-hours rule.

# 3. Changes to the reporting definitions (section 8)

| Measure | Rule |
| --- | --- |
| After-hours surgery | An operation whose **start time** is from 16:00 to 08:00 on weekdays. On weekends and public holidays, all day. Replaces the 07:30 and 16:00 rule. |
| Month attribution | Admissions are counted by admission date. Operations are counted by the month of the actual start time. Calls are counted by start date. |
| Fracture by operation table | Grouped by the patient’s admission month. A patient admitted in October and operated in November appears under October, and the operation counts in November’s theatre totals. The table carries an “as at” date, because earlier months can change as operations are done. |
| Waiting for surgery | From the listing date until the operation starts, or the report date if still waiting. A cancellation does not reset the wait. The wait also ends if the patient declines, is managed without surgery, dies or is transferred. |
| Length of stay | From the admission time to the discharge time, or to the report time if still admitted. Every full 24 hours counts as one day. A stay under 24 hours counts as 0 days. The stay in hours is always kept as well. A patient operated in a later month than admission has one continuous stay. |

# 4. Answers to open decisions

| Decision | Answer |
| --- | --- |
| D-01 | Temporary card with initials only is allowed and flagged. File number and X-ray number are separate fields and neither is required. |
| D-05 | One open call per hospital, shared by everyone on call. Arrivals attach to the call that created the referral. Administrators can reopen a closed call or outreach visit, with a recorded reason. |
| D-06 | Print initials, with a blank name column for handwriting. |
| D-07 | Start with detailed entries only. Totals are calculated. Patient cards show what happened and when. |
| D-10 | The design must capture structured data so a later study export is possible. No cross-hospital access by default. The research export is not part of February. |
| D-14 | Every operational module must be testable at the February show-and-tell. Attendees and date still to confirm with Ben. |

**Further answers**

- **D-02, nurse access:** nurses work only with clinic and stock. They do not see the ward board, patient cards, X-rays, wound photos, ward tasks, theatre lists, call details or outreach records. This replaces the read-only ward board and history rule in v0.1 sections 2 and 9, and in FR-003.
- **D-03, follow-up notes:** a note may be linked to a clinic appointment but does not have to be. Dated free text, no template. Several notes per patient.
- **D-08, custom fields:** the administrator can configure custom admission and theatre fields and custom option lists, as in the prototype.
- **D-11, stock:** a balance may not go negative, so an issue larger than the balance is refused. A stocktake difference waits for administrator approval before it posts.

* **D-04, daily clinic figures:** staff type in the daily clinic figures each day (totals, new cases, follow-ups, adult male and female, paediatric age groups, referral sources). They are not calculated from bookings. The clinic booking list and attendance status are kept separately.
* **D-09, note types:** inpatient notes are free text, recorded as either a consultation note or a progress note. The follow-up note is a separate type. It can be added only to a card after discharge or transfer out.
* **D-12, cancellation rate:** operations cancelled (including postponed) divided by total operations booked.
* **D-12, no-show rate:** patients marked no-show divided by total patients booked for the clinic day. A booking cancelled before the clinic day is removed from that day’s list and does not count. A booking cancelled only on the day stays on the list.
* **D-13, nurse reports:** nurses can view and export the clinic reports and the stock reports. They can also export the backlog list, though they cannot see the ward board.

# 5. Confirmed optional fields and pending items

- Optional AO/OTA classification field on fracture diagnoses (confirmed).
- Optional structured outcome fields on follow-up notes: infection, return to theatre, complications (confirmed). The free-text note stays.
- A study data dictionary: not available yet. Once it is, each field will be compared against our inputs.

# 6. Still open for discussion

The February attendees and date, and the mandatory fields and layouts of each report.
