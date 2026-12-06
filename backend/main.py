"""KalaSetu AI — Side A backend (FastAPI, mirrors frontend/index.html seed data).
Run: pip install fastapi uvicorn && uvicorn main:app --reload --port 8000
The frontend prototype is standalone and works without this server (GitHub Pages).
This backend is the next step: same endpoints as docs/API_CONTRACT.md.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="KalaSetu AI")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

ARTISTS = [
    {"id": 1, "name": "Ramesh Gowda", "art_form": "Dollu Kunitha", "region": "Mysuru", "language": "Kannada", "price": 1200, "rating": 4.8, "verified": True},
    {"id": 2, "name": "Lakshmamma", "art_form": "Veeragase", "region": "Bengaluru", "language": "Kannada", "price": 900, "rating": 4.7, "verified": True},
    {"id": 3, "name": "Manjunath Bhat", "art_form": "Yakshagana", "region": "Udupi", "language": "Kannada / Tulu", "price": 2000, "rating": 4.9, "verified": True},
    {"id": 4, "name": "Anita Shetty", "art_form": "Pata Kunitha", "region": "Mangaluru", "language": "Kannada", "price": 800, "rating": 4.6, "verified": False},
    {"id": 5, "name": "Shivakumar", "art_form": "Dollu Kunitha", "region": "Hubballi", "language": "Kannada", "price": 1000, "rating": 4.5, "verified": True},
    {"id": 6, "name": "Divya Rao", "art_form": "Karaga", "region": "Bengaluru", "language": "Kannada / English", "price": 1500, "rating": 4.8, "verified": False},
    {"id": 7, "name": "Basavaraj", "art_form": "Veeragase", "region": "Davangere", "language": "Kannada", "price": 700, "rating": 4.4, "verified": True},
    {"id": 8, "name": "Meena Kumari", "art_form": "Yakshagana", "region": "Mysuru", "language": "Kannada", "price": 1800, "rating": 4.9, "verified": True},
]
BOOKINGS = []

class MatchReq(BaseModel):
    art_form: str = "Any"
    budget: int = 1500

class BookReq(BaseModel):
    artist_id: int
    buyer_name: str = "College Festival"
    event_date: str = "2026-12-20"

@app.get("/artists")
def list_artists():
    return ARTISTS

@app.post("/match")
def match(req: MatchReq):
    out = [a for a in ARTISTS if (req.art_form == "Any" or a["art_form"] == req.art_form) and a["price"] <= req.budget]
    out.sort(key=lambda a: -a["rating"])
    return [{"artist": a, "score": round(a["rating"] / 5 * 100), "reason": f"{a['art_form']} matches, Rs {a['price']} within budget, {'verified by Saathi' if a['verified'] else 'Saathi check pending'}"} for a in out]

@app.post("/bookings")
def book(req: BookReq):
    a = next((x for x in ARTISTS if x["id"] == req.artist_id), None)
    if not a:
        return {"error": "artist not found"}
    fee = round(a["price"] * 0.05)
    b = {"booking_id": f"KS{100000 + len(BOOKINGS)}", "artist": a["name"], "artist_fee": a["price"], "platform_fee_5pct": fee, "total": a["price"] + fee, "status": "confirmed", "event_date": req.event_date}
    BOOKINGS.append(b)
    return b
