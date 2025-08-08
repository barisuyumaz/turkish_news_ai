from sqlalchemy import Column, Integer, String, JSON, DateTime
from sqlalchemy.ext.declarative import declarative_base
import datetime

Base = declarative_base()

class NewsEntry(Base):
    __tablename__ = "news_entries"

    id = Column(Integer, primary_key=True, index=True)
    keyword = Column(String(255), nullable=False)
    category = Column(String(255), nullable=False)
    original_title = Column(String(500), nullable=False)
    original_link = Column(String(1000), nullable=False)
    original_date = Column(DateTime, default=datetime.datetime.utcnow)
    translated_json = Column(JSON, nullable=False)  # GPT'den gelen JSON
