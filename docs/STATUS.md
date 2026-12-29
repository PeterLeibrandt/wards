# Status

**Read this first.** It is updated at the end of every step, in the same commit. Last updated: 29 December 2026.

| | |
| --- | --- |
| **Current step** | 1.2 is finished. 2 of 25 steps are done. |
| **Finished last** | 1.2: fictional patients, staff and wards, one doorway for all data, and the Reset button |
| **Being built next** | 1.3: tabs, wards, cubicles and hospital lists. Waiting for Peter's go-ahead. |
| **Next review gate** | Gate 1, after step 1.5 |
| **Shared link** | https://wards-demo-2fps.onrender.com (the first visit can take a minute) |

## Peter: test or decide

- [ ] Test step 1.1 on a phone: the banner is at the top and nothing runs off the side.
- [ ] Test step 1.2: press **Reset demo data**, then **Go back** (nothing changes), then again with **Confirm** (a message says the data was restored).
- [ ] By Gate 1: correct the [diagnosis list](plan/14_diagnosis_list.md) and the [field list](plan/15_data_fields.md).
- [ ] By 15 January 2027: the exact day of the show-and-tell in February, and who attends.
- [ ] Before 24 January 2027: agree what happens to the demo database, which Render removes after that date. Nothing in the new app depends on it yet.

## Known problems

- **No sign-in on the shared link.** The new screens replaced the first demo. Sign-in returns in step 5.2.
- **Changes stay in one browser.** Peter and Ben do not see each other's changes until phase 5.
- **"Today" in the fictional data is the day of the last reset.** Press **Reset demo data** to bring yesterday's and tomorrow's operations up to date.
- **The field list has not been compared with the Oxford/UCT study forms.** We do not have them.
- **The original prototype file is not on GitHub.** It is kept on Peter's computer, in `docs/handoff/`. The screen specification describes the same screens.

## Steps

| Step | What | State |
| --- | --- | --- |
| 1.1 | Workspace, tests and shared look | Done, 29 December |
| 1.2 | Fictional data and data layer | Done, 29 December |
| 1.3 | Tabs, wards, cubicles, hospital lists | Next |
| 1.4 | Ward board, admission, diagnosis | |
| 1.5 | Transfers, discharge, closed records, photos. **Gate 1** | |
| 2.1 to 2.3 | Theatre, operation images, calls. **Gate 2** | |
| 3.1 to 3.3 | Clinic, outreach, stock. **Gate 3** | |
| 4.1 to 4.3 | Reports, downloads, roles. **Gate 4** | |
| 5.1 to 5.4 | Database, sign-in, wards and theatre for real. **Gate 5** | |
| 6.1 to 6.4 | Other dashboards for real. **Gate 6** | |
| 7.1 to 7.3 | Safety checks and rehearsal. **Gate 7** | |

## Continuing in a new chat, or as Ben

1. Get the latest `main`. Tell each other which step you are working on.
2. Read, in this order: this page, `CLAUDE.md`, the [plan](plan/00_overview.md), the newest [decisions](handoff/decisions_6_29Dec.md), then the phase file for the next step.
3. If documents disagree, the newest decisions win. The order is in the [specification check](plan/16_spec_check.md).
4. To start a new chat, paste: `Read docs/STATUS.md and continue with the next step of the plan.`
5. Build on a new branch. When the checks pass, merge it into `main`, confirm that the shared link updated, and update this page in the same commit.

**Rules that never change:** invented data only, no passwords or `.env` files on GitHub (it is public), and Peter's yes before spending money or deleting data.

## Where things are

| Place | What |
| --- | --- |
| `frontend/src/ui/` | Shared look: colours, buttons, fields, pop-ups, warnings |
| `frontend/src/rules/` | Shared rules: South African time, age groups, "Other needs text" |
| `frontend/src/data/index.js` | The only doorway screens may use for data |
| `frontend/src/data/mock/*.json` | The fictional records |
| `frontend/src/screens/` | The new screens |
| `frontend/src/legacy/` | First demo's screens, kept for step 5.2 |
| `backend/` | FastAPI and database: sign-in, staff approval, first ward records |
| [data-dictionary.md](data-dictionary.md) | Draft of the database, in plain language |

## Running the checks

| Check | Where | Command |
| --- | --- | --- |
| Rules and data (19 tests) | `frontend` | `npm test` |
| Screens (16 tests, computer and phone size) | `frontend` | `npm run test:screens` |
| Backend (38 tests) | `backend` | `python -m unittest discover -s tests` |

GitHub runs all three after every push to `main`.
