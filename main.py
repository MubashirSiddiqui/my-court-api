from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from datetime import date

app = FastAPI()

class CourtBooking(BaseModel):
    courtId: str
    date: date
    timeSlots: List[str]
    players: int
    playerNames: List[str]
    notes: str
    participantIds: List[str]
    isExternal: bool

@app.post("/book")
def book_court(data: CourtBooking):
    return {
        "status": "success",
        "message": "Booking received",
        "data": data
    }
