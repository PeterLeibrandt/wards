# Decisions

Peter answered all 19 questions on 28 December 2026. The full answers, including how unclear ones were read, are in [decisions_3_28Dec.md](../handoff/decisions_3_28Dec.md). On 29 December Peter changed answers 4, 8 and 13 and the rule after discharge: see [decisions_4_29Dec.md](../handoff/decisions_4_29Dec.md), which wins.

## Still needed from Peter

| By | What |
| --- | --- |
| Before step 2.1 | Agreement on the statuses and reasons in [decisions_5](../handoff/decisions_5_29Dec.md) |
| Gate 1 | Corrections to the [diagnosis list](14_diagnosis_list.md) and the [field list](15_data_fields.md) |
| 15 January 2027 | The exact day of the show-and-tell, and who attends |
| Before real patients | Signed approval, identity fields hidden, a local server, and a private repository |

## The answers

| No. | Question | Answer |
| --- | --- | --- |
| 1 | Are the patients in the prototype file invented? They have surnames and detailed histories, so I kept that file out of the public repository. | Invented. The file stays private and new initials-only patients are made. |
| 2 | What are the exact ward names, and which wards should be listed? The documents say Ward 2, Ward 02, Chilli 1 and Chili 1. Wards 03 and 04 appear in theatre figures. | Ward 1 to 12, Chilli 1 to 4, ICU, NICU. All doctors edit wards and cubicles. All provinces' hospitals can be chosen. |
| 3 | Does Orthopaedics count a patient as admitted while another department is primary? | Yes. Count them as our patients. |
| 4 | May I remove names, ID number, birth date, contact details and next of kin from the existing patient table? | Keep the fields under More options. Open with invented data in the demo, hidden for real use. |
| 5 | Do you confirm the four booking outcomes (done, cancelled, awaiting, postponed) and the 13 cancellation reasons in decisions_2? Can you give a starting procedure list? | Confirmed, without "postponed". |
| 6 | Who may replace or delete an image, and may images appear in reports? | Doctors of that department in that hospital. Images may appear in case reports. |
| 7 | On-call form layout: please supply the photo with patient details covered. | Use all the admission details, in rows and columns. |
| 8 | Should an outreach patient planned for transfer appear automatically under Expected arrivals? And should plan Clinic offer a clinic booking? The prototype does neither. | No automatic arrival. Separate outreach backlog with contact numbers. The doctor on call accepts the patient as an expected arrival. Clinic booking: yes. |
| 9 | How much must work without a connection at outreach? | As recommended. |
| 10 | Which diagnoses go under supracondylar, major long bones, ankles and minor long bones? | Claude Code drafts the list: [14_diagnosis_list.md](14_diagnosis_list.md). |
| 11 | Which columns should the Excel sheets for seen, admitted and discussed patients have? | As recommended. |
| 12 | May nurses export the backlog list? decisions_1 says yes. decisions_2, which is newer, says nurses cannot view anything on wards. | As recommended: nurses may not. |
| 13 | How should staff sign in? | Email and password, confirmed by an emailed link, with a staff procedure. Whoever creates a hospital is its first super user. |
| 14 | Do you approve about $14 a month for the demo, or $34 if Vercel needs its paid plan? And should I save the current demo database before 24 January? | Lowest cost. Start on free plans. |
| 15 | How is the 10:00 call close triggered, and how does the call screen update? | As recommended, plus a notice to the super user after the automatic close. A new call starts from 08:00 regardless. |
| 16 | Where should data be hosted? | Free hosting abroad for the demo. A local server before real patients. |
| 17 | What are the February date and attendees? | Second week of February 2027. |
| 18 | Who approves use with real patients: the hospital, its Information Officer, the province? Is prior authorisation from the Information Regulator needed? | Peter is arranging this with the Information Officer. |
| 19 | Should the repository become private? | Yes, private before real use. |

## Settled before that

- **Length of stay:** patient-days, average per ward and unit average. No adding of ward averages (decisions_2 replaces decisions_1).
- **Calls:** one shared call per day, 08:00 to 08:00.
- **File and X-ray numbers:** neither is required. A card with neither is flagged.
- **Outreach sites:** the same list as the transfer-in hospitals.
- **Stocktake:** the administrator approves differences. How often, and who counts, is decided after February. Until then doctors and nurses can both enter a count.
- **Research export and rostering:** after February.
