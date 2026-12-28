# Design decisions for Ben: calls, nurses, patient-days and report content

Themba Hospital Orthopaedics · Dec 25, 2026

**For use when updating the ERD (v0.1) and the functional requirements (v0.3). IDs refer to v0.3.**

# 1. Decisions confirmed on 25 December

- **Length of stay (FR-054, D-12):** report total patient-days. Also report the average per ward and the unit average per patient. Do not add ward averages together. Length of stay matters because it shows what keeping patients in hospital costs.
- **Nurses (FR-003, D-02):** the nurse role has its own, separate set of screens: clinic (OPD), stock, and statistics. Nurses cannot enter or view anything on wards, theatre, calls or outreach.
- **Nurses and new clinic patients (FR-009, FR-038):** a nurse adds a new clinic patient only inside the clinic booking screen, with minimal details (initials, sex, an identifier if known). The nurse cannot open the patient card.
- **Clinic data after the clinic day:** nurses fill in the daily clinic figures after the clinic day, from the clinic screen.
- **Stock:** for February, doctors create their own stock lists and manage them. The stocktake method is decided after February: how often, who counts, and whether a second person confirms. The administrator is the confirming step.
- **Technology:** the backend is Python, which also suits the machine learning planned later.

# 2. How a call works (correction to the ERD)

A call is a duty period that exists on its own. Doctors fit into the call; the call does not belong to one doctor.

| Rule | Detail |
| --- | --- |
| Continuous | There is always one call, every day, 08:00 to 08:00, including weekends and holidays. Someone must always be on call. |
| Shared | Two or more doctors can be on the same call. They see the same live screen and the same night statistics. |
| Who did what | Each patient card shows which doctor admitted or received the patient. |
| Start | A doctor presses Start call, and the system records the time and who joined. |
| Forgotten start | If nobody started the call at 08:00, the call is recorded as having started at 08:00 on that day. The time the button was actually pressed is also kept. |
| End | Each doctor presses End call for themselves. The call closes when the last doctor has ended it, or automatically at 10:00 the next morning. An administrator can also end or reopen it, with a reason. |
| Pending matters | Anything unfinished moves to the next call and appears on the new doctor’s dashboard. |
| Patients seen | The patient-seen Excel sheet is generated from the call. |
| Where the activity lives | Admissions, surgery and other activity are stored in their own tables. The call refers to them by ID and time. It does not hold them. |
| Admissions | A new admission can be made from the ward dashboard at any time, with or without being on call. It records who admitted the patient. The call adds governance: it shows who was on duty and for how many hours. An admission made during a call window is linked to that call by time. |

**Pending matters handed to the next call:**

- expected arrivals that have not arrived, with the originating referral;
- operations still booked or postponed that have not been done or cancelled. The incoming doctor must decide whether to rebook or cancel.

Ben to propose how the 10:00 automatic close is triggered.

# 3. Requirement changes

| ID | Change |
| --- | --- |
| FR-030, FR-035 | Add the forgotten-start rule (start recorded as 08:00, button press time also kept). Each doctor ends the call for themselves. |
| FR-031 | Admission is possible outside a call, from the ward dashboard. A call links admissions by time and by the admitting doctor. |
| FR-033 | Handover must also list operations that are booked or postponed and not yet done or cancelled. |
| FR-042 | The daily clinic figures are typed in, and the system checks them. Rule 1: adult male plus adult female plus paediatric under 6 plus paediatric 6 and over equals total. Rule 2: follow-up plus new equals total. Referrals from peripheral hospitals are counted from the total. |
| FR-054 | As in section 1. |
| FR-009, FR-038 | Nurses add a new clinic patient with minimal details inside the booking screen (section 1). |
| FR-052 | Stocktake method is deferred until after February. The administrator confirms differences. |
| FR-059, FR-074 | Challenges and quality-improvement text is recorded per section (clinic, theatre, each ward), not once per month (section 5). |

# 4. ERD changes

- **Call** is a standalone entity with start time, end time, closing method (manual, last sign-off, automatic, administrator) and the participating doctors with their own sign-off times. Activity tables hold a reference to the call. The call holds no activity.
- **Backdated start:** keep both the recorded start (08:00) and the actual press time.
- **Monthly report commentary** needs a section key (clinic, theatre, ward, ...) as well as hospital and month.
- **Report categories:** add a configurable mapping from diagnosis (bone, segment) to the reporting categories the department uses, for example supracondylar, major long bones, ankles, minor long bones.
- **Nurse role:** a separate permission set covering clinic, stock and statistics only.
- **Patient search:** results show age, sex, diagnosis and dates, so two patients with the same initials can be told apart. Every admission has its own unique ID.

# 5. Report content from the department’s own August report

These come from the August statistics deck. Ben should treat them as the mandatory fields for D-13, and confirm layouts against the deck.

| Section | Fields |
| --- | --- |
| Clinic (each Tuesday and Friday) | Date; total patients; follow-ups; new cases; male; female; paediatric under 6; paediatric over 6; peripheral referrals by hospital (Sabie, Matikwana, Tonga). |
| Theatre | Total booked; total cancelled with reasons; emergency cases; male and female; bookings by ward. |
| Ward 02 | Admissions, discharges, transfers between wards (in and out), transfers into the hospital by site, transfers out of the hospital, emergency theatre, operations done, cancelled operations, still awaiting procedures, ICU, mortality. Each by male and female. |
| Chilli 1 (paediatric) | Total admissions; male and female; under 6 and over 6; transfers in by site; transfers out; diagnosis categories (supracondylar, major long bones, ankles, minor long bones). |
| Each section | A challenges slide and a quality-improvement slide. |

The wards are configurable. Ward 03 and Ward 04 also appear in the theatre figures.

**Proposed from earlier planning notes (not yet confirmed):**

- Every theatre booking carries an outcome: done, cancelled, awaiting or postponed.
- A cancellation needs a reason from a list: time constraint, emergency case took priority, patient unavailable, patient refused, medical reason, no anaesthetic available, surgeon unavailable, equipment unavailable, theatre unavailable, bed unavailable, no blood or products, patient not adequately prepared, other (text required).
- Pre-operative and post-operative images attach to the theatre case.
- Before the final M&M is generated, the system checks completeness. For example: 87 booked equals 62 done plus 19 cancelled plus 6 awaiting, and no cancelled case without a reason. Missing items must be fixed first.
- Any generated narrative must not invent reasons that were not recorded.

# 6. After February

- Stocktake method and schedule.
- Auto-rostering and leave, as a separate module (for example, doctors working a range of hours a month).
- A user manual and standard operating procedure for departments using the system.
- Machine learning and automatic analysis: following patients from admission through treatment to follow-up, and producing statistics, infographics and study-style reports from the cards.

# 7. Still open

- How the 10:00 automatic close is triggered.
- Where it is hosted, how the call screen updates live, and sign-in method (from my earlier questions).
- Offline entry at outreach sites.
- Excel sheet layout for patients seen, admitted and discussed.
- The February date and attendees.
