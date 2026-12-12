# KalaSetu AI — Tech4Bharat Submission Pack (PS 7.2)

Team: **pioneer pixels** — Sanjana T D (leader), Arya Yaligar, G Vajresh Shenoy, Sanika
Mentor: Dr Archana J R (approval required before submitting)
Deadline: Sunday 13 Dec 2026

## Links to submit
- **Working prototype:** https://arya123-sudo.github.io/kalasetu-ai/
- **Repository:** https://github.com/arya123-sudo/kalasetu-ai
- **Lyzr SuperFlow (6 agents + orchestrator):** https://studio.lyzr.ai/superflow/d02471c2-3008-4186-902f-f8d18027b011
- Implementation roadmap: `docs/IMPLEMENTATION_ROADMAP.md`

## Copy-paste description
KalaSetu AI is a voice-first booking-to-payment platform connecting folk
artists and heritage hosts with event organisers. Artists onboard by voice
with Saathi facilitator support; organisers submit an event brief and six AI
agents (Saathi Onboarding, Profile Intelligence, Event Intelligence, Artist
Matching, Quotation & Agreement, Execution & Impact Tracking, coordinated by
an Orchestrator) run the case end-to-end: explainable weighted matching,
transparent quotation with a 5% buyer-paid platform fee (artist receives the
full fee), human approval before money moves, booking lifecycle, payment
reconciliation, failure recovery (artist-decline rescue, partial-payment
escalation, cancellation + refund), admin/verification console, audit trail
and impact dashboard. The prototype executes the full pipeline in-browser and
includes a live Lyzr SuperFlow connector (runtime API key, never embedded).
Sample artists and simulated payments are clearly labelled, as Tech4Bharat
rules require for sandboxed integrations.

## Live agent evidence (12 Dec 2026)
- API connection verified; workflow "KalaSetu End-to-End Booking Workflow" found.
- Live run executed Saathi Onboarding, Profile Intelligence and Event
  Intelligence on Lyzr, resolved the clarification approval gate and reached
  Prepare Matching Context; Artist Matching then returned 402 (workspace
  credits exhausted). Top up credits to complete Matching → Quotation →
  Execution → Impact live; in-browser engine is the full fallback.

## 2-minute demo script
1. Hero → "Start 2-Minute Demo" guided tour.
2. Event brief → weighted matching (Lakshmi 96.8/100, per-criterion breakdown).
3. Quotation ₹15,000 + ₹750 = ₹15,750, split ₹7,875/₹7,875 → approval gate.
4. Simulated payment with reference + reconciliation ledger → tracker → receipt.
5. Workflow Integration diagram → Run Workflow; Lyzr connector panel.
6. Admin console, audit trail, test panel (13/13), roadmap, honest limitations.

## Honest limitations
Sample/seed artists; simulated payments and refunds; self-declared
verification (no document checks yet); no persistent database or production
auth yet (Supabase schema designed); language support is demo-phrase level;
field validation with real artists/organisers not done yet (pilot plan in
prototype); Lyzr live completion pending credit top-up.

## Pre-submit checklist
- [ ] Mentor Dr Archana J R approval received
- [ ] 5 SuperFlow screenshots from existing runs attached (no new test runs)
- [ ] Deck version on HackCulture confirmed (v3, 15 slides is latest known)
- [ ] Team leader submits via Event Dashboard with prototype link above
- [ ] Lyzr credits topped up if live demo planned; API key rotated after sharing
