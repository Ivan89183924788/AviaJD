from pydantic import BaseModel
from datetime import date

class TripCreate(BaseModel):
    from_city: str
    to_city: str
    price: float | None=None
    departure_date: date |None=None       # <-- важно: тип date, а не str
    departure_time: str | None=None         # можно оставить строкой, если в БД Time/String
    return_date: date | None = None
    return_time: str | None = None
    carrier: str | None = None
    transport: str | None = None

class TripUpdate(BaseModel):
    price: float | None=None
    departure_date: date |None=None       # <-- важно: тип date, а не str
    departure_time: str | None=None         # можно оставить строкой, если в БД Time/String
    return_date: date | None = None
    return_time: str | None = None
    carrier: str | None = None
    transport: str | None = None