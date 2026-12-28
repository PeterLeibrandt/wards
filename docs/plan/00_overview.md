# Build plan: overview

Ward Operations Dashboard. Written 28 December 2026. **Nothing here has been built yet.** Building starts only when Peter approves this plan.

## The plan in numbers

| | |
| --- | --- |
| Steps | **25** |
| Step prompts to paste | **25** (one per step, exact text in the phase files) |
| Review gates | **7** (one short approval message each) |
| Claude Code's working time | **about 9 to 13.5 hours** |
| Peter's time | **about 12 to 17 hours** |

These are estimates. They leave out waiting for accounts, decisions or approvals, and any new requests. Peter's hours are mostly testing.

| Phase | What you can click at the end | Steps | Claude Code | Peter |
| --- | --- | --- | --- | --- |
| [1. App frame and ward board](01_shell_and_ward_board.md) | Ward board, admission, transfer, discharge | 5 | 1.5 to 2.5 h | 2 to 3 h |
| [2. Theatre, images and calls](02_theatre_images_calls.md) | Operations, images, shared calls, handover | 3 | 1.5 to 2 h | 2 to 3 h |
| [3. Clinic, outreach and stock](03_clinic_outreach_stock.md) | The other working dashboards | 3 | 1 to 1.5 h | 1.5 to 2 h |
| [4. Reports, forms and roles](04_reports_roles_sync.md) | The whole prototype, on fictional data | 3 | 1.5 to 2 h | 2 to 2.5 h |
| [5. Database, sign-in, wards, theatre](05_database_security_wards_theatre.md) | Shared use from several devices | 4 | 1.5 to 2.5 h | 1.5 to 2.5 h |
| [6. Other dashboards on the real system](06_calls_clinic_stock_reports_live.md) | Everything on the real database | 4 | 1 to 1.5 h | 1.5 to 2 h |
| [7. Safety checks and demo](07_hardening_and_demo.md) | The rehearsed February demo | 3 | 1 to 1.5 h | 1.5 to 2 h |

Other files: [test matrix](10_test_matrix.md), [connections between dashboards](11_sync_matrix.md), [roles](12_roles_matrix.md), [decisions for Peter](13_open_decisions.md).

If February gets tight, Gate 4 is the safe fallback: every module can be shown on fictional data, in one browser. It would not yet be shared between users.

## What only Peter can do

| When | What |
| --- | --- |
| Before 1.1 | Approve this plan. Tell Ben that `build/wards-v2` is in use, so nobody changes the same files. |
| 1.1 | Create a Vercel account and allow it to see the `wards` repository. |
| 1.2 to 1.4 | Decisions 1 to 4 in [13_open_decisions.md](13_open_decisions.md). |
| 2.1 to 2.3 | Decisions 5 to 7, including the on-call form photo with no patient details showing. |
| 3.2 | Decisions 8 and 9. |
| 4.1 to 4.3 | Decisions 10 to 12. |
| 5.1 | Approve removing names and ID numbers from the existing patient table. |
| **By 23 January** | Decide what happens to the current demo database. **Render lists it as expiring on 24 January 2027.** |
| 5.2 | Approve the monthly cost, enter payment details on the provider's own site, and set the administrator password. |
| 5.4 | Create the image storage account and enter its keys in Render. Never paste keys into the chat. |
| After Gate 5 | Approve replacing the old demo on `main`. |
| 7.3 | Give the February date and attendees. |
| Before real patients | Get approval from the hospital, its Information Officer and any ethics body that applies. |
| Every gate | Test, then approve or reject. |

## Standing rules for every step

1. Read `CLAUDE.md`, the decisions documents and this plan first. The newest decisions win over older documents. Screens must look and behave like the prototype unless a decision says otherwise.
2. Use fictional data only. Never copy anything from `docs/handoff/reference/` except the column layout of the forms.
3. Work on `build/wards-v2`. Never change `main`, spend money or delete data without Peter's yes.
4. Save one commit per step with the message given in the plan, push it, and report the message.
5. Fix failing checks before reporting. Say plainly if something could not be tested.
6. Report briefly: what was built, what was checked and the result, the link, and what Peter should do next.
7. Leave the app working after every step. To undo a step, reverse its commit.
8. The backend decides who can see and do what. Hiding a button is never the protection.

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

- Patients are stored with names, ID number, birth date, contact details and next of kin. Your rule is initials only.
- A file number is compulsory. Your decision is that neither number is required.
- A call belongs to one doctor. It must be shared.

## Images on operations: the design

| Topic | Plan |
| --- | --- |
| Allowed | JPG, PNG, WebP, up to 10 MB before shrinking. HEIC from iPhones is converted where the browser can; otherwise a clear message appears. |
| Shrinking | On the phone, before upload: at most 2000 pixels on the long side, plus a small preview. This saves mobile data. |
| Privacy | Location and camera details are removed on the phone and again on the server. A warning about faces, tattoos, name bands and names on X-rays appears before each upload. The app cannot reliably detect these itself. |
| Storage | Private storage outside the database. For the fictional demo, Cloudflare R2 is the cheapest suitable option found: 10 GB free, then $0.015 per GB a month. It has no African storage location, so it is not proposed for real patients. |
| Access | Only approved doctors of that hospital, through links that expire within minutes. Nurses never. |
| Weak connection | Previews load first. An interrupted upload can be retried without a duplicate. |
| Replace or delete | A reason is required and the history is kept. |
| Where shown | Operation record, patient card, and reports only when a doctor selects an image. |
| Phases 1 to 4 | Images stay in the browser and are labelled fictional. |

## Hospital separation: the design

There are three layers. The backend checks approved membership on every request. Records can only link to records of the same hospital. PostgreSQL row-level security refuses other hospitals' rows, even if the program has a mistake. A test tries every address in the app as a Hospital A user against Hospital B's records, and fails if a new address is left out.

## Your rules, and what is still unclear

| Rule | Understood as | Unclear |
| --- | --- | --- |
| Isolation | Access comes only from an approved membership, never from the address. | Nothing |
| Doctor | Sees and works with every patient in their hospital. | Nothing |
| Administrator | A doctor who also manages users, lists, holidays, calls and stock approval. | Nothing |
| Nurse | Clinic, stock and their statistics only. | Two documents disagree on the backlog export: decision 12. |
| Oversight | Room is left in the design. It gives no access now. | Totals only, or patient rows? Not needed yet. |
| Surgeon activity | Only that surgeon and the administrator. General reports therefore do not list operations by surgeon. | Nothing |
| Connections | 40 connections, listed in the [connection table](11_sync_matrix.md) and each tested. | Outreach transfers: decision 8. |
| Reports | Calculated. Only clinic daily figures are typed. Challenges and improvement text are written comments, not figures. | Diagnosis categories: decision 10. |

## Prototype parts that cannot or should not be copied exactly

| Prototype | What we do instead |
| --- | --- |
| Images disappear on refresh. | Stored in the browser first, then privately on the server. |
| One free-text surgeon, one procedure, one diagnosis. | A surgeon from the list plus assistants, several procedures, several injuries. The forms will look slightly different. |
| Cancelling an operation just returns the patient to care. | Asks whether surgery is still needed. |
| Totals-only historical calls. | Left out. |
| Several call types and several open calls. | One continuous daily call. After 08:00 the old one stays open only to finish entries. |
| Stocktake changes the balance at once. | Waits for approval. |
| Adds ward averages together. | Removed. |
| Counts calendar days. | Counts full 24-hour periods. |
| After hours is before 07:30 or from 16:00. | 16:00 to 08:00, plus weekends and public holidays. |
| Anyone can change setup. | Administrators only, except stock lists, which doctors also manage. |
| PowerPoint tool is loaded from another website. | Included in the app. |
| "Today" uses London-based time, so it is wrong between midnight and 02:00. | South African time everywhere. |

## Running costs

Prices were checked on 28 December 2026, in US dollars. Check them again before paying.

| Item | Fictional demo | Note |
| --- | --- | --- |
| Render web service | $7 a month | The free one goes to sleep when unused, so the first visitor waits. |
| Render database | $6 a month, plus $0.30 per GB of storage | The free one is deleted 14 days after it expires and has no backups. |
| Vercel | $0, or about $20 a month | The free plan is for personal or non-commercial use. Whether a hospital project qualifies is unclear, so ask Vercel. |
| Image storage | $0 up to 10 GB | Enough for a demo. |

**Expected: about $14 a month, or about $34 if Vercel needs the paid plan.**

**Render has no region in Africa.** Its nearest is Frankfurt. That is fine for fictional data. For real patients see decision 16: Vercel, Render and R2 may not be the final home.

## Main risks

1. **Real patient data and the law.** Render and R2 cannot store data in South Africa. Section 72 of POPIA limits sending personal information abroad, and new health information regulations took effect on 6 March 2026. This plan reaches a fictional demo, not permission for real use.
2. **Time before February.** It is a large app. Slow decisions or many changes at the gates could push phases 5 to 7 past the demo. Gate 4 is the fallback.
3. **Changing the existing patient table.** Removing names and ID numbers cannot be undone once the backups are gone. It is rehearsed on a copy and needs your approval.
4. **Differences between documents.** The prototype, Ben's requirements and your decisions disagree in places. A wrong reading could affect many screens or figures. The reference month and the gates are there to catch this.
5. **Images and weak connections.** Software cannot reliably spot a face or a name in a picture, and uploads may fail on hospital networks. Staff behaviour remains part of the protection.

Also watch: the demo database expires on 24 January 2027. Step 5.2 also reviews who can reach the database. Render did not deploy by itself after the last merge. The repository is public.

## Sources

- [Render prices](https://render.com/pricing.md), [Render regions](https://render.com/docs/regions), [Render free database expiry](https://render.com/changelog/free-postgresql-instances-now-expire-after-30-days-previously-90)
- [Vercel fair use](https://vercel.com/docs/limits/fair-use-policy), [Vercel terms](https://vercel.com/terms), [Vercel regions](https://vercel.com/docs/regions)
- [R2 prices](https://developers.cloudflare.com/r2/pricing/), [R2 locations](https://developers.cloudflare.com/r2/reference/data-location/)
- [POPIA health regulations in force](https://www.moonstone.co.za/new-popia-regulations-on-health-information-now-in-force/), [transfers outside South Africa](https://www.michalsons.com/focus-areas/privacy-and-data-protection/transfers-of-personal-information-outside-south-africa). I read search summaries of these, not the regulations themselves, so they need a legal check.
