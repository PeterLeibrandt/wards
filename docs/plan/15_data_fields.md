# Everything the app records

This list was made by reading the original prototype field by field. Nothing in it is dropped, except where a later decision replaced it.

- **P** = in the original prototype
- **N** = added by Peter's later decisions
- **S** = my suggestion. Peter can strike it out.

Only the fields marked **needed** stop a card from being saved. Ward, date, time and doctor are filled in already. Every "Other" needs text.

## 1. Admission

| Group | Fields |
| --- | --- |
| Patient | Initials (**needed**) P, name and surname (invented in the demo, hidden for real use) N, sex (**needed**) P, age or "Age unknown" (**needed**) P, X-ray numbers or "No X-ray" (**needed**) P, hospital file number P |
| Arrival | Ward (**needed**) P, admission date (**needed**) P, admission time (**needed**) N, arrival time P, on-call date P, admitting doctor (**needed**) N, reason for admission (**needed**) N, current location (**needed**) N, emergency or not P |
| Came from (**needed**) | Casualty, orthopaedic clinic, other hospital, other ward or department, elective N, which hospital or ward P, another main department N |
| Injury | Injury date, separate from admission P, days from injury to admission P, mechanism P, polytrauma P, more than one injury N, place of the accident N, time of injury S |
| Diagnosis | Fracture, soft tissue or other P, bone or region P, side P, proximal, shaft or distal P, diagnosis note P |
| Fracture detail | Open or closed P, Gustilo-Anderson grade P, in or outside the joint N, AO/OTA code or "not classifiable", with who classified it and when N, shaft pattern S, Salter-Harris for children S, displaced or not S |
| Limb and soft tissue | Nerve injury S, blood vessel injury S, compartment syndrome S |
| Open fractures | Time of first antibiotic S, time of first washout S |
| Health background | HIV status, diabetes, other illnesses, smoking, blood thinners N |
| First treatment | Splint, plaster, traction or external fixator S |
| Notes and images | Clinical summary P, X-rays and photos P |
| More options | ID number, birth date, address, contact, next of kin. Invented in the demo, hidden for real use N |

## 2. Ward stay and before the operation

| Group | Fields |
| --- | --- |
| Place | Ward and cubicle P, moves between wards P |
| Activity list | Every status change, with who, when and why N |
| Waiting | Awaiting surgery P, reason and plan when waiting stops N, waiting since P, proposed date P, reason for delay P |
| Notes | Consultation and progress notes N, wound updates P, photos and documents P |
| Tasks | Task, person, due date, done or dropped N |
| Planning | Planned procedure P, urgency P, ASA grade P, consent taken S, ready for theatre S |
| Complications on the ward | Pressure sore, clot, infection, other S |

## 3. Theatre booking and operation

| Group | Fields |
| --- | --- |
| Booking | Date P, procedures P, surgeon P, supervising consultant P, elective or emergency P, notes P |
| Cancelled | Reason from the 13 P, number of cancellations N |
| Times | Patient in room P, start P, finish P, theatre room P |
| Team | Lead surgeon P, assistants N |
| Anaesthesia | Type P, ASA P, antibiotic prophylaxis P |
| Operation | Which injuries were treated N, X-ray machine (C-arm) used P, blood loss P, complication P, implant company P, implant P, open or closed reduction S, type of fixation S, tourniquet time S |
| Images | Before, during and after the operation N |

## 4. After the operation and discharge

| Group | Fields |
| --- | --- |
| After the operation | Post-operative notes and images N, weight-bearing plan S, return to theatre and why S |
| Discharge | Date P, time N, summary P, clinic booking P |
| Other endings | Transfer out, hospital and note P, death P, other P, ICU P |
| Calculated | Length of stay P, days from injury to operation S, days from admission to operation P |

## 5. Follow-up clinic, after discharge

| Group | Fields |
| --- | --- |
| Booking | Clinic, date, new or review, reason, overbooking reason, attended or not P |
| Follow-up note | Free text and images N, infection, return to theatre, complications N |
| Follow-up detail | Weeks since operation, wound, X-ray healing, movement, weight-bearing, further surgery needed S |

## 6. Calls, outreach and stock

| Area | Fields |
| --- | --- |
| Call | Date, team, opened, closed and reopened P |
| Patient seen on call | All the admission details, outcome (admit, discharge, refer or transfer out, died, left before being seen), discharge plan, clinic booking P |
| Hospital discussion | Referring hospital, patient, problem, advice (managed there, accepted, clinic, declined), note P |
| Outreach | Site, date, team, patient, injury date, diagnosis, open or closed, plan, plan note, proposed transfer date, date operated P, contact number, operation times and surgeon N |
| Clinic day | Total, follow-up, new, male, female, children under 6 and 6 to 12, referring hospitals P |
| Stock | Item, category, location, unit, reorder level, received, used, wasted, moved, counted, linked case, note P |

## Your own extra fields

The prototype lets you add fields to the admission and theatre forms: text, number, date, yes or no, or a choice list. This stays, so a study field can be added without a programmer.

## Replaced by later decisions

- "Postponed", several types of call and typed totals for old calls are removed.
- An X-ray number is no longer compulsory. File numbers are not compulsory at outreach.

## The Oxford and UCT study

This list has **not** been checked against the study's own data forms, because I do not have them. When you have them, I will compare the two before the export is built.
