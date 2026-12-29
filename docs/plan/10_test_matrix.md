# Test matrix

Tick each line at the gate for the step shown. Claude Code runs the same checks automatically first. The step files hold the exact clicks.

## Standard fictional data

Everything here is invented. File and X-ray numbers starting with 9 are for testing. **Reset demo data** restores this list (phases 1 to 4).

| Patient | Details | Starting point |
| --- | --- | --- |
| A.A. | Male, 34, file 26/90001, X-ray X-1001 | Ward 2, Cubicle 1. Closed left tibia shaft fracture. Awaiting an operation: no theatre time. |
| B.B. | Female, 67, file 26/90002, X-ray X-1002 | Ward 2, Cubicle 2. Closed right femur fracture, upper end. Operation booked for yesterday evening. |
| C.C. | Male, 8, file 26/90003, X-ray X-1003 | Chilli 1, Cubicle 1. Left humerus fracture, lower end. Operated two days ago. One fictional image. |
| D.D. | Female, 12, file 26/90004, X-ray X-1004 | Chilli 1, Cubicle 1. Forearm fracture. Operation booked for tomorrow. |
| E.E. | Male, 45, no file or X-ray number | Ward 2, Admissions. Ankle fracture. Flagged as missing an identifier. |
| F.F. | Male, 29, X-ray X-1006 | Expected arrival from Demo Site North |
| G.G. | Female, 51, X-ray X-1007 | Booked for today at Demo Daily Clinic |
| S.S. | Female, 33, file 26/90019 | Seen at last week's outreach visit. Transfer, no date. |
| U.U. | Male, 48, file 26/90021 | Operated at last week's outreach visit |
| H.H. | Female, 40, file 26/90001 | **Demo Hospital B.** The same file number as A.A., on purpose. |

**Staff:** Dr Alpha (administrator), Dr Bravo and Dr Charlie (doctors) and Nurse Delta at Demo Hospital A, which is shown as Themba Hospital. Dr Echo (administrator) at Demo Hospital B.

**Lists:** Ward 1 to 12, Chilli 1 to 4, ICU and NICU (fictional patients are in Ward 2 and Chilli 1), sites Demo Site North and Demo Site South, clinics Tuesday, Friday, Demo Daily Clinic and Demo Full Clinic. Stock: Demo plaster 15 cm, 10 on hand, in Ward store; Theatre store is empty.

**Reference month: September 2026.** The answers are worked out by hand, so they can prove the calculations.

| Data | Answer |
| --- | --- |
| Four stays: 20 hours and 5 days (Chilli 1); 2 days 2 hours and 10 days (Ward 2) | 0 + 5 + 2 + 10 = 17 patient-days. Chilli 1 average 2.5, Ward 2 average 6.0, unit average 4.25, shown as 4.3. |
| 10 operations booked: 6 done, 3 cancelled, 1 awaiting | Cancellation rate 3 / 10 = 30% |
| The 6 operations start: Tuesday 15:59, Tuesday 16:00, Wednesday 07:59, Wednesday 08:00, Saturday 11:00, Thursday 24 September (Heritage Day) 10:00 | After hours: 16:00, 07:59, Saturday and the holiday = 4 of 6 |
| 22 clinic bookings: 2 cancelled before the day, 1 on the day, 3 no-shows | The list counts 20, so the no-show rate is 3 / 20 = 15% |
| One patient admitted 30 September and operated 1 October | Belongs to the test-only version of the month: the fracture table counts September, theatre counts October. |

October 2026 contains one cancelled operation with no reason, to test the completeness check.

## Ward board and cubicles

| Feature | Test data | Expected | Step |
| --- | --- | --- | --- |
| Both views | A.A. to E.E. | Each is in the right ward, stage and cubicle | 1.4 |
| Drag and Move to | J.J. to Cubicle 1, then 2 | Moves and stays after refresh, on computer and phone | 1.4 |
| Ward transfer | J.J. to Chilli 1 | One card, no cubicle, stay unbroken | 1.5 |
| Two people editing | Two devices on J.J. | The second is told to reload | 5.3 |
| Setup | Dr Bravo adds Cubicle 9 | Appears on the board | 1.3 |
| Hospitals | Choose each province | Its hospitals are listed | 1.3 |
| **Must refuse** | Delete Cubicle 1 while in use; Dr Bravo changing the hospital name | Both refused | 1.3 |

## Admission and diagnosis

| Feature | Test data | Expected | Step |
| --- | --- | --- | --- |
| Admission | J.J., male, 25, X-9001, left tibia shaft | Card with the correct diagnosis | 1.4 |
| Missing identifier | K.K., no numbers | Saved and flagged | 1.4 |
| Age limit | Ages 12 and 13 | Paediatric, then adult | 1.2 |
| Several injuries | Tibia and wrist | Both on one card | 1.4 |
| Closures | Discharge, transfer, death, refused treatment, left without permission, other | Correct Closed group, ICU answer kept | 1.5 |
| Other department | E.E. with another department as primary | Badge, and counted as our patient | 1.4 |
| Full injury detail | J.J.: mid-shaft, open, Gustilo-Anderson II, separate injury date, transfer in | All saved, all optional, all editable while admitted | 1.4 |
| After discharge | J.J.: note and image | Saved, everything else locked | 1.5, 5.3 |
| All fields present | [Field list](15_data_fields.md), parts 1 to 5 | Every field is on its form and saved | 1.4, 1.5, 2.1, 5.3, 5.4 |
| Second stay | J.J. returns and needs a bed | New card linked to the locked one | 1.5 |
| Tasks | `Demo repeat X-ray` for A.A. | Added, then marked done with name and time | 1.4 |
| Identity setting | Demo Jabu with the setting on, then off | Accepted, then hidden and refused | 1.4, 5.1 |
| **Must refuse** | Full name as initials; a name not starting with Demo; Other without text; discharge before admission; editing after discharge, also by a super user | All refused | 1.4, 1.5 |

## Theatre, operations and images

| Feature | Test data | Expected | Step |
| --- | --- | --- | --- |
| Book | A.A. tomorrow | Booked badge | 2.1 |
| Complete past midnight | B.B. 23:30 to 01:15 | 1 hour 45 minutes | 2.1 |
| Team, procedures, injuries | One lead, two assistants, two procedures | All kept and linked | 2.1 |
| Cancel | A.A. | Stays in the ward, Awaiting, original wait kept, "Cancelled once", reason on activity list | 2.1 |
| Stop awaiting | A.A., conservative management | Under care, wait ended, reason and plan kept | 2.1 |
| Leave while awaiting | A fictional patient sent home to return | Reason needed, then listed under Waiting at home | 2.1 |
| Warnings | Every final and important decision | Window appears; Go back changes nothing | 1.5, 2.1, 4.3 |
| Unfinished operation form | B.B., saved then completed | Details kept, locked only after Operation done | 2.1 |
| Unfinished booking | D.D. | Handed to the next call | 2.3 |
| Images | Photo of a desk object | Preview, full view, tag, history | 2.2, 5.4 |
| Location removal | Sample photo with GPS | No location after saving | 2.2, 5.4 |
| Failed upload | Flight mode during upload | Retry saves it once | 5.4 |
| **Must refuse** | No surgeon; PDF; renamed text file; oversized file; nurse; expired link | All refused | 2.1, 2.2, 5.4 |

## Calls and expected arrivals

| Feature | Test data | Expected | Step |
| --- | --- | --- | --- |
| Late start | Button at 08:20 | Shows 08:00, keeps 08:20 | 2.3 |
| Shared call | Dr Alpha and Dr Bravo | One call, both names | 2.3, 6.1 |
| Patient seen and admitted | L.L., male, 40, X-9002 | Once on the call, once on the ward | 2.3 |
| Expected arrival | F.F. arrives; M.M. accepted | F.F. pre-filled and removed; M.M. added | 2.3 |
| Automatic close | 09:59 and 10:00 | Open, then closed at 10:00 | 2.3, 6.1 |
| New call from 08:00 | 08:05, old call still open | New call starts | 2.3 |
| Notice after automatic close | Dr Alpha | Completes the call from the dashboard | 2.3, 6.1 |
| Handover | M.M. and D.D.'s booking | Both on the next call | 2.3 |
| **Must refuse** | Edit a closed call; reopen without a reason; super user closing before 10:00 | All refused | 2.3 |

## Referrals

| Feature | Test data | Expected | Step |
| --- | --- | --- | --- |
| Discussion outcomes | Managed, accepted, clinic, declined | Only accepted becomes expected; clinic makes a booking | 2.3, 3.1 |
| Did not arrive | F.F. after a reset | Leaves the list, stays in history | 2.3 |
| Refer out from a call | One fictional patient to a transfer-out hospital | Counted under that hospital | 2.3 |
| Hospital list | Demo Site West | Appears in admission, calls and outreach | 1.3, 3.2 |
| **Must refuse** | Press Patient arrived twice | Only one record | 2.3, 6.1 |

## Clinic and OPD

| Feature | Test data | Expected | Step |
| --- | --- | --- | --- |
| Booking | N.N., next Tuesday | Next queue number, count rises | 3.1 |
| Follow-up at discharge | C.C. | On the clinic list, From ward | 3.1 |
| Attendance | G.G. | Attended badge | 3.1 |
| Daily figures | 40 = 15 + 18 + 3 + 4, and 28 + 12 | Saves | 3.1 |
| **Must refuse** | Adult male 16; full clinic without a reason | Both refused | 3.1 |

## Outreach

| Feature | Test data | Expected | Step |
| --- | --- | --- | --- |
| Visit | Demo Site North | In progress | 3.2 |
| Seen | O.O., transfer, no date | Listed with date `-` | 3.2 |
| Outreach backlog | O.O., 000 555 0101 | Expected arrival only after the doctor on call accepts | 3.2, 6.2 |
| Operated | R.R. 10:00 to 11:00, Dr Bravo | Separate section, counted once | 3.2, 4.1 |
| Dropped connection | Flight mode while saving | Kept, then sent once | 3.2, 6.2 |
| **Must refuse** | Operation without a surgeon; doctor reopening; contact number not starting with 000 | All refused | 3.2 |

## Backlog and printable forms

| Feature | Test data | Expected | Step |
| --- | --- | --- | --- |
| Backlog, all patients | A.A. to E.E. | By ward and cubicle, with the reason each is still in | 4.2 |
| Awaiting only | A.A., B.B., D.D. | Only these three | 4.2 |
| Outreach list | S.S. and U.U. | Seen and Operated sections | 4.2 |
| Printing | Long diagnosis text | Nothing cut off, headings on each page | 4.2 |
| **Must not appear** | Any patient name | Initials and a blank name column only | 4.2 |

## Stock and stocktake

| Feature | Test data | Expected | Step |
| --- | --- | --- | --- |
| Movements | 10 + 20 - 5 - 10 | 15 left, 10 in Theatre store | 3.3 |
| Stocktake | Count 14 | 15 until approved, then 14 | 3.3 |
| Warnings | Below minimum, and zero | Below par, Out of stock | 3.3 |
| Two people | Last item issued by both | One succeeds | 6.3 |
| **Must refuse** | Issue 100; nurse approving | Both refused | 3.3 |

## Reports and statistics

| Feature | Test data | Expected | Step |
| --- | --- | --- | --- |
| Calculations | September 2026 | The answers in the table above | 4.1, 6.4 |
| Three formats | September 2026 | Open, and match the screen | 4.2, 6.4 |
| Patient-level Excel | Calls in September | Row counts equal totals | 4.2 |
| Case report | C.C., one image ticked | Matches the card, initials only | 4.2 |
| Comments | `Demo challenge` | On the correct section | 4.2 |
| Surgeon activity | Dr Bravo and Dr Charlie | Each sees only their own | 4.1, 6.4 |
| **Must refuse** | Final report for October; Dr Bravo opening Dr Charlie's activity | Both refused | 4.2, 6.4 |

## Users and roles

| Feature | Test data | Expected | Step |
| --- | --- | --- | --- |
| Register and approve | New fictional nurse | Confirms by email link, waits for approval, then nurse screens only | 5.2 |
| New hospital | New account creates Demo Hospital C | Becomes its super user, sees nothing of other hospitals | 5.2 |
| Every role and screen | [Roles matrix](12_roles_matrix.md) | Every cell as written | 4.3, 6.4 |
| Remove access | The same nurse | Next click refused | 5.2 |
| Time limit | 15 minutes unused | Must sign in again | 7.1 |
| **Must refuse** | Wrong password; used or expired email link; too many attempts; nurse typing the ward address | All refused | 5.2, 5.3 |

## Hospital isolation

| Feature | Test data | Expected | Step |
| --- | --- | --- | --- |
| Same file number in two hospitals | A.A. and H.H., both 26/90001 | Each hospital finds only its own | 5.3 |
| All isolation tests | I01 to I11 | All pass | 5.1 to 6.4 |
| Search and downloads | H.H. from Hospital A | Not found, not counted | 6.4, 7.2 |
| **Must refuse** | Hospital B's address or record number | Refused | 5.2, 5.3 |
