from datetime import datetime
from typing import Literal
from pydantic import BaseModel, Field

class LogEntry(BaseModel):
    level: str
    message: str = Field(max_length=2000)
    t: float

class Issue(BaseModel):
    severity: Literal['low', 'medium', 'high']
    title: str
    evidence: list[int]

class Report(BaseModel):
    summary: str
    issues: list[Issue]

class SessionCreate(BaseModel):
    game_name: str = Field(min_length=1, max_length=100)
    scene: str
    duration_s: float = Field(gt=0)
    avg_fps: float = Field(gt=0)
    min_fps: float = Field(gt=0)
    logs: list[LogEntry] = Field(default_factory=list, max_length=2000)

class SessionSummary(BaseModel):
    id: int
    game_name: str
    scene: str
    duration_s: float
    avg_fps: float
    min_fps: float
    status: str
    created_at: datetime
    model_config = {'from_attributes': True}

class SessionDetail(BaseModel):
    logs: list[LogEntry]
    report: Report | None = None
