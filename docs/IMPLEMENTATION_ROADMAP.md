# KalaSetu AI — Implementation Roadmap (Order of Work)

Principle: **finish and test each major component before starting the next.**
Do not start all ten simultaneously.

| # | Component | Prototype status (this repo) | Production step | Tested by |
|---|-----------|------------------------------|-----------------|-----------|
| 1 | Existing six-agent SuperFlow integration | Full pipeline executes in-browser (brief → matching → quotation → approval → execution → impact) mirroring the deployed Lyzr SuperFlow; no API key in browser | Server-side Lyzr API call from `backend/lyzr_client.py` (key in env only) | Workflow Integration panel + live agent log |
| 2 | Supabase database & authentication | Schema designed (artists, bookings, payments, verifications, audit_log); demo state in browser | Supabase Postgres + row-level security + role-based auth (artist / organiser / Saathi / admin) | Schema review; auth role matrix |
| 3 | Artist registry & verification | Sample registry + verification workflow (self-declared → Saathi review → community endorsed → document checked) | Real registry, document checks, Saathi field verification | Admin console verification queue |
| 4 | Matching engine improvement | Live weighted explainable engine (8 criteria, total 100, per-criterion breakdown + reasons) | Learn weights from booking outcomes | Ranking changes with brief; test panel |
| 5 | Quotation & booking lifecycle | Live: transparent quote, approval gate, Pending/Approved/Rejected/Cancelled/Completed, duplicate + conflict protection | Persisted lifecycle with notifications | Lifecycle guard tests |
| 6 | Payment tracking | Simulated gateway with references, failure/retry, reconciliation ledger incl. refunds | Real UPI gateway with webhook verification | Reconciliation totals check |
| 7 | Multilingual voice functionality | Guided onboarding + Saathi demo phrases (Kannada/Hindi/English/Telugu), structured extraction | Full vernacular speech models + IVR/WhatsApp voice | Extraction confidence flow |
| 8 | Failure recovery | Artist-decline rescue re-match, partial-payment escalation, cancellation + refund, no-match alternatives | Automated rescue with real artist notifications | Rescue/escalation demos |
| 9 | Admin & impact dashboards | Live session-data dashboard, admin console, disputes, audit trail | Multi-district analytics from database | Session metrics update from real bookings |
| 10 | Security, mobile & end-to-end testing | In-page E2E test panel (real assertions), mobile-verified, privacy/consent/data-deletion | Pen-test, auth hardening, CI test suite | Test panel pass/fail report |

## Field validation — important gap to close

Interviews with real folk artists and organisers are **still pending** and are
the most important gap. Plan: interview folk troupes and festival organisers
in Karnataka; test voice onboarding and the booking task end-to-end; measure
task completion, time-to-book, trust in the 5% buyer-paid fee, and payment
confidence. Feedback capture is built into the prototype; no validation is
claimed until these interviews are done.
