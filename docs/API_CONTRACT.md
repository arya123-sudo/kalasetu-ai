# API Contract — both sides follow this

Base: http://localhost:8000

GET  /artists -> [{id, name, art_form, region, language, price, rating, verified}]
POST /artists/voice-onboard {transcript, language} -> {artist profile extracted}
POST /match {event_type, art_form, region, budget, date} -> [{artist, score, reason}]
POST /bookings {artist_id, buyer_name, event_date, amount} -> {booking_id, fee_breakdown: {artist_fee, platform_fee_5pct, total}, status}
POST /payments {booking_id, method: "upi-simulated"} -> {payment_id, status: "paid", receipt_no}

Fee rule (from deck v3): buyer pays 5% on top. Example Rs 15,000 -> fee Rs 750 -> total Rs 15,750.
