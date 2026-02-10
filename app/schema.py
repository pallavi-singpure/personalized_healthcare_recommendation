from pydantic import BaseModel

class PatientInput(BaseModel):
    Recency:int
    Frequency:int
    Monetary:int
    Time:int