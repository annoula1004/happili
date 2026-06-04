"""
happili – Regulate your happiness.
Personal AI buddy for daily self-regulation.
Flask backend with voice-ready check-ins and reviews.
"""

from flask import Flask, render_template, request, jsonify, send_from_directory
from datetime import datetime
import json
import os
import uuid

app = Flask(__name__)

# ── Configuration ────────────────────────────────────────────
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "entries")
WAITLIST_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "waitlist.json")
os.makedirs(DATA_DIR, exist_ok=True)

# ── Helper Functions ─────────────────────────────────────────
def _generate_id():
    return uuid.uuid4().hex[:8]

def _now():
    return datetime.now().isoformat()

def _today():
    return datetime.now().strftime("%Y-%m-%d")

def _load_entries(user_id, entry_type=None):
    """Load all entries for a user, optionally filtered by type."""
    entries = []
    for filename in sorted(os.listdir(DATA_DIR), reverse=True):
        if filename.endswith(".json"):
            filepath = os.path.join(DATA_DIR, filename)
            try:
                with open(filepath, "r") as f:
                    entry = json.load(f)
                if entry.get("user_id") == user_id:
                    if entry_type is None or entry.get("type") == entry_type:
                        entries.append(entry)
            except (json.JSONDecodeError, KeyError):
                continue
    return entries

def _save_entry(entry):
    """Save a single entry as a JSON file."""
    entry_id = entry.get("id", _generate_id())
    entry["id"] = entry_id
    entry["saved_at"] = _now()
    filepath = os.path.join(DATA_DIR, f"{entry_id}.json")
    with open(filepath, "w") as f:
        json.dump(entry, f, ensure_ascii=False, indent=2)
    return entry_id

def _load_waitlist():
    """Load waitlist emails."""
    if not os.path.exists(WAITLIST_FILE):
        return []
    with open(WAITLIST_FILE, "r") as f:
        return json.load(f)

def _save_to_waitlist(email):
    """Add email to waitlist."""
    waitlist = _load_waitlist()
    if email not in waitlist:
        waitlist.append({"email": email, "signed_up": _now()})
        with open(WAITLIST_FILE, "w") as f:
            json.dump(waitlist, f, ensure_ascii=False, indent=2)
        return True
    return False

# ── Routes: Web App ──────────────────────────────────────────
@app.route("/")
def index():
    """Main app – daily check-in & evening review."""
    return render_template("index.html")

@app.route("/health")
def health():
    """Health check for Render."""
    return jsonify({
        "happili": "🙃",
        "status": "ok",
        "time": _now()
    })

# ── Routes: API ──────────────────────────────────────────────
@app.route("/api/entry", methods=["POST"])
def save_entry():
    """Save a daily check-in or evening review entry."""
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Keine Daten erhalten"}), 400

    entry_type = data.get("type", "unknown")
    if entry_type not in ("checkin", "review"):
        return jsonify({"error": f"Unbekannter entry-Typ: {entry_type}"}), 400

    entry = {
        "id": data.get("id", _generate_id()),
        "user_id": data.get("user_id", "default"),
        "type": entry_type,
        "date": data.get("date", _today()),
        "happiness": data.get("happiness"),        # 1-10 scale
        "energy": data.get("energy"),               # 1-10 scale
        "stress": data.get("stress"),               # 1-10 scale
        "answers": data.get("answers", {}),         # dict of question answers
        "notes": data.get("notes", ""),             # free text / voice transcript
        "gratitude": data.get("gratitude", ""),     # what I'm grateful for
        "challenge": data.get("challenge", ""),     # biggest challenge today
        "win": data.get("win", ""),                 # today's win
        "created_at": _now(),
    }

    entry_id = _save_entry(entry)
    return jsonify({"status": "ok", "id": entry_id, "message": "Eintrag gespeichert 🙃"})

@app.route("/api/entries", methods=["GET"])
def get_entries():
    """Get entries for a user."""
    user_id = request.args.get("user_id", "default")
    entry_type = request.args.get("type")
    limit = int(request.args.get("limit", 30))

    entries = _load_entries(user_id, entry_type)
    return jsonify({
        "entries": entries[:limit],
        "total": len(entries),
        "limit": limit
    })

@app.route("/api/stats", methods=["GET"])
def get_stats():
    """Get happiness stats for charts."""
    user_id = request.args.get("user_id", "default")
    days = int(request.args.get("days", 7))

    checkins = _load_entries(user_id, "checkin")[:days]
    reviews = _load_entries(user_id, "review")[:days]

    stats = {
        "checkins": [],
        "reviews": [],
        "happiness_trend": [],
        "energy_trend": [],
        "stress_trend": [],
    }

    for c in reversed(checkins):
        stats["checkins"].append({
            "date": c.get("date"),
            "happiness": c.get("happiness"),
            "energy": c.get("energy"),
            "stress": c.get("stress"),
        })
        if c.get("happiness"):
            stats["happiness_trend"].append({"date": c["date"], "value": c["happiness"]})
        if c.get("energy"):
            stats["energy_trend"].append({"date": c["date"], "value": c["energy"]})
        if c.get("stress"):
            stats["stress_trend"].append({"date": c["date"], "value": c["stress"]})

    # Average happiness this week
    if stats["happiness_trend"]:
        avg = sum(d["value"] for d in stats["happiness_trend"]) / len(stats["happiness_trend"])
        stats["avg_happiness"] = round(avg, 1)
    else:
        stats["avg_happiness"] = None

    return jsonify(stats)

@app.route("/api/waitlist", methods=["POST"])
def join_waitlist():
    """Add email to the waitlist."""
    data = request.get_json(silent=True)
    if not data or not data.get("email"):
        return jsonify({"error": "E-Mail erforderlich"}), 400

    email = data["email"].strip().lower()
    is_new = _save_to_waitlist(email)

    return jsonify({
        "status": "ok",
        "message": "Du bist dabei! 🎉" if is_new else "Du bist bereits eingetragen 🙃",
        "already_registered": not is_new
    })

# ── Run ──────────────────────────────────────────────────────
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port, debug=False)
