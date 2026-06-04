"""
happili – Regulate your happiness.
Personal AI buddy for daily self-regulation.
Flask backend with SQLAlchemy ORM (SQLite → PostgreSQL ready).
"""

from flask import Flask, render_template, request, jsonify
from datetime import datetime, date, timedelta
from sqlalchemy import func
import os

try:
    from app.models import (
        init_db, get_db, SessionLocal,
        User, Entry, WaitlistEntry, Review, Question,
        seed_questions,
    )
except ImportError:
    from models import (
        init_db, get_db, SessionLocal,
        User, Entry, WaitlistEntry, Review, Question,
        seed_questions,
    )

app = Flask(__name__)

# ── Init Database ─────────────────────────────────────────────
init_db()

# Seed default questions on first run
db_seed = SessionLocal()
try:
    seed_questions(db_seed)
finally:
    db_seed.close()

# ── Default User (MVP: single user) ───────────────────────────
def _get_or_create_default_user(db):
    """Get or create the default user for MVP single-user mode."""
    user = db.query(User).filter(User.email == "anna@happili.app").first()
    if not user:
        user = User(
            email="anna@happili.app",
            name="Anna",
            preferences={"lang": "de", "theme": "light"}
        )
        db.add(user)
        db.commit()
        db.refresh(user)
    return user

# ── Routes: Web App ──────────────────────────────────────────
@app.route("/")
def index():
    """Main app – daily check-in & evening review."""
    return render_template("index.html")

@app.route("/health")
def health():
    """Health check for Render."""
    db = SessionLocal()
    try:
        db.execute(func.now())  # Test DB connection
        db_status = "connected"
    except Exception as e:
        db_status = f"error: {str(e)}"
    finally:
        db.close()

    return jsonify({
        "happili": "🙃",
        "status": "ok",
        "database": db_status,
        "time": datetime.utcnow().isoformat(),
    })

# ── API: Entries ──────────────────────────────────────────────
@app.route("/api/entry", methods=["POST"])
def save_entry():
    """Save a daily check-in or evening review entry."""
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Keine Daten erhalten"}), 400

    entry_type = data.get("type")
    if entry_type not in ("checkin", "review"):
        return jsonify({"error": f"Unbekannter entry-Typ: {entry_type}"}), 400

    db = SessionLocal()
    try:
        user = _get_or_create_default_user(db)
        entry_date = date.today()

        # Validate happiness/energy/stress ranges
        happiness = data.get("happiness")
        energy = data.get("energy")
        stress = data.get("stress")

        for val, name in [(happiness, "happiness"), (energy, "energy"), (stress, "stress")]:
            if val is not None and (not isinstance(val, (int, float)) or val < 1 or val > 10):
                return jsonify({"error": f"{name} muss zwischen 1 und 10 liegen"}), 400

        # Check for existing entry today (upsert)
        existing = db.query(Entry).filter(
            Entry.user_id == user.id,
            Entry.entry_date == entry_date,
            Entry.entry_type == entry_type,
        ).first()

        if existing:
            # Update existing entry
            existing.happiness = happiness
            existing.energy = energy
            existing.stress = stress
            existing.notes = (data.get("notes") or "").strip() or None
            existing.gratitude = (data.get("gratitude") or "").strip() or None
            existing.challenge = (data.get("challenge") or "").strip() or None
            existing.win = (data.get("win") or "").strip() or None
            existing.answers = data.get("answers")
            existing.updated_at = datetime.utcnow()
            entry_id = existing.id
            action = "aktualisiert"
        else:
            # Create new entry
            entry = Entry(
                user_id=user.id,
                entry_type=entry_type,
                entry_date=entry_date,
                happiness=happiness,
                energy=energy,
                stress=stress,
                notes=(data.get("notes") or "").strip() or None,
                gratitude=(data.get("gratitude") or "").strip() or None,
                challenge=(data.get("challenge") or "").strip() or None,
                win=(data.get("win") or "").strip() or None,
                answers=data.get("answers"),
            )
            db.add(entry)
            db.commit()
            db.refresh(entry)
            entry_id = entry.id
            action = "gespeichert"

        return jsonify({
            "status": "ok",
            "id": entry_id,
            "message": f"Eintrag {action} 🙃",
            "action": action,
        })

    except Exception as e:
        db.rollback()
        return jsonify({"error": f"Server-Fehler: {str(e)}"}), 500
    finally:
        db.close()

@app.route("/api/entries", methods=["GET"])
def get_entries():
    """Get entries for the default user, optionally filtered."""
    db = SessionLocal()
    try:
        user = _get_or_create_default_user(db)
        entry_type = request.args.get("type")
        limit = min(int(request.args.get("limit", 30)), 100)
        days = int(request.args.get("days", 30))

        query = db.query(Entry).filter(Entry.user_id == user.id)

        if entry_type:
            query = query.filter(Entry.entry_type == entry_type)

        # Date range filter
        if days:
            since = date.today() - timedelta(days=days)
            query = query.filter(Entry.entry_date >= since)

        query = query.order_by(Entry.entry_date.desc(), Entry.created_at.desc())

        entries = query.limit(limit).all()
        return jsonify({
            "entries": [e.to_dict() for e in entries],
            "total": len(entries),
            "limit": limit,
        })
    finally:
        db.close()

@app.route("/api/stats", methods=["GET"])
def get_stats():
    """Get happiness/energy/stress stats for the default user."""
    db = SessionLocal()
    try:
        user = _get_or_create_default_user(db)
        days = min(int(request.args.get("days", 7)), 90)

        since = date.today() - timedelta(days=days)

        checkins = db.query(Entry).filter(
            Entry.user_id == user.id,
            Entry.entry_type == "checkin",
            Entry.entry_date >= since,
        ).order_by(Entry.entry_date.asc()).all()

        happiness_trend = []
        energy_trend = []
        stress_trend = []

        for c in checkins:
            if c.happiness:
                happiness_trend.append({"date": c.entry_date.isoformat(), "value": c.happiness})
            if c.energy:
                energy_trend.append({"date": c.entry_date.isoformat(), "value": c.energy})
            if c.stress:
                stress_trend.append({"date": c.entry_date.isoformat(), "value": c.stress})

        # Average happiness
        if happiness_trend:
            avg_h = round(sum(d["value"] for d in happiness_trend) / len(happiness_trend), 1)
        else:
            avg_h = None

        if energy_trend:
            avg_e = round(sum(d["value"] for d in energy_trend) / len(energy_trend), 1)
        else:
            avg_e = None

        if stress_trend:
            avg_s = round(sum(d["value"] for d in stress_trend) / len(stress_trend), 1)
        else:
            avg_s = None

        return jsonify({
            "avg_happiness": avg_h,
            "avg_energy": avg_e,
            "avg_stress": avg_s,
            "happiness_trend": happiness_trend,
            "energy_trend": energy_trend,
            "stress_trend": stress_trend,
            "total_entries": len(checkins),
            "days": days,
        })
    finally:
        db.close()

# ── API: Waitlist ─────────────────────────────────────────────
@app.route("/api/waitlist", methods=["POST"])
def join_waitlist():
    """Add email to the waitlist."""
    data = request.get_json(silent=True)
    if not data or not data.get("email"):
        return jsonify({"error": "E-Mail erforderlich"}), 400

    email = data["email"].strip().lower()
    if "@" not in email or "." not in email:
        return jsonify({"error": "Ungültige E-Mail-Adresse"}), 400

    db = SessionLocal()
    try:
        existing = db.query(WaitlistEntry).filter(WaitlistEntry.email == email).first()
        if existing:
            return jsonify({
                "status": "ok",
                "message": "Du bist bereits eingetragen 🙃",
                "already_registered": True,
            })

        entry = WaitlistEntry(
            email=email,
            source=data.get("source", "landing_page"),
        )
        db.add(entry)
        db.commit()

        return jsonify({
            "status": "ok",
            "message": "Du bist dabei! 🎉",
            "already_registered": False,
        })
    except Exception as e:
        db.rollback()
        return jsonify({"error": f"Server-Fehler: {str(e)}"}), 500
    finally:
        db.close()

# ── API: Questions ───────────────────────────────────────────
@app.route("/api/questions", methods=["GET"])
def get_questions():
    """Get active question templates."""
    db = SessionLocal()
    try:
        entry_type = request.args.get("type")
        query = db.query(Question).filter(Question.is_active == True)
        if entry_type:
            query = query.filter(Question.entry_type == entry_type)
        questions = query.order_by(Question.question_order).all()
        return jsonify([q.to_dict() for q in questions])
    finally:
        db.close()

# ── Run ──────────────────────────────────────────────────────
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    debug = os.environ.get("FLASK_DEBUG", "0") == "1"
    app.run(host="0.0.0.0", port=port, debug=debug)
