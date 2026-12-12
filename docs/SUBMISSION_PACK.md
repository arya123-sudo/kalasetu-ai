# KalaSetu AI — Tech4Bharat Submission Pack (PS 7.2)
_Updated 12 Dec 2026 (afternoon build) — supersedes the version in `docs/SUBMISSION_PACK.md`, which still says "top up credits" and test panel 13/13._

Team: **pioneer pixels** — Sanjana T D (leader), Arya Yaligar, G Vajresh Shenoy, Sanika
Mentor: Dr Archana J R (approval required before submitting)
Deadline: Sunday 13 Dec 2026 (exact cutoff time unconfirmed)

## Links to submit
- **Working prototype:** https://arya123-sudo.github.io/kalasetu-ai/
- **Repository:** https://github.com/arya123-sudo/kalasetu-ai
- **Prototype screenshots:** `docs/screenshots/` in the repo (refresh to the afternoon layout before submitting)
- **Lyzr SuperFlow (6 agents + orchestrator):** https://studio.lyzr.ai/superflow/d02471c2-3008-4186-902f-f8d18027b011
- Implementation roadmap: `docs/IMPLEMENTATION_ROADMAP.md`

## Copy-paste description
KalaSetu AI is a voice-first booking-to-payment platform connecting folk
artists and heritage hosts with event organisers. Artists onboard by voice
with Saathi facilitator support — the prototype has a real browser
speech-recognition voice path (Kannada `kn-IN` by default; Hindi, Telugu and
English selectable) for onboarding and artist search, with an honest typed
fallback where the browser or microphone is unsupported. Organisers submit an
event brief and six AI agents (Saathi Onboarding, Profile Intelligence, Event
Intelligence, Artist Matching, Quotation & Agreement, Execution & Impact
Tracking, coordinated by an Orchestrator) run the case end-to-end: explainable
weighted matching, transparent quotation with a 5% buyer-paid platform fee
(artist receives the full fee; e.g. ₹15,000 + ₹750 = ₹15,750, split
₹7,875/₹7,875 advance/balance), human approval before money moves, an
artist-side accept/decline view, a simulated escrow state ("advance held in
escrow — released after organiser confirms performance"), booking lifecycle,
payment reconciliation, failure recovery (artist-decline rescue,
partial-payment escalation, cancellation + refund), admin/verification
console, audit trail and impact dashboard. Organisers can also add a heritage
guide to the same booking — the guide arranges food, accommodation, local
transport and sightseeing as a transparent separate line item (e.g. ₹15,000
artist + ₹2,000 guide + ₹850 fee = ₹17,850; artist fee untouched). The
prototype executes the full pipeline in-browser (in-page test panel 20/20
PASS) and includes a live Lyzr SuperFlow connector behind an Advanced/Dev
toggle (runtime API key, never embedded). Sample artists/guides and simulated
payments/escrow are clearly labelled, as Tech4Bharat rules require for
sandboxed integrations.

## Live agent evidence (12 Dec 2026)
- API connection verified; workflow "KalaSetu End-to-End Booking Workflow" found.
- Live run executed Saathi Onboarding, Profile Intelligence and Event
  Intelligence on Lyzr, resolved the clarification approval gate and reached
  Matching; Matching then returned 402 — the 100 credits Tech4Bharat gave the
  team are exhausted. **No credit top-up is planned and no further spending is
  needed for this submission:** the evidence is the SuperFlow screenshots from
  the existing runs plus the prototype's in-browser six-agent execution.
- Rotate/regenerate the shared Lyzr API key after submission.

## 2-minute demo script
1. Hero → "Start 2-Minute Demo" guided tour (judges land on the clean phone
   demo; dev panels stay behind the Advanced/Dev toggle).
2. Voice search in Kannada (or typed Kannada) → weighted matching with
   per-criterion breakdown.
3. Quotation ₹15,000 + ₹750 = ₹15,750, split ₹7,875/₹7,875 → approval gate →
   artist accept/decline view → escrow-held advance.
4. Optional: add a heritage guide (food, stay, transport, sightseeing) →
   ₹17,850 total on the receipt.
5. Simulated payment with reference + reconciliation ledger → tracker →
   receipt; export/import case file shows the story survives a device switch.
6. Advanced/Dev toggle → Workflow Integration diagram, Lyzr connector, admin
   console, audit trail, test panel (20/20), roadmap, honest limitations.

## Honest limitations
Sample/seed artists and guides; simulated payments, escrow and refunds;
self-declared verification (no document checks yet); no persistent database or
production auth yet (Supabase schema designed; export/import case JSON is the
interim portability path); voice recognition is real browser speech-to-text but
extraction/conversation is keyword/demo-phrase level, not full
Kannada/Telugu/Hindi dialogue; field validation with real
artists/organisers not done yet (pilot plan in prototype); Lyzr live run
reached Matching before the provided credits ran out — full live completion is
not claimed.

## Pre-submit checklist
- [ ] Mentor Dr Archana J R approval received
- [ ] 5 SuperFlow screenshots from existing runs attached (no new test runs, no credit top-up)
- [ ] Prototype screenshots refreshed to the afternoon layout (voice, escrow, artist view, heritage guides) in repo + submission attachments
- [ ] Deck version on HackCulture confirmed (v3, 15 slides is latest known) and deck does not contradict the final prototype: 5% buyer-paid fee, real agent names, no field-validation claim, no full-live-Lyzr claim; add voice/escrow/heritage-guide points if slides are edited
- [ ] Team leader submits via Event Dashboard with prototype link above
- [ ] Lyzr API key rotated after submission
