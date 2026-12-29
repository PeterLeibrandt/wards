# Build plan: overview

Ward Operations Dashboard. Written 28 December 2026. **Peter approved this plan on 29 December 2026.** Building takes place on the branch `build/wards-v2`. Updated the same day with Peter's answers in [decisions_3](../handoff/decisions_3_28Dec.md), and on 29 December with [decisions_4](../handoff/decisions_4_29Dec.md) and [decisions_5](../handoff/decisions_5_29Dec.md).

## The plan in numbers

| | |
| --- | --- |
| Steps | **25** |
| Step prompts to paste | **25** (one per step, exact text in the phase files) |
| Review gates | **7** (one short approval message each) |
| Claude Code's working time | **about 12 to 16.5 hours** |
| Peter's time | **about 13 to 18 hours** |

These are estimates. They leave out waiting for accounts, decisions or approvals, and any new requests. Peter's hours are mostly testing.

| Phase | What you can click at the end | Steps | Claude Code | Peter |
| --- | --- | --- | --- | --- |
| [1. App frame and ward board](01_shell_and_ward_board.md) | Ward board, admission, transfer, discharge | 5 | 2.5 to 3.5 h | 2.5 to 3.5 h |
| [2. Theatre, images and calls](02_theatre_images_calls.md) | Operations, images, shared calls, handover | 3 | 2 to 2.5 h | 2 to 3 h |
| [3. Clinic, outreach and stock](03_clinic_outreach_stock.md) | The other working dashboards | 3 | 1.5 to 2 h | 1.5 to 2 h |
| [4. Reports, forms and roles](04_reports_roles_sync.md) | The whole prototype, on fictional data | 3 | 2 to 2.5 h | 2.5 to 3 h |
| [5. Database, sign-in, wards, theatre](05_database_security_wards_theatre.md) | Shared use from several devices | 4 | 2 to 3 h | 1.5 to 2.5 h |
| [6. Other dashboards on the real system](06_calls_clinic_stock_reports_live.md) | Everything on the real database | 4 | 1 to 1.5 h | 1.5 to 2 h |
| [7. Safety checks and demo](07_hardening_and_demo.md) | The rehearsed February demo | 3 | 1 to 1.5 h | 1.5 to 2 h |

Other files: [test matrix](10_test_matrix.md), [connections between dashboards](11_sync_matrix.md), [roles](12_roles_matrix.md), [decisions](13_open_decisions.md), [diagnosis list](14_diagnosis_list.md), [everything the app records](15_data_fields.md), [specification check](16_spec_check.md).

**Target dates** for a show-and-tell in the second week of February 2027 (from 8 February): Gate 4 by 22 January, Gate 6 by 1 February, then only fixes and rehearsal.

If February gets tight, Gate 4 is the safe fallback: every module can be shown on fictional data, in one browser. It would not yet be shared between users.

## What only Peter can do

| When | What |
| --- | --- |
| Before 1.1 | Approve this plan. Tell Ben that `build/wards-v2` is in use, so nobody changes the same files. |
| 1.1 | Create a Vercel account and allow it to see the `wards` repository. |
| Gate 1 | Correct the [diagnosis list](14_diagnosis_list.md) and the [field list](15_data_fields.md). |
| Gate 2 | Correct the draft procedure list. |
| **By 23 January** | Decide what happens to the current demo database. **Render lists it as expiring on 24 January 2027.** |
| 5.2 | Create the free email-sending account. Set your own password. Approve deleting the old free database if it is still there. |
| 5.4 | Create the image storage account and enter its keys in Render. Never paste keys into the chat. |
| After Gate 5 | Approve replacing the old demo on `main`. |
| By 15 January | Give the exact February day and the attendees. |
| Before real patients | Hide the identity fields and move to the local server. Get approval from the hospital, its Information Officer and any ethics body that applies. |
| Every gate | Test, then approve or reject. |

## Standing rules for every step

1. Read `CLAUDE.md`, the [screen specification](../handoff/SCREEN_SPEC.md), the [specification check](16_spec_check.md), the decisions documents and this plan first. The specification check says which document wins; decisions_5 is the newest. Run the specification's tests for each screen. Screens must look and behave like the prototype unless a decision says otherwise.
2. Use fictional data only. Never copy anything from `docs/handoff/reference/` except the column layout of the forms.
3. Work on `build/wards-v2`. Never change `main`, spend money or delete data without Peter's yes.
4. Save one commit per step with the message given in the plan, push it, and report the message.
5. Fix failing checks before reporting. Say plainly if something could not be tested.
6. Report briefly: what was built, what was checked and the result, the link, and what Peter should do next.
7. Leave the app working after every step. To undo a step, reverse its commit.
8. Show the warning from [decisions_5](../handoff/decisions_5_29Dec.md) before every final or important decision.
9. The backend decides who can see and do what. Hiding a button is never the protection.

## How it will be built

- **Screens first.** Phases 1 to 4 use editable files of fake patients. Every screen gets data through one layer.
- **Database in parallel.** The design starts in step 1.2 and is updated in every step, so it is ready by 5.1.
- **Then switch.** Phases 5 and 6 replace fake data with the real backend behind that layer. The same browser tests must still pass, which shows the screens did not change.
- **Final shape.** React on Vercel. FastAPI and PostgreSQL on Render. Images in private storage outside the database.
- **Vercel and Render together.** Vercel passes `/api` calls to Render, so the browser sees one address and the sign-in cookie stays protected. Two existing checks must be adapted for this in step 5.2.

## What the current app does today

Checked on 28 December 2026 using a separate copy with an empty temporary database. Peter's own local database was not touched.

| Checked | Result |
| --- | --- |
| 38 backend tests | All pass |
| Frontend production build | Works |
| Opening the page, signing in, staff home, ward board page | Works in the browser |
| Wards, cubicles, patient file, call, admission, discharge, nurse registration | Work (checked through the backend, not by clicking each screen) |
| Signed-out access, wrong password, and a nurse who is not approved | Refused, as they should be |
| Theatre, images, clinic, outreach visits, stock, reports | Do not exist yet |

The handoff ledger describes only Sprint 1, but the repository already goes further. We keep sign-in, staff approval, the admission history and the tests. The screens are rebuilt to match the prototype.

**Must change:**

- Patients are stored with names, ID number, birth date, contact details and next of kin. These fields are kept for invented data in the demo, and hidden and locked for real use.
- A file number is compulsory. Your decision is that neither number is required.
- A call belongs to one doctor. It must be shared.

## Images on operations: the design

| Topic | Plan |
| --- | --- |
| Allowed | JPG, PNG, WebP, up to 10 MB before shrinking. HEIC from iPhones is converted where the browser can; otherwise a clear message appears. |
| Shrinking | On the phone, before upload: at most 1600 pixels on the long side, plus a small preview. This saves mobile data. |
| Privacy | Location and camera details are removed on the phone and again on the server. A warning about faces, tattoos, name bands and names on X-rays appears before each upload. The app cannot reliably detect these itself. |
| Storage | Private storage outside the database. For the fictional demo, Cloudflare R2 is the cheapest suitable option found: 10 GB free, then $0.015 per GB a month. It has no African storage location, so it is not proposed for real patients. |
| Access | Only approved doctors of that department in that hospital, through links that expire within minutes. Nurses never. |
| Weak connection | Previews load first. An interrupted upload can be retried without a duplicate. |
| Replace or delete | A reason is required and the history is kept. |
| Where shown | Operation record, patient card, and the case report when a doctor ticks an image. |
| Phases 1 to 4 | Images stay in the browser and are labelled fictional. |

## Hospital separation: the design

There are three layers. The backend checks approved membership on every request. Records can only link to records of the same hospital. PostgreSQL row-level security refuses other hospitals' rows, even if the program has a mistake. A test tries every address in the app as a Hospital A user against Hospital B's records, and fails if a new address is left out.

## Your rules, and what is still unclear

| Rule | Understood as | Unclear |
| --- | --- | --- |
| Isolation | Access comes only from an approved membership, never from the address. | Nothing |
| Doctor | Sees and works with every patient in their hospital. | Nothing |
| Administrator | A doctor who also manages users, lists, holidays, calls and stock approval. | Nothing |
| Nurse | Clinic, stock and their statistics only. | Nothing |
| Oversight | Room is left in the design. It gives no access now. | Totals only, or patient rows? Not needed yet. |
| Surgeon activity | Only that surgeon and the administrator. General reports therefore do not list operations by surgeon. | Nothing |
| Connections | 42 connections, listed in the [connection table](11_sync_matrix.md) and each tested. | Nothing |
| Reports | Calculated. Only clinic daily figures are typed. Challenges and improvement text are written comments, not figures. | Your corrections to the [diagnosis list](14_diagnosis_list.md). |

## Prototype parts that cannot or should not be copied exactly

| Prototype | What we do instead |
| --- | --- |
| Images disappear on refresh. | Stored in the browser first, then privately on the server. |
| One free-text surgeon, one procedure, one diagnosis. | A surgeon from the list plus assistants, several procedures, several injuries. The forms will look slightly different. |
| Cancelling an operation just returns the patient to care. | The patient stays in the ward and goes back to Awaiting operation, with the cancellation counted. |
| Totals-only historical calls. | Left out. |
| Several call types and several open calls. | One continuous daily call. After 08:00 the old one stays open only to finish entries. |
| Stocktake changes the balance at once. | Waits for approval. |
| Adds ward averages together. | Removed. |
| Counts calendar days. | Counts full 24-hour periods. |
| After hours is before 07:30 or from 16:00. | 16:00 to 08:00, plus weekends and public holidays. |
| Anyone can change setup. | Doctors manage wards, cubicles and stock lists. Super users manage the rest. |
| Bookings can be postponed. | Removed. Done, cancelled or awaiting. |
| PowerPoint tool is loaded from another website. | Included in the app. |
| "Today" uses London-based time, so it is wrong between midnight and 02:00. | South African time everywhere. |

## Running costs

**The working demo can run for $0.** Prices were checked on 28 December 2026, in US dollars. None of the paid features is essential for a prototype with invented data. Paying removes these limits:

| Free plan limit | What you notice | How we work around it | To remove it |
| --- | --- | --- | --- |
| The Render service sleeps after 15 minutes without use | The first visitor waits about a minute | Open the app a few minutes before the demo | $7 a month |
| The Render database expires 30 days after it is made | It must be made at the right time | Make it on or after 17 January 2027, so it lasts past the demo week | $6 a month, plus $0.30 per GB |
| Only one free Render database at a time | The old demo database must be gone first | It expires on 24 January, or is deleted earlier with your yes | Same as above |
| No database backups | Demo data could be lost | It is invented and can be reloaded. We also keep our own copy | Same as above |
| Vercel's free plan is for personal or non-commercial use | Fine for a trial. Unclear for a hospital, and not for a commercial product | Ask Vercel before wider use | About $20 a month |
| Image storage is free up to 10 GB | Enough for a demo | None needed | $0.015 per GB a month |

**Suggestion:** stay free. If you want no waiting on the day, pay the $7 for February only.

**Render has no region in Africa.** That is fine for invented data. Before the first real patient, the app moves to a local server with paid backups.

## Main risks

1. **Real patient data and the law.** POPIA treats health information as special, and section 72 limits sending it abroad. This plan reaches a demo with invented data, not permission for real use. The move to a local server is not in this plan and still has to be priced.
2. **Time before February.** The answers added work: a detailed admission form, case reports, the outreach backlog, a larger set of data fields, open sign-up and a national hospital list. About six weeks remain. Gate 4 is the fallback.
3. **Personal details creeping in.** The demo has open identity fields and open sign-up. It accepts only names starting with Demo and numbers starting with 000, but staff could still type real details in free text. A notice on every page says invented data only.
4. **Differences between documents.** The prototype, Ben's requirements and your decisions disagree in places. The newest decisions win, and the gates are there to catch a wrong reading.
5. **Images and weak connections.** Software cannot reliably spot a face or a name in a picture, and uploads may fail on hospital networks. Staff behaviour remains part of the protection.

Also watch: Render did not deploy by itself after the last merge. Step 5.2 also reviews who can reach the database. The repository is public.

## Sources

- [Render prices](https://render.com/pricing.md), [Render regions](https://render.com/docs/regions), [Render free plan limits](https://render.com/docs/free)
- [Vercel fair use](https://vercel.com/docs/limits/fair-use-policy), [Vercel terms](https://vercel.com/terms), [Vercel regions](https://vercel.com/docs/regions)
- [R2 prices](https://developers.cloudflare.com/r2/pricing/), [R2 locations](https://developers.cloudflare.com/r2/reference/data-location/)
- [POPIA section 72](https://popia.co.za/section-72-transfers-of-personal-information-outside-republic/), [POPIA section 32](https://popia.co.za/section-32-authorisation-concerning-data-subjects-health-or-sex-life/)
- **Correction:** the first version of this plan listed the [health information regulations of 6 March 2026](https://www.gov.za/sites/default/files/gcis_document/202603/54268gon7198.pdf) as a risk. Their scope names insurers, medical schemes, managed healthcare organisations, administrative bodies, pension funds and employers. It does not name hospitals. This still needs a legal check.
