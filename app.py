from flask import Flask

app = Flask(__name__)

# --- PRODUCTS ---
products = [
    # Seat Covers
    {"id": 1, "name": "Luxury Leather Seat Covers", "cat": "Seat Covers", "price": 85, "old": 120, "emoji": "💺", "desc": "Full set 5 seats, waterproof, black/brown"},
    {"id": 2, "name": "Sport Racing Seat Covers", "cat": "Seat Covers", "price": 65, "old": 90, "emoji": "🏎️", "desc": "Sporty look, breathable, fits all cars"},
    {"id": 3, "name": "Velvet Cushion Seat Covers", "cat": "Seat Covers", "price": 55, "old": 75, "emoji": "🛋️", "desc": "Soft velvet, extra comfort, easy wash"},
    # Dashboard Covers
    {"id": 4, "name": "Premium Dashboard Cover", "cat": "Dashboard Covers", "price": 45, "old": 60, "emoji": "🚗", "desc": "Anti-sun, anti-crack, protects dashboard"},
    {"id": 5, "name": "Suede Dashboard Mat", "cat": "Dashboard Covers", "price": 35, "old": 50, "emoji": "✨", "desc": "Non-slip, luxury suede, no glare"},
    # Mats
    {"id": 6, "name": "Heavy Duty Rubber Mats", "cat": "Mats", "price": 30, "old": 45, "emoji": "🦶", "desc": "Set of 4, waterproof, easy clean"},
    {"id": 7, "name": "Luxury Carpet Car Mats", "cat": "Mats", "price": 40, "old": 55, "emoji": "🧶", "desc": "Thick carpet, 5D fit, black/grey"},
    {"id": 8, "name": "Leather Floor Mats Set", "cat": "Mats", "price": 50, "old": 70, "emoji": "👑", "desc": "Premium leather, full coverage"},
]

def card(p):
    wa = f"https://wa.me/263711322880?text=Hi! I want to order {p['name']} - ${p['price']}"
    return f'''
    <div class="card">
        <div class="img">{p['emoji']}</div>
        <span class="badge">{p['cat']}</span>
        <h3>{p['name']}</h3>
        <p>{p['desc']}</p>
        <div class="price"><b>${p['price']}</b> <s>${p['old']}</s></div>
        <a class="btn" href="{wa}">Order on WhatsApp</a>
    </div>
    '''

@app.route('/')
def home():
    all_cards = "".join([card(p) for p in products])
    seat = "".join([card(p) for p in products if p['cat']=="Seat Covers"])
    dash = "".join([card(p) for p in products if p['cat']=="Dashboard Covers"])
    mats = "".join([card(p) for p in products if p['cat']=="Mats"])

    return f'''
    <!DOCTYPE html>
    <html><head><meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AutoStyle - Car Seat Covers, Dashboard & Mats</title>
    <style>
        *{{margin:0;padding:0;box-sizing:border-box;font-family:Arial}}
        body{{background:#f4f4f5}}
        .header{{background:linear-gradient(to right,#111827,#dc2626);color:white;text-align:center;padding:28px 10px}}
        .header h1{{font-size:30px;letter-spacing:1px}} .header h1 span{{color:#facc15}}
        .header p{{font-size:13px;margin-top:6px;opacity:.9}}
        .nav{{background:white;text-align:center;padding:12px;position:sticky;top:0;box-shadow:0 1px 5px rgba(0,0,0,.1)}}
        .nav a{{color:#111827;text-decoration:none;font-weight:bold;margin:0 10px;font-size:13px}}
        .hero{{background:#111827;color:white;text-align:center;padding:30px 15px}}
        .hero h2{{font-size:22px}} .hero h2 span{{color:#facc15}}
        .hero p{{font-size:14px;margin:10px 0 18px;opacity:.85}}
        .btn-green{{background:#22c55e;color:white;padding:11px 22px;border-radius:25px;text-decoration:none;font-weight:bold;font-size:14px;display:inline-block}}
        .btn-red{{background:#dc2626;color:white;padding:9px 18px;border-radius:20px;text-decoration:none;font-size:13px;display:inline-block}}
        .cat-title{{padding:20px 15px 5px;font-size:20px;color:#111827}}
        .grid{{display:grid;grid-template-columns:1fr 1fr;gap:14px;padding:12px}}
        .card{{background:white;border-radius:14px;padding:16px 10px;text-align:center;box-shadow:0 2px 8px rgba(0,0,0,.07)}}
        .img{{font-size:45px}} .badge{{background:#fef3c7;color:#92400e;font-size:11px;padding:3px 8px;border-radius:10px;font-weight:bold}}
        .card h3{{font-size:15px;margin:10px 0 6px}} .card p{{font-size:12px;color:#666;margin-bottom:8px}}
        .price{{margin-bottom:10px}} .price s{{color:#999;font-size:13px}} .price b{{color:#dc2626;font-size:18px}}
        .btn{{background:#16a34a;color:white;padding:8px 16px;border-radius:20px;text-decoration:none;font-size:13px;display:inline-block;font-weight:bold}}
        .why{{background:white;margin:15px;padding:20px;border-radius:14px;text-align:center}}
        .why h3{{margin-bottom:10px}} .why p{{font-size:13px;line-height:22px}}
        .contact{{background:#16a34a;color:white;text-align:center;padding:30px 10px}}
        .contact h2{{margin-bottom:8px}} .contact a{{color:white;font-weight:bold;font-size:18px;text-decoration:none}}
        .footer{{background:black;color:white;text-align:center;padding:12px;font-size:12px}}
        @media(max-width:500px){{.grid{{grid-template-columns:1fr 1fr}}}}
    </style></head><body>

    <div class="header"><h1>AUTO<span>STYLE</span> ZW</h1><p>Car Seat Covers • Dashboard Covers • Mats</p></div>
    <div class="nav"><a href="#">Home</a><a href="#seat">Seat Covers</a><a href="#dash">Dashboard</a><a href="#mats">Mats</a><a href="https://wa.me/263711322880">WhatsApp</a></div>

    <div class="hero">
        <h2>Upgrade Your Car Interior <span>TODAY!</span></h2>
        <p>Best Quality Seat Covers, Dashboard Covers & Mats in Harare. Delivery Available!</p>
        <a class="btn-green" href="https://wa.me/263711322880?text=Hi AutoStyle! I want to order">📲 Order Now - 071 132 2880</a><br><br>
        <a class="btn-red" href="#seat">Shop Now ↓</a>
    </div>

    <h2 class="cat-title" id="seat">💺 Seat Covers</h2>
    <div class="grid">{seat}</div>

    <h2 class="cat-title" id="dash">🚗 Dashboard Covers</h2>
    <div class="grid">{dash}</div>

    <h2 class="cat-title" id="mats">🦶 Car Mats</h2>
    <div class="grid">{mats}</div>

    <div class="why">
        <h3>Why Buy From Us?</h3>
        <p>✅ Fits All Cars - Toyota, Honda, Nissan, Mazda<br>
        ✅ Cash on Delivery in Harare<br>
        ✅ 1 Year Warranty<br>
        ✅ Free Fitting Help</p>
    </div>

    <div class="contact">
        <h2>Contact Us</h2>
        <p>Call / WhatsApp</p>
        <a href="tel:+263711322880">071 132 2880</a><br><br>
        <a style="background:white;color:#16a34a;padding:10px 20px;border-radius:25px;text-decoration:none;font-weight:bold" href="https://wa.me/263711322880">Chat on WhatsApp</a>
    </div>
    <div class="footer">© 2026 AutoStyle ZW • Harare, Zimbabwe</div>
    </body></html>
    '''

if __name__ == '__main__':
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
    