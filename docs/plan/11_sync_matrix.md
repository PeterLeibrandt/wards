# Connections between dashboards

Each row is one place where something entered on one screen must appear on, or change, another. Claude Code tests every row in a browser with fictional data, then again on the real database. Steps marked **real** are the second test.

| No. | Source action | What updates | Where | Tested in |
| --- | --- | --- | --- | --- |
| S01 | Admit a patient on the ward board | New card, stage and admission count | Ward board, backlog list, statistics | 1.4, 5.3 real |
| S02 | Move a patient to a cubicle | Position and grouping | Ward board, backlog list | 1.4, 5.3 real |
| S03 | Transfer to another ward | Leaves the old ward, enters the new one without a cubicle. The stay continues. | Both ward boards, transfers in and out, length of stay | 1.5, 4.1, 5.3 real |
| S04 | Discharge a patient | Leaves the board, stay ends, optional follow-up booking. If awaiting, a reason is needed. | Closed section, statistics, clinic list, Waiting at home | 1.5, 3.1, 5.3 real |
| S05 | Hospital transfer, death or other closure | Leaves the board, waiting ends with a reason, open bookings are cancelled | Closed section, theatre, backlog list, reports | 1.5, 4.1, 5.3 real |
| S06 | Mark as awaiting an operation, with a reason or proposed date | Badge, waiting start, reason | Ward board, backlog list, waiting-time figures | 2.1, 5.4 real |
| S07 | Book an operation | Stage, badge, proposed date, booking count | Ward board, theatre, backlog list, reports | 2.1, 5.4 real |
| S08 | Mark an operation done | Stage becomes Post-op, waiting ends, operation counted by start month | Ward board, backlog list, surgeon's own activity, theatre and fracture reports | 2.1, 4.1, 5.4 real, 6.4 real |
| S09 | Cancel a booking | Back to awaiting in the same ward, original waiting date, cancellation count, activity line | Ward board, backlog list, cancellation rate | 2.1, 5.4 real |
| S10 | Stop awaiting | Waiting ends, with a reason and new plan | Ward board, backlog list, fracture report | 2.1, 5.4 real |
| S11 | Save an unfinished operation form, or a super user's correction | Operation details and history | Operation record, patient card, reports | 2.1, 5.4 real |
| S12 | Add, replace or delete an operation image | Picture and history change | Operation record, patient card, case report choice | 2.2, 5.4 real |
| S13 | Admit a patient seen on a call | One new ward card, linked to the call, with an optional theatre booking | Calls, ward board, theatre, reports | 2.3, 6.1 real |
| S14 | Discharge a patient seen on a call, with follow-up | Call outcome and one clinic booking | Calls, clinic list, reports | 2.3, 3.1, 6.1 real |
| S15 | Hospital discussion ends in "send to clinic" | One clinic booking | Clinic list, call entry | 3.1, 6.2 real |
| S16 | Hospital discussion ends in "transfer accepted" | New expected arrival | Calls, dashboard of the doctors on call | 2.3, 6.1 real |
| S17 | Press Patient arrived | Form filled in, arrival linked to its original discussion, removed from the expected list | Current call, original call, ward board if admitted | 2.3, 6.1 real |
| S18 | Press Did not arrive | Removed from the expected list, kept in history | Calls, reports | 2.3, 6.1 real |
| S19 | A call closes | Expected arrivals and unfinished operations move forward | Next call, dashboard of the new doctors | 2.3, 6.1 real |
| S20 | Admit on the ward board during call hours | Linked to that call by time, not counted twice | Call register, reports | 2.3, 5.3 real, 6.1 real |
| S21 | Make or cancel a clinic booking | Places used, queue number, overbooked mark | Clinic, reports | 3.1, 6.2 real |
| S22 | Mark attended or no-show | Status and no-show rate | Clinic, reports | 3.1, 4.1, 6.2 real, 6.4 real |
| S23 | Save clinic daily figures | Attendance totals | Clinic, statistics, monthly report | 3.1, 4.1, 6.2 real, 6.4 real |
| S24 | Outreach patient planned for transfer, then accepted by the doctor on call | First the outreach backlog only. After acceptance, one expected arrival. | Outreach list, outreach backlog, calls | 3.2, 6.2 real |
| S25 | Record an operation at outreach | Listed as operated and counted once | Outreach list, theatre totals, surgeon's own activity | 3.2, 4.1, 6.2 real, 6.4 real |
| S26 | Outreach patient planned for clinic | One clinic booking | Outreach list, clinic list | 3.2, 6.2 real |
| S27 | Change the hospital list | Choices change, old records keep their hospital | Admission, calls, transfers, outreach sites | 1.3, 3.2, 5.3 real |
| S28 | Change wards or cubicles | Columns and choices change, old records keep their ward | Ward board, admission, theatre, reports | 1.3, 5.3 real |
| S29 | Change procedures, implant companies or extra fields | Forms and export columns change | Admission, theatre, Excel | 2.1, 4.2, 6.4 real |
| S30 | Receive, issue or waste stock | Balance, low-stock warning, history | Stock, reports | 3.3, 6.3 real |
| S31 | Transfer stock | One location falls and the other rises, together | Both locations, history, reports | 3.3, 6.3 real |
| S32 | Submit and approve a stocktake difference | Balance changes only on approval | Stock, administrator's list, reports | 3.3, 6.3 real |
| S33 | Issue stock to a patient's case | Link between item and case. Nurses type the case number and see no patient details. | Stock history, patient card for doctors | 3.3, 6.3 real |
| S34 | Change clinic days or maximum | Available dates and fullness. Existing bookings stay. | Clinic, discharge, call entry, reports | 3.1, 6.2 real |
| S35 | Change public holidays | After-hours figures | Theatre statistics, monthly report | 4.1, 6.4 real |
| S36 | Correct a patient's initials, age or numbers | The same patient changes everywhere | Ward board, theatre, calls, clinic, search, reports | 1.4, 5.3 real |
| S37 | Approve, change or remove a staff member | Screens and choice of surgeons change. Old operations keep the name. | Sign-in, theatre, calls | 4.3, 5.2 real |
| S38 | Administrator reopens a call or outreach visit | Entries can be edited, report recalculates, reason kept | Calls, outreach, reports | 2.3, 3.2, 6.1 real |
| S39 | Write challenges or improvement text | Text on the matching section | PowerPoint, PDF, Excel | 4.2, 6.4 real |
| S40 | Any new or changed patient record | Search result updates, within the user's rights | Global search | 4.3, 6.4 real |
| S41 | A call closes automatically at 10:00 | Notice to check and complete it | Super user's dashboard, call history | 2.3, 6.1 real |
| S42 | Add a note or image after discharge | Added to the closed card, which stays locked otherwise | Closed section, patient card, case report | 1.5, 5.3 real |
