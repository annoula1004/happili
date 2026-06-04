"""
happili Database Models
Uses SQLAlchemy ORM – easy migration from SQLite → PostgreSQL.
"""
from datetime import datetime, date
from sqlalchemy import create_engine, Column, String, Integer, Float, Date, DateTime, Text, JSON, Boolean, ForeignKey, UniqueConstraint
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
import os

Base = declarative_base()

# ── Users ─────────────────────────────────────────────────────
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    name = Column(String(255), nullable=True)
    password_hash = Column(String(255), nullable=True)  # For future auth
    preferences = Column(JSON, default=dict)            # e.g. {"lang": "de", "theme": "light"}
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    entries = relationship("Entry", back_populates="user", cascade="all, delete-orphan")
    reviews = relationship("Review", back_populates="user", cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id,
            "email": self.email,
            "name": self.name,
            "preferences": self.preferences,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }

# ── Daily Entries (Check-in + Review) ──────────────────────────
class Entry(Base):
    __tablename__ = "entries"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    entry_type = Column(String(20), nullable=False, index=True)  # "checkin" or "review"
    entry_date = Column(Date, nullable=False, default=date.today)
    happiness = Column(Integer, nullable=True)      # 1-10
    energy = Column(Integer, nullable=True)          # 1-10
    stress = Column(Integer, nullable=True)          # 1-10
    notes = Column(Text, nullable=True)              # Free text / voice transcript
    gratitude = Column(Text, nullable=True)          # What I'm grateful for (review)
    challenge = Column(Text, nullable=True)          # Biggest challenge today (review)
    win = Column(Text, nullable=True)                # Today's win (review)
    answers = Column(JSON, nullable=True)            # Additional structured answers
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = relationship("User", back_populates="entries")

    __table_args__ = (
        UniqueConstraint("user_id", "entry_date", "entry_type", name="uq_user_date_type"),
    )

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "type": self.entry_type,
            "date": self.entry_date.isoformat() if self.entry_date else None,
            "happiness": self.happiness,
            "energy": self.energy,
            "stress": self.stress,
            "notes": self.notes,
            "gratitude": self.gratitude,
            "challenge": self.challenge,
            "win": self.win,
            "answers": self.answers,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }

# ── Waitlist ──────────────────────────────────────────────────
class WaitlistEntry(Base):
    __tablename__ = "waitlist"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    source = Column(String(50), default="landing_page")  # landing_page, referral, etc.
    signed_up_at = Column(DateTime, default=datetime.utcnow)
    is_active = Column(Boolean, default=True)

    def to_dict(self):
        return {
            "id": self.id,
            "email": self.email,
            "source": self.source,
            "signed_up_at": self.signed_up_at.isoformat() if self.signed_up_at else None,
        }

# ── Periodic Reviews (Weekly/Monthly/Quarterly/Yearly) ────────
class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    review_type = Column(String(20), nullable=False)  # "weekly", "monthly", "quarterly", "yearly"
    period_start = Column(Date, nullable=False)
    period_end = Column(Date, nullable=False)
    summary = Column(Text, nullable=True)              # AI-generated or manual summary
    avg_happiness = Column(Float, nullable=True)
    avg_energy = Column(Float, nullable=True)
    avg_stress = Column(Float, nullable=True)
    highlights = Column(JSON, nullable=True)           # List of highlight strings
    lowlights = Column(JSON, nullable=True)           # List of lowlight strings
    learnings = Column(Text, nullable=True)
    goals_next = Column(JSON, nullable=True)           # Goals for next period
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="reviews")

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "review_type": self.review_type,
            "period_start": self.period_start.isoformat() if self.period_start else None,
            "period_end": self.period_end.isoformat() if self.period_end else None,
            "summary": self.summary,
            "avg_happiness": self.avg_happiness,
            "avg_energy": self.avg_energy,
            "avg_stress": self.avg_stress,
            "highlights": self.highlights,
            "lowlights": self.lowlights,
            "learnings": self.learnings,
            "goals_next": self.goals_next,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }

# ── Question Templates ────────────────────────────────────────
class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    question_key = Column(String(50), unique=True, nullable=False)
    entry_type = Column(String(20), nullable=False)  # "checkin" or "review"
    question_text = Column(Text, nullable=False)
    question_order = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)

    def to_dict(self):
        return {
            "id": self.id,
            "key": self.question_key,
            "type": self.entry_type,
            "text": self.question_text,
            "order": self.question_order,
            "active": self.is_active,
        }

# ── Database Setup ────────────────────────────────────────────
DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///happili.db")

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {},
    echo=False,
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    """Create all tables. Idempotent – safe to call multiple times."""
    Base.metadata.create_all(bind=engine)

def get_db():
    """Dependency: get a DB session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ── Seed Default Questions ────────────────────────────────────
DEFAULT_QUESTIONS = [
    # Check-in questions
    {"key": "checkin_feeling", "type": "checkin", "text": "Wie fühlst du dich gerade?", "order": 1},
    {"key": "checkin_focus", "type": "checkin", "text": "Was ist heute dein wichtigster Fokus?", "order": 2},
    {"key": "checkin_intention", "type": "checkin", "text": "Welche Intention setzt du für heute?", "order": 3},
    # Review questions
    {"key": "review_day", "type": "review", "text": "Wie war dein Tag insgesamt?", "order": 1},
    {"key": "review_gratitude", "type": "review", "text": "Wofür bist du heute dankbar?", "order": 2},
    {"key": "review_challenge", "type": "review", "text": "Was war heute die größte Herausforderung?", "order": 3},
    {"key": "review_win", "type": "review", "text": "Was war heute dein persönlicher Erfolg?", "order": 4},
    {"key": "review_learn", "type": "review", "text": "Was hast du heute über dich gelernt?", "order": 5},
    {"key": "review_tomorrow", "type": "review", "text": "Was nimmst du dir für morgen vor?", "order": 6},
]

def seed_questions(db):
    """Insert default questions if they don't exist."""
    for q in DEFAULT_QUESTIONS:
        existing = db.query(Question).filter(Question.question_key == q["key"]).first()
        if not existing:
            db.add(Question(
                question_key=q["key"],
                entry_type=q["type"],
                question_text=q["text"],
                question_order=q["order"],
            ))
    db.commit()
