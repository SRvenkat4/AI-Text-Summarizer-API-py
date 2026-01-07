from pydantic import BaseModel, Field

class SummaryCreate(BaseModel):
    text: str = Field(..., min_length=10)

class SummaryUpdate(BaseModel):
    text: str = Field(..., min_length=10)

class SummaryResponse(BaseModel):
    id: int
    original_text: str
    summarized_text: str

    class Config:
        orm_mode = True
