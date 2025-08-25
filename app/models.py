from sqlalchemy import Column, Integer, String
from db_base import Base  # Import Base from db_base.py

class AnalysisRecord(Base):
    __tablename__ = 'analysis_records'

    id = Column(Integer, primary_key=True, index=True)
    text = Column(String)
    sentiment = Column(String)
    token = Column(String)
