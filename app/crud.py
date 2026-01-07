from sqlalchemy.orm import Session
from .models import Summary
from .external_api import fetch_summary

async def create_summary(db: Session, text: str):
    summary_text = await fetch_summary(text)

    summary = Summary(
        original_text=text,
        summarized_text=summary_text
    )
    db.add(summary)
    db.commit()
    db.refresh(summary)
    return summary

def get_summary(db: Session, summary_id: int):
    return db.query(Summary).filter(Summary.id == summary_id).first()

def delete_summary(db: Session, summary_id: int):
    summary = get_summary(db, summary_id)
    if summary:
        db.delete(summary)
        db.commit()
    return summary
