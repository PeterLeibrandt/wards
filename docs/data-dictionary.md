# Data dictionary: first draft

What the app stores, in plain language. The fictional files in `frontend/src/data/mock/` already have this shape. The database is built from this page in step 5.1. It is updated in every step.

## Rules for every table

- Every record belongs to **one hospital and one department**. Hospitals, departments and staff are the only exceptions.
- A record can only link to records of the same hospital.
- Every record has its own ID, which means nothing and is never shown as a file number.
- Dates and times are South African (UTC+2). An operation may end on the next day.
- "Other" always has its own text. A blank answer is stored as blank and shown as "Not recorded".
- Totals, length of stay and paediatric (12 or younger) are calculated, never stored.
- Every change is kept in the history: who, when, what and why.

## Hospital and staff

| Table | One record is | Main contents |
| --- | --- | --- |
| hospitals | A hospital using the app | Name, province |
| departments | A department in a hospital | Name. Orthopaedics only, for now |
| transferHospitals | A hospital we receive from or send to | Name, transfers in, transfers out. Transfer-in hospitals are also the outreach sites |
| staff | A person who signs in | Name. Email and password are added in step 5.2 |
| memberships | One person's access to one hospital | Role, super user or not, status |
| wards | A ward | Name, order |
| cubicles | A cubicle in a ward | Name, order |

## Patients

| Table | One record is | Main contents |
| --- | --- | --- |
| patients | A person | Initials, sex, age or "age unknown", file number, X-ray numbers or "No X-ray" |
| admissions | One stay in hospital | Case number, admission and arrival time, who admitted, source, reason, current location, main department, injury date, mechanism, place of accident, injuries, health background, status, waiting start, reason for delay, number of cancellations, how and when it closed |
| stays | Time in one ward or cubicle | From, to. Several of these make one admission |
| activity | One line on the card's activity list | When, who, what, reason |
| notes | A note | Consultation, progress, post-operative or follow-up |
| tasks | A task on a card | What, person, due date, open, done or dropped, and who marked it |

**Injuries** are listed inside the admission: category, bone, part of the bone, side, open or closed, Gustilo-Anderson, AO/OTA code. In the database each injury becomes its own record, because operations link to them.

**Not in the fictional files yet:** name, surname, ID number, birth date, address, contact and next of kin. They are added in step 1.4 with invented values, controlled by one setting that is off for real use.

**Card status:** Under care, Awaiting operation, Booked for theatre, Post-op. See [decisions 5](handoff/decisions_5_29Dec.md).

## Theatre

| Table | One record is | Main contents |
| --- | --- | --- |
| operations | One planned or finished operation, in theatre or at outreach | Listed date, theatre date, urgency, procedures, injuries treated, status (awaiting, booked, done, cancelled), start, finish, lead surgeon, assistants, anaesthesia, ASA, implant, cancellation reason |
| images | A picture on an operation or card | Kind, before, during or after, note, who added it. The picture itself is kept outside the database |

## Calls, clinic, outreach, stock and reports

| Table | One record is | Main contents |
| --- | --- | --- |
| calls | One duty period, 08:00 to 08:00 | Start, real button time, close, how it closed, team and sign-off times |
| callEntries | A patient seen, or a discussion with another hospital | Time, receiving doctor, patient details, outcome or advice, link to the admission |
| clinics | A clinic that repeats weekly | Name, weekdays, maximum |
| clinicBookings | A patient booked for a day | Queue number, new or review, reason, status, date cancelled |
| clinicDays | The typed totals of one clinic day | Total, follow-up, new, male, female, under 6, 6 to 12, referrals |
| outreachVisits | One visit to a site | Site, date, team, status |
| outreachPatients | A patient seen there | Details, injury, plan, transfer date, contact number (000 numbers only) |
| stockLocations, stockItems | A store, and a product | Name, category, unit, reorder level |
| stockMovements | Stock in or out | Type, quantity, person, note. The balance is the sum of these |
| stockCounts | A stocktake waiting for approval | Counted amount, who, approved by |
| reportComments | Challenges or improvement text | Month, section, text |

## Differences from today's database

Today's database has hospitals, users, memberships, wards, cubicles, patients, admissions, injuries, stays, notes, calls and an event history. Step 5.1 adds departments, theatre, clinic, outreach, stock and reports, and changes the one-doctor call into a shared one. Nothing is deleted.
