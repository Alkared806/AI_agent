from sqlalchemy import create_engine, Column, Integer, String, DateTime, JSON
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True)
    telegram_id = Column(Integer, unique=True)
    injuries = Column(JSON, default=[])
    created_at = Column(DateTime, default=datetime.utcnow)

class WorkoutSession(Base):
    __tablename__ = "workout_sessions"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    duration = Column(Integer)
    exercises = Column(JSON)
    completed_at = Column(DateTime, default=datetime.utcnow)