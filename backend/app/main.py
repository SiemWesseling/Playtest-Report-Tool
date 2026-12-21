from fastapi import BackgroundTasks, Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import Select
from sqlalchemy.orm import Session
from . import schemas
from .analysis import run_analysis
from .db import Base, PlaytestSession, engine, get_db

Base.metadata.create_all(bind=engine)
app = FastAPI(title='Playtest Report API')
app.add_middleware(CORSMiddleware, allow_origins=['http://localhost:5173'],
                   allow_methods=['*'], allow_headers=['*'])

@app.get('/health')
def health():
    return {'status': 'ok'}

@app.post('/sessions', response_model=schemas.SessionSummary, status_code=201)
def create_session(payload: schemas.SessionCreate, background: BackgroundTasks,
                   db: Session = Depends(get_db)):
    obj = PlaytestSession(**payload.model_dump(), status='queued')
    db.add(obj)
    db.commit()
    db.refresh(obj)
    background.add_task(run_analysis, obj.id)
    return obj

@app.get('/sessions', response_model=list[schemas.SessionSummary])
def list_sessions(limit: int = 20, offset: int = 0, db: Session = Depends(get_db)):
    stmt = select(PlaytestSession).order_by(PlaytestSession.id.desc()).limit(limit).offset(offset)
    return db.scalars(stmt).all()

@app.get('/sessions/{session_id}', response_model=schemas.SessionDetail)
def get_session(session_id: int, db: Session = Depends(get_db)):
    obj = db.get(PlaytestSession, session_id)
    if obj is None:
        raise HTTPException(status_code=404, detail='Session not found')
    return obj