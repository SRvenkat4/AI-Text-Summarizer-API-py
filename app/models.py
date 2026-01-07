# Database table definition

from sqlalchemy import Column, Integer, String, Text
from .database import Base

class Summary(Base):
    __tablename__ = "summaries"

    id = Column(Integer, primary_key=True, index=True)
    original_text = Column(Text, nullable=False)
    summarized_text = Column(Text, nullable=False)
