from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from .database import SessionLocal, engine
from . import models, schemas, crud, exceptions

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Text Summarizer API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 1️⃣ POST
@app.post("/summaries", response_model=schemas.SummaryResponse, status_code=201)
async def create_summary(payload: schemas.SummaryCreate, db: Session = Depends(get_db)):
    return await crud.create_summary(db, payload.text)

# 2️⃣ GET
@app.get("/summaries/{id}", response_model=schemas.SummaryResponse)
def read_summary(id: int, db: Session = Depends(get_db)):
    summary = crud.get_summary(db, id)
    if not summary:
        raise exceptions.not_found_exception()
    return summary

# 3️⃣ PUT
@app.put("/summaries/{id}", response_model=schemas.SummaryResponse)
async def update_summary(id: int, payload: schemas.SummaryUpdate, db: Session = Depends(get_db)):
    summary = crud.get_summary(db, id)
    if not summary:
        raise exceptions.not_found_exception()

    summary.summarized_text = await crud.create_summary(db, payload.text)
    return summary

# 4️⃣ DELETE
@app.delete("/summaries/{id}", status_code=204)
def delete_summary(id: int, db: Session = Depends(get_db)):
    summary = crud.delete_summary(db, id)
    if not summary:
        raise exceptions.not_found_exception()
