# Decisions for Peter

Ranked by when they block work. Reply with the number and your answer, for example `1: yes. 2: Ward 2, Chilli 1.` To accept every recommendation, reply `Use all recommendations`. That does not cover items marked **needs your own answer**.

| No. | Blocks | Question | Recommendation |
| --- | --- | --- | --- |
| 1 | 1.2 | Are the patients in the prototype file invented? They have surnames and detailed histories, so I kept that file out of the public repository. **Needs your own answer.** | Keep the file private either way. I invent new initials-only patients. |
| 2 | 1.3 | What are the exact ward names, and which wards should be listed? The documents say Ward 2, Ward 02, Chilli 1 and Chili 1. Wards 03 and 04 appear in theatre figures. | Ward 2 and Chilli 1 as the Orthopaedic wards. Other wards can be added in setup. |
| 3 | 1.4 | Does Orthopaedics count a patient as admitted while another department is primary? | Show the patient on the board with a badge. Count the admission and length of stay from the time Orthopaedics takes over. Show shared patients on a separate line. |
| 4 | 1.4, 5.1 | May I remove names, ID number, birth date, contact details and next of kin from the existing patient table? **Needs your own answer.** | Yes, after a rehearsal on a copy. This follows your initials-only rule. |
| 5 | 2.1 | Do you confirm the four booking outcomes (done, cancelled, awaiting, postponed) and the 13 cancellation reasons in decisions_2? Can you give a starting procedure list? | Confirm both. I start with a short draft list that you edit. |
| 6 | 2.2 | Who may replace or delete an image, and may images appear in reports? | Any doctor of that hospital, with a reason. In reports only when a doctor selects the image. |
| 7 | 2.3 | On-call form layout: please supply the photo with patient details covered. **Needs your own answer.** | If it does not arrive in time, I use the prototype's columns and adjust later. |
| 8 | 3.2 | Should an outreach patient planned for transfer appear automatically under Expected arrivals? And should plan Clinic offer a clinic booking? The prototype does neither. | Yes to both, so patients are not forgotten. |
| 9 | 3.2, 6.2 | How much must work without a connection at outreach? | For February, keep unfinished forms on the device and send them when the connection returns. Full offline use comes later, because it stores more patient data on phones. |
| 10 | 4.1 | Which diagnoses go under supracondylar, major long bones, ankles and minor long bones? | I propose a table at step 4.1. You correct it on screen. |
| 11 | 4.2 | Which columns should the Excel sheets for seen, admitted and discussed patients have? | Use the prototype's columns, plus the receiving doctor. |
| 12 | 4.3 | May nurses export the backlog list? decisions_1 says yes. decisions_2, which is newer, says nurses cannot view anything on wards. | No, following the newer document. The backlog shows ward patients. |
| 13 | 5.2 | How should staff sign in? | Email and password with administrator approval, as now, plus password reset by the administrator. Add a second sign-in step before real patients. |
| 14 | 5.2 | Do you approve about $14 a month for the demo, or $34 if Vercel needs its paid plan? And should I save the current demo database before 24 January? **Needs your own answer.** | Yes from step 5.2. If the current demo holds nothing you need, let it expire. |
| 15 | 6.1 | How is the 10:00 call close triggered, and how does the call screen update? | The server closes an overdue call on the first activity after 10:00 and records 10:00. The open screen refreshes every 15 seconds. This works on cheap hosting and weak connections. |
| 16 | 5.2 for the demo, and before real patients | Where should data be hosted? | Frankfurt for the fictional demo. For real patients, plan for South Africa. Amazon's Cape Town region is one option: a small database is roughly $15 a month before storage and backups. That figure comes from price-comparison sites. The rest of the setup is not yet priced. |
| 17 | 7.3 | What are the February date and attendees? **Needs your own answer.** | Tell me as soon as you know, so we can protect a week before it. |
| 18 | Before real patients | Who approves use with real patients: the hospital, its Information Officer, the province? Is prior authorisation from the Information Regulator needed? **Needs your own answer.** | Start asking now, because this can take longer than the build. I am not a legal adviser. |
| 19 | Before real patients | Should the repository become private? | Yes. |

## Already settled, so no answer is needed

- **Length of stay:** patient-days, average per ward and unit average. No adding of ward averages (decisions_2 replaces decisions_1).
- **Calls:** one shared call per day, 08:00 to 08:00.
- **File and X-ray numbers:** neither is required. A card with neither is flagged.
- **Outreach sites:** the same list as the transfer-in hospitals.
- **Stocktake:** the administrator approves differences. How often, and who counts, is decided after February. Until then doctors and nurses can both enter a count.
- **Research export and rostering:** after February.
