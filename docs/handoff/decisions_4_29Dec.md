# Decisions 4: after the plan review

29 December 2026. Given by Peter. **This document wins over decisions_1, 2 and 3, the prototype and the project rules where they differ.**

## The app is also a data collection tool

- It must collect detailed orthopaedic data at every stage: admission, ward stay, before, during and after the operation, and follow-up. This is for later study of fracture types as well as for running the unit.
- Nothing recorded by the original prototype may be lost. The complete list is in [15_data_fields.md](../plan/15_data_fields.md).
- Every clinical field is visible on the form. Only initials, sex, age, ward and arrival time stop a card from being saved. (The screen specification asks for more. See the [specification check](../plan/16_spec_check.md).) The rest can be completed while the patient is admitted.

## Editing and discharge

- Doctors looking after the patient edit the card while the patient is in hospital. The head of the unit, who is the super user, checks that it is complete before discharge.
- After discharge the card is locked for **everyone, including the super user**. Only follow-up notes, post-operative notes and their images can be added, normally at the clinic. This replaces the super user correction in decisions_3. It can be added later if needed.
- Length of stay starts when Orthopaedics accepts the patient. A move to another ward does not end it. It ends at discharge or transfer to another hospital.

## Outreach

- The **Bed confirmed** button is removed. Outreach only puts the patient on the outreach backlog.
- The patient becomes an expected arrival when the **doctor on call** has discussed and accepted them. They are admitted when they arrive.

## Calls

- Someone is always on call from 08:00 to 08:00. The team should close the call before 10:00. If not, it closes automatically at 10:00 and the super user checks and completes it.

## Sign-up

- Email and password, with the password typed twice. A link sent to the email address confirms it and leads back to the sign-in page. No authenticator app and no 6-digit code.
- Anyone can sign up free and create a hospital. The person who creates it becomes its first super user. Peter does not approve each one.
- A short setup follows: hospital, wards, cubicles, hospitals that transfer in, hospitals to transfer out to.
- **Reading:** creating a hospital gives access only to that new, empty one. To join a hospital already in the app, its super user must accept the person.

## Identity fields

- In the demo, the fields under **More options** (name, ID number, birth date, address, contact numbers, next of kin) are available, with invented data.
- Before the first real deployment they are hidden and locked, and the app moves to the local server. Both are on the go-live checklist, not in the way of the demo.
- **Reading:** one backend setting controls this. It is off unless the demo switches it on. In the demo, names must start with "Demo", and ID and phone numbers with 000, so a real patient cannot be entered by accident. Identity fields stay out of reports, lists and exports.
