import os
from datetime import datetime, timezone
from sqlalchemy import JSON, DateTime, String, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker

DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///./playtest.db')
connect_args = {'check_same_thread' : False} if DATABASE_URL.startswith('sqlite') else{}
engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker (bind=engine, autoflush=False)

class Base(DeclarativeBase):
    pass

def utcnow():
    return datetime.now(timezone.utc)

class PlaytestSession(Base):
    __tablename__ = 'playtest_sessions'
    id: Mapped[int] = mapped_column(primary_key=True)
    game_name: Mapped[str] = mapped_column(String(100))
    scene: Mapped[str] = mapped_column(String(100))
    duration_s: Mapped[float]
    avg_fps: Mapped[float]
    min_fps: Mapped[float]
    logs: Mapped[list] = mapped_column(JSON, default=list)
    status: Mapped[str] = mapped_column(String(20), default='queued')
    report: Mapped[dict | None] = mapped_column(JSON, default=None)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()