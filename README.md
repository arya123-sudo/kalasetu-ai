# KalaSetu AI

**Voice-first booking-to-payment platform for folk artists**
Team: pioneer pixels (Arya Yaligar, Sanjana T D, G Vajresh Shenoy, Sanika) — GAVS Hackathon (Tech4Bharat), Prototype Development stage, due 13 Dec 2026.

Live demo: open `index.html` (GitHub Pages) — works on phone, no server needed.

## What the prototype does
- **Artist voice onboarding** — tap the mic, speak in Kannada / Hindi / English, get an artist profile without typing. Demo phrases included for judges.
- **8 seed Karnataka folk artists** — Dollu Kunitha, Yakshagana, Veeragase, Pata Kunitha, Karaga — at Rs 500–2,000 per programme (range from the Deshi Dhol study cited in our deck).
- **Buyer matching** — college festivals as anchor buyer; match score % with an explained reason for every artist.
- **Booking** — buyer-paid 5% platform fee shown as a full breakdown (e.g. Rs 15,000 → Rs 750 fee).
- **Simulated UPI payment** — with a downloadable receipt and a My Bookings list.
- **Saathi dashboard** — human verification queue (Saathi = local facilitator who verifies artists). Saathi incentive: Rs 200 / verified onboarding + Rs 150 / first completed booking.
- **6 agents + orchestrator** shown in the app; 4 of 6 live in this MVP, the rest after the first 50 paid bookings (as stated in our deck v3).

Problem numbers (from deck v3, cited): artists earn Rs 500–2,000 per programme, ~40% tourism leakage, 73-day average payment wait. KalaSetu carries a booking all the way to money received — not just discovery.

## Run it
- **Demo (no install):** open the GitHub Pages link / `index.html` in Chrome. Mic needs Chrome + mic permission; demo phrases work everywhere.
- **Backend (optional, FastAPI mirror of the demo data):**
  ```
  cd backend
  pip install fastapi uvicorn
  uvicorn main:app --reload --port 8000
  ```
  Endpoints are documented in `docs/API_CONTRACT.md`.

## Work split
See `docs/WORK_SPLIT.md` — backend/agents side and frontend side, one repo.

## Status
Prototype for GAVS judging. Payments are simulated; no real money moves. Validation with real artists/organisers is in progress — nothing here claims completed field validation.
