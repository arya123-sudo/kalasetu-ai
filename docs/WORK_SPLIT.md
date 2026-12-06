# KalaSetu Prototype — Work Split
Deadline: 13 Dec 2026 | Team: pioneer pixels (Arya, Sanjana T D, G Vajresh Shenoy, Sanika)
Mentor approval needed before submit: Archana J R

## How we collaborate (2 sides, 1 repo)
- **Side A — Arya + Muse (this chat):** Backend, agents, voice logic, booking/payment flow
- **Side B — Friend in Live Share:** Frontend UI, design, screens, testing from user perspective
- **Common ground:** ONE GitHub repo. Both sides push here. Live Share = live editing, GitHub = permanent copy.
- Muse does NOT have a Live Share link to give — Live Share links are only created by the host in VS Code. Muse's shareable access is the GitHub repo.

## Side A — Arya + Muse
- [ ] FastAPI backend: /artists, /match, /bookings, /payments
- [ ] Voice onboarding: Speech-to-text (Web Speech API) -> artist profile extraction
- [ ] Matching agent: explainable match (art form, region, budget, date)
- [ ] Booking agent: fee breakdown, buyer-paid 5% fee, Rs 510 contribution model on Rs 15,000
- [ ] Payment simulation + booking confirmation record
- [ ] Seed data: 8-10 folk artists, 1 region cluster, college festival buyers

## Side B — Friend (Live Share)
- [ ] Landing + Artist onboarding screen (big mic button, Kannada/Hindi/English toggle)
- [ ] Buyer screen: post event form + matched artists cards with match reason
- [ ] Booking confirmation screen: price breakdown, receipt look
- [ ] Saathi dashboard view: pending verifications list
- [ ] Mobile-first check, screenshots for final deck/submission

## Rules so we don't overwrite each other
- Side A edits only `backend/` — Side B edits only `frontend/`
- Shared contract in `docs/API_CONTRACT.md` — change it together first
- Push to GitHub at end of every Live Share session
