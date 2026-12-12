<div align="center">

# 🎭 KalaSetu AI

### *From local talent to lasting opportunity.*
**Voice. Trust. Paid.**

**A voice-first booking-to-payment platform for folk artists and heritage hosts**

[![Live Demo](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-0a1f44?style=for-the-badge)](https://arya123-sudo.github.io/kalasetu-ai/)
[![Tech4Bharat 2026](https://img.shields.io/badge/Tech4Bharat%202026-Problem%20Statement%207.2-f5a623?style=for-the-badge)](https://www.thegavshackathon.com/challenges)
[![Prototype](https://img.shields.io/badge/Status-Working%20Prototype-2e7d32?style=for-the-badge)](#-honest-status--limitations)

**Team pioneer pixels** · Sanjana T D (Team Leader) · Arya Yaligar · G Vajresh Shenoy · Sanika
Acharya Institute of Technology, Bengaluru

</div>

---

## 🌐 Live Demo

**▶ [Open the working prototype](https://arya123-sudo.github.io/kalasetu-ai/)** — no install, works on phone and desktop.

Tap **"▶ Start 2-Minute Demo"** for a guided tour: discover artists → transparent quote → human approval gate → simulated advance payment → booking tracker → receipt → Saathi voice assistant → AI agent architecture → business model & impact.

## 📸 Screenshots

| Hero | Phone App |
|---|---|
| ![Hero](docs/screenshots/01-hero.jpg) | ![Phone App](docs/screenshots/02-phone-app.jpg) |

| Workflow Integration | Connect 6 Agents (Lyzr Live) |
|---|---|
| ![Workflow Integration](docs/screenshots/03-workflow-integration.jpg) | ![Lyzr Connector](docs/screenshots/04-lyzr-connector.jpg) |

| Six AI Agents | Organiser Dashboard |
|---|---|
| ![Six Agents](docs/screenshots/05-six-agents.jpg) | ![Dashboard](docs/screenshots/06-dashboard.jpg) |

| Implementation Roadmap | Impact & Business Model |
|---|---|
| ![Roadmap](docs/screenshots/07-roadmap.jpg) | ![Impact](docs/screenshots/08-impact-business.jpg) |

| Heritage Guides Interface | |
|---|---|
| ![Heritage Guides](docs/screenshots/09-heritage-guides.jpg) | Places, local guides, events and Perform with us — Karnataka, after the lamps come on. |

## 🎯 The Problem

> *Talent should never remain undiscovered because opportunity never reached the village.*

India's folk artists — Dollu Kunitha drummers, Yakshagana performers, Veeragase dancers, storytellers, heritage guides — hold centuries of living culture, yet most remain invisible to the people who would happily pay to book them.

| Reality today (cited in our pitch deck) | What it means |
|---|---|
| Artists earn **₹500–₹2,000 per programme** | Skilled performers priced like casual labour |
| **~40% tourism leakage** | Money meant for local culture leaves the local economy |
| **73-day average payment wait** | Artists perform today, get paid months later — if at all |
| Discovery runs on word-of-mouth & middlemen | No profile, no ratings, no price transparency, no recourse |

Existing platforms solve *discovery*. Nobody carries a rural artist's booking **all the way to money received** — in their own language, without typing.

## 💡 The Solution

KalaSetu AI is a **voice-first, booking-to-payment platform** built for low-literacy, vernacular-first users on entry-level phones:

1. **🎙️ Voice onboarding** — Artists create a profile by speaking (Kannada / Hindi / English / Telugu demo phrases), assisted by **Saathi** facilitators where needed. No forms, no typing.
2. **🔍 Explainable matching** — Organisers discover artists by event, art form, region and budget, with a transparent match score and a human-readable reason for every recommendation.
3. **🧾 Transparent quotation** — Every quote shows the full breakdown. The **5% platform fee is paid by the buyer on top** — the artist always receives their full fee.
4. **✅ Human approval gate** — No money moves until the organiser explicitly agrees to the quote.
5. **💸 50/50 payment flow** — 50% advance to confirm, 50% balance after performance, tracked stage-by-stage until **Paid** and **Reviewed**.
6. **🛟 Failure recovery** — Artist declines? The workflow re-matches with real alternatives. Partial payment? It escalates with the exact outstanding amount — it never silently restarts or mislabels the case.

### Worked example (verified in the prototype & agent workflow)

```
Artist fee (paid in full to the artist)     ₹15,000
Platform fee — 5%, paid by the buyer            ₹750
─────────────────────────────────────────────────────
Total payable by organiser                   ₹15,750
  50% advance to confirm                       ₹7,875
  50% balance after performance                ₹7,875
```

## 🤖 Agentic AI Architecture

The booking workflow is powered by **6 specialised AI agents + an Orchestrator**, deployed as a live multi-agent workflow on **Lyzr SuperFlow** (the web prototype in this repo is the working front-end that illustrates it):

| Agent | Responsibility |
|---|---|
| **Saathi Artist Onboarding** | Conversational voice onboarding; extracts a structured artist profile from speech |
| **Profile Intelligence** | Validates and enriches artist profiles; flags missing or inconsistent details |
| **Event Intelligence** | Understands the organiser's event brief; asks clarifying questions when details are missing |
| **Artist Matching** | Explainable scoring — art form 40 · specialisation 20 · group size 15 · availability 15 · location 10 |
| **Booking Quotation & Agreement** | Transparent quote with buyer-paid 5% fee; supports organiser counter-offers and revised quotes |
| **Booking Execution & Impact Tracking** | Advance/balance tracking, payment-status handling, feedback, and impact summary |
| **Orchestrator** | Routes every case through the agents, approval gates, and rescue paths (artist decline, event cancellation, partial payment) |

**Verified workflow behaviour** (real runs, demo data): happy-path booking to fully-paid with feedback · quotation revision ₹15,000 → ₹14,000 · artist-decline rescue with re-match · event-cancellation handling · partial-payment escalation with exact outstanding amount · overpayment detection and clamping.

## 📱 What's in the Prototype

- **Poster-matched interface** — deep navy & gold identity, temple-skyline artwork, phone-app experience inside the page
- **Discover** — search + category tiles (Folk Music, Dance, Storytelling, Heritage Guide), 8 labelled sample Karnataka artists
- **Artist profiles** — art form, languages, group size, duration, availability, sample ratings, verification status
- **Booking quote → approval → simulated UPI advance → 10-stage tracker → downloadable receipt**
- **Saathi voice assistant** — glowing mic interface, native-script greetings, suggestion chips, typed/demo-phrase fallback (never depends on microphone permission)
- **Artist voice onboarding** — speak or tap a demo phrase, profile is created live
- **Organiser dashboard** — bookings, revenue, top artists, trends (clearly labelled demo/target figures)
- **Failure-recovery demos** — rescue re-match and partial-payment escalation, visible in the tracker
- **Reset Demo** + refresh-safe demo state, so judges can replay the flow any number of times

## 💼 Business Model & Impact Targets

- **Revenue:** 5% platform fee per booking, paid by the buyer — artists keep 100% of their fee, removing the #1 adoption barrier
- **Anchor buyers:** college festivals, cultural events, weddings, tourism & heritage experiences
- **Assisted model:** Saathi facilitators onboard and support artists locally, earning per verified onboarding and first completed booking
- **60-day target:** 30–50 artists onboarded · 25 completed bookings
- **Impact:** higher and faster artist income, preserved folk heritage, stronger local economies, new facilitator jobs

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Front-end prototype | HTML · CSS · JavaScript (single self-contained `index.html`, images inlined) |
| Voice | Web Speech API with typed/demo-phrase fallback |
| Agent workflow | Lyzr SuperFlow — 6 agents + Orchestrator, approval gates, rescue routing |
| Backend (mirror) | FastAPI (Python) — `backend/`, contract in `docs/API_CONTRACT.md` |
| Hosting | GitHub Pages |

## 🚀 Run It Locally

**Prototype (no install):**
```bash
git clone https://github.com/arya123-sudo/kalasetu-ai.git
cd kalasetu-ai
# open index.html in any modern browser — or just use the live demo above
```

**Backend mirror (optional):**
```bash
cd backend
pip install fastapi uvicorn
uvicorn main:app --reload --port 8000
# GET /artists · POST /match · POST /bookings — see docs/API_CONTRACT.md
```

## 📂 Repository Structure

```
kalasetu-ai/
├── index.html          # Working front-end prototype (self-contained)
├── backend/
│   └── main.py         # FastAPI mirror of the demo data & booking logic
├── docs/
│   ├── API_CONTRACT.md # Shared API contract
│   └── WORK_SPLIT.md   # Team collaboration notes
└── README.md
```

## ⚠️ Honest Status & Limitations

This is a **hackathon working prototype**, built under Tech4Bharat rules that permit disclosed simulated integrations:

- Artists shown are **labelled samples**, not a live registry
- Payments are **simulated** (UPI/card/net-banking UI) — no real money moves, and the platform does not hold funds
- Artist verification is **self-declared / Saathi-assisted** in this prototype; document checks are on the roadmap
- Dashboard figures are **demo data / targets**, not measured results
- Problem statistics are **cited in our pitch deck**; field validation with real artists and organisers is the next step — we do not claim it is done
- No persistent database yet; booking state is demo-scoped

## 🗺️ Roadmap

- [ ] Field validation with folk artist troupes and festival organisers in Karnataka
- [ ] Persistent artist registry + real document/community verification
- [ ] Live UPI payment integration with escrow-style advance protection
- [ ] Full Kannada / Hindi / Telugu voice localisation
- [ ] Saathi facilitator app and incentive payouts
- [ ] District-by-district expansion across heritage art forms

## 👥 Team pioneer pixels

| Member | Role |
|---|---|
| **Sanjana T D** | Team Leader |
| **Arya Yaligar** | AI/ML · Agent workflow · Prototype |
| **G Vajresh Shenoy** | Team Member |
| **Sanika** | Team Member |

Mentor: **Dr Archana J R** · Acharya Institute of Technology, Bengaluru

---

<div align="center">

**KalaSetu AI — Bridging Heritage with Opportunity** 🎭

*Built for Tech4Bharat 2026 (GAVS Hackathon), Problem Statement 7.2 — Folk Artists & Heritage Hosts*

</div>
