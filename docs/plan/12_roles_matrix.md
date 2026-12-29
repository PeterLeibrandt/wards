# Roles matrix

**Allowed:** works. **Hidden:** not shown, and refused if the address is typed in. **Denied:** visible or known, but refused with a message. The backend refuses every Hidden and Denied item too.

Doctor means every grade: Medical Intern, Medical Officer, Registrar Doctor and Consultant. An administrator, also called the super user, is a doctor with extra rights. All rights apply only inside the hospital and department where the person is approved. Orthopaedics is the only department for now.

| Screen or action | Doctor | Administrator | Nurse | Not approved, removed or signed out |
| --- | --- | --- | --- | --- |
| Ward board, patient cards, search of ward patients | Allowed | Allowed | Hidden | Denied |
| Admit, edit, move, transfer, discharge | Allowed | Allowed | Hidden | Denied |
| Add follow-up notes and images after discharge | Allowed | Allowed | Hidden | Denied |
| Change anything else after discharge | Denied | Denied | Hidden | Denied |
| Task list on a card | Allowed | Allowed | Hidden | Denied |
| Case report from a card | Allowed | Allowed | Hidden | Denied |
| Identity section, demo with invented data | Allowed | Allowed | Hidden | Denied |
| Identity section, real use | Denied | Denied | Hidden | Denied |
| Card photos and X-rays | Allowed | Allowed | Hidden | Denied |
| Theatre: book, complete, cancel | Allowed | Allowed | Hidden | Denied |
| Theatre: correct a completed operation, with a reason, before discharge | Denied | Allowed | Hidden | Denied |
| Operation images: view, add, replace, delete with reason | Allowed | Allowed | Hidden | Denied |
| Start, join and sign off from a call; add entries | Allowed | Allowed | Hidden | Denied |
| Complete a call for the team | Denied | Only after the automatic close at 10:00 | Hidden | Denied |
| Reopen a call, with a reason | Denied | Allowed | Hidden | Denied |
| Expected arrivals | Allowed | Allowed | Hidden | Denied |
| Clinic bookings and attendance | Allowed | Allowed | Allowed | Denied |
| Add a new clinic patient inside a booking | Allowed | Allowed | Allowed, minimal details | Denied |
| Open the patient card from a clinic booking | Allowed | Allowed | Hidden | Denied |
| Clinic daily figures | Allowed | Allowed | Allowed | Denied |
| Clinic setup | Denied | Allowed | Denied | Denied |
| Outreach visits, patients and the outreach backlog with contact numbers | Allowed | Allowed | Hidden | Denied |
| Reopen an outreach visit, with a reason | Denied | Allowed | Hidden | Denied |
| Stock movements and stocktake counts | Allowed | Allowed | Allowed | Denied |
| Stock items and locations | Allowed | Allowed | Denied | Denied |
| Approve a stocktake difference | Denied | Allowed | Denied | Denied |
| Statistics and exports: clinic and stock | Allowed | Allowed | Allowed | Denied |
| Statistics and reports: wards, theatre, calls, outreach | Allowed | Allowed | Hidden | Denied |
| Backlog list | Allowed | Allowed | Hidden | Denied |
| Own surgeon activity | Allowed | Allowed | Hidden | Denied |
| Another surgeon's activity | Denied | Allowed | Hidden | Denied |
| Make a monthly report final | Denied | Allowed | Hidden | Denied |
| Staff approval, role change, removal, password reset | Hidden | Allowed | Hidden | Denied |
| Give or remove super user rights | Hidden | Allowed, but one must remain | Hidden | Denied |
| Wards and cubicles | Allowed | Allowed | Hidden | Denied |
| Hospital name, transfer hospitals, extra fields, holidays | Hidden | Allowed | Hidden | Denied |
| Create a new, empty hospital and become its super user | Allowed | Allowed | Allowed | Only after confirming their email |
| Join an existing hospital | Needs that hospital's super user | Needs that hospital's super user | Needs that hospital's super user | Denied |
| Change history | Hidden | Allowed | Hidden | Denied |
| Any data of another hospital | Denied | Denied | Denied | Denied |

**Oversight** is planned for later. The design leaves room for it. Until it is approved and built, it has no access.

**My proposal:** only administrators make a monthly report final. The documents do not say. Tell me at Gate 4 if you want doctors to do it too.

## Hospital isolation tests

| No. | Test | Expected | Step |
| --- | --- | --- | --- |
| I01 | A Hospital A doctor opens every address in the app using Hospital B's code. | All refused | 5.2, 6.4 |
| I02 | The doctor uses Hospital A's code with a Hospital B patient, booking, call, image or item number. | Not found, with no hint that it exists | 5.3, 6.4 |
| I03 | The doctor tries to link a Hospital A record to a Hospital B record. | Refused by backend and database | 5.1 |
| I04 | The program's own hospital filter is removed in a test. | The database still returns nothing | 5.1 |
| I05 | A request reaches the database with no hospital chosen. | Returns nothing | 5.1 |
| I06 | A person approved at both hospitals switches between them. | Each screen shows one hospital only | 5.2 |
| I07 | Search, statistics, Excel, PowerPoint and PDF are checked. | No Hospital B record or count | 6.4 |
| I08 | A Hospital B doctor opens a copied Hospital A image link. | Refused | 5.4 |
| I09 | Someone is removed while signed in. | Their next request is refused | 5.2 |
| I10 | A new address or table is added without protection. | The automatic check fails | 5.1, 5.2 |
| I11 | A person edits their role or hospital in the browser. | No extra access | 5.2 |
