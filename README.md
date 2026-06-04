# 🙃 happili – Regulate your happiness

**happili** ist dein persönlicher Buddy für Self-Regulation. Kein Coach, der sagt, was du tun sollst. Kein Druck, dich zu optimieren. Sondern: tägliche Check-ins und Tools, die dir Klarheit geben. Struktur, die wirklich hält. Und eine KI, die deine Muster erkennt – ohne zu verurteilen.

> **Launch:** January 2027 | **Status:** MVP in development

---

## 📂 Structure

```
happili/
├── app/                    # Flask Web App → happili.onrender.com
│   ├── server.py           # Check-in, Review, Waitlist API
│   ├── templates/index.html
│   └── data/               # JSON entries
├── landing/                # Landing Page → happili.app
├── agents/                 # AI Agents (Briefing Genie, etc.)
├── docs/                   # Businessplan, Markendefinition, Vorlagen
├── scripts/                # Build & utility scripts
└── requirements.txt        # Flask + gunicorn
```

---

## 🚀 Quick Start

```bash
pip install -r requirements.txt
cd app && python server.py
# → http://localhost:8080
```

---

## 🌐 Deployment

- **App:** [happili.onrender.com](https://happili.onrender.com) (Render free tier)
- **Landing:** happili.app (via Netlify)

Push to `main` → Render auto-deploys.

---

## 🎨 Brand

- **Font:** Montserrat (all elements)
- **Colors:** Greek-inspired – Aegean Dark `#1B5A8C`, Greek Sun `#FED428`
- **Tone:** Warm, direct, honest – like a best friend

---

**Built with ❤️ + AI on [CodingFleet](https://codingfleet.com)**
