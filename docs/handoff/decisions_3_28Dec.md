# Decisions 3: answers to the plan's 19 questions

28 December 2026. Given by Peter. **Where this differs from decisions_1, decisions_2 or the prototype, this document wins.** Numbers match [the question list](../plan/13_open_decisions.md).

Lines marked **Reading** are how Claude Code understood an answer that could be read in more than one way. Peter can correct them at any gate.

## Hospitals, departments and wards (2, 6)

- The app serves many hospitals from the start. Nothing about one hospital is fixed in the code.
- "Super user" is the administrator of one hospital. Super users set their hospital's name, transfer-in and transfer-out hospitals, clinics, staff and other lists.
- **All doctors** can add, rename and remove wards and cubicles. This replaces the administrator-only rule. A ward or cubicle holding patients cannot be removed until it is empty. Old records keep the old name, and every change is in the history.
- Starting wards for Themba Hospital: Ward 1 to Ward 12, Chilli 1 to Chilli 4, ICU and NICU.
- Hospitals in all nine provinces can be chosen. A super user can add one that is missing, including one in another country.
- Choosing a hospital from the list never gives access to it.
- Staff belong to a department in a hospital. Orthopaedics is the only department for now. Doctors of that department in that hospital see and manage its patients and images.
- **Reading:** Peter approves the first super user of each new hospital. After that, the hospital approves its own staff.

## Patients and admission (3, 4)

- A patient under another department whom Orthopaedics also manages is **our patient** and counts in our figures, with a badge naming the main department. **Reading:** length of stay counts from the time Orthopaedics accepted the patient.
- Name, ID number, birth date, address and next of kin stay on the form at the bottom, under a grey, locked **More options** section. Nothing can be typed there, and the backend refuses these values. They open only after signed agreements **and** approval to hold real patient information.
- The existing database columns for these details are kept but not used. Nothing has to be deleted.
- Admission records as much as possible. Every clinical detail is optional and can be edited on the card while the patient is admitted:
  - fracture, soft tissue or other; bone or region; side
  - proximal, mid-shaft or distal; intra-articular or extra-articular
  - open or closed; Gustilo-Anderson grade; AO/OTA code
  - mechanism, and more than one injury
  - injury date, separate from the admission date
  - from casualty, or transferred in and from which hospital
- **Reading:** only initials, sex, age, ward and arrival time are required. Choosing "Other" still needs text. Blank details are counted as "Not recorded" in reports.
- After discharge, only follow-up or post-operative notes and their images can be added. Everything else is locked. **Reading:** a super user can correct a mistake, with a reason, and the old value is kept.

## Theatre and images (5, 6)

- Outcomes are **done, cancelled or awaiting**. "Postponed" is removed everywhere. The cancellation rate is cancelled divided by booked.
- The 13 cancellation reasons in decisions_2 are confirmed.
- A draft procedure list is supplied. The surgical team enters the procedure, implants and other details during and after the operation.
- Each card can produce a **case report** from the information on it. Images may be included.

## Calls (7, 8, 15)

- The on-call form uses all the admission details: one patient per row, one detail per column. No photo of the paper form is needed.
- An outreach patient planned for transfer does **not** go to Expected arrivals automatically, because a bed must be available. They go on a separate **outreach backlog** with a contact number.
- **Reading:** a doctor presses **Bed confirmed** to move the patient from that backlog to Expected arrivals.
- The person doing outreach can book clinic appointments in the app.
- From 08:00 a new call can and must start, whether or not the previous call is still open.
- At 10:00 an unfinished call closes automatically. The super user's dashboard then shows a notice. **Reading:** the super user checks it and completes the close on behalf of the team. They cannot do this before 10:00.

The contact number is an exception to the initials-only rule. In the demo the app accepts only invented numbers starting with 000. Only doctors see it, and it is left out of reports and exports. Real numbers need the same approval as other real patient information.

## Clinic, outreach and reports (9 to 12)

- Unfinished outreach forms stay on the device and are sent when the connection returns.
- Diagnosis categories are proposed in [14_diagnosis_list.md](../plan/14_diagnosis_list.md).
- Excel sheets use the prototype's columns plus the receiving doctor.
- Nurses cannot view or export the backlog list.

## Sign-in, hosting and dates (13, 14, 16, 17, 19)

- Email and password, plus two-step sign-in set up at registration, with a written procedure for staff. **Reading:** the second step is a 6-digit code from a free authenticator app. It is asked for at registration and when signing in on a new device.
- Use free hosting, abroad, with invented data only. Peter decides later about paid hosting.
- **Move to a local server before the first real patient is entered**, not after.
- The show-and-tell is in the second week of February 2027. The exact day is still needed.
- The repository becomes private before real use.

## Approval for real use (18)

Peter is arranging this with the Information Officer. The document is kept outside this public repository.
