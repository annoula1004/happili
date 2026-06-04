# 🙃 happili – Regulate your happiness

**happili** ist dein persönlicher Buddy für Self-Regulation. Kein Coach, der sagt, was du tun sollst. Kein Druck, dich zu optimieren. Sondern: tägliche Check-ins und Tools, die dir Klarheit geben.

> **Launch:** January 2027 | **Status:** MVP in development

---

## 📂 Structure

```
happili/
├── app/                         # Flask Web App
│   ├── server.py                # Routes + API (SQLAlchemy ORM)
│   ├── models.py                # DB Models (User, Entry, Waitlist, Review, Question)
│   ├── config.py                # Configuration
│   ├── __init__.py
│   ├── templates/index.html     # Mobile-first UI with voice input
│   └── data/                    # SQLite database (persisted via Docker volume)
├── landing/                     # Landing Page → happili.app
├── docs/                        # Businessplan, Markendefinition, Vorlagen
├── scripts/                     # Build & utility scripts
├── Dockerfile                   # Docker image definition
├── docker-compose.yml           # Local dev setup with volume persistence
├── requirements.txt             # Flask + SQLAlchemy + gunicorn
└── render.yaml                  # Render deployment config
```

---

## 🗄️ Database Schema

| Table | Description |
|-------|-------------|
| `users` | User accounts (multi-user ready) |
| `entries` | Daily check-ins & reviews (happiness 1-10, energy, stress, notes) |
| `waitlist` | Email waiting list |
| `reviews` | Weekly/monthly/quarterly/yearly summaries |
| `questions` | Configurable question templates |

**ORM:** SQLAlchemy → easy migration from SQLite → PostgreSQL.
**Security:** All queries parameterized via ORM. No raw SQL. Input validation on all endpoints.

---

## 🐳 Docker (Local Dev on Mac)

```bash
# Start
docker compose up -d

# Open → http://localhost:8080

# Stop
docker compose down

# Database persists in named volume:
# docker volume ls → happili_happili_data
```

---

## 🚀 Quick Start (without Docker)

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

## 🔐 Security

- SQLAlchemy ORM → parameterized queries (no SQL injection)
- Input validation on all API endpoints
- No hardcoded secrets
- Docker volume for persistent, isolated data storage

---

**Built with ❤️ + AI on [CodingFleet](https://codingfleet.com)**
