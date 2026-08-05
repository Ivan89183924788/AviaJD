from fastapi import FastAPI

from app.models.models import Base  # все модели должны быть импортированы здесь
from fastapi.middleware.cors import CORSMiddleware

from app.routers.admin import router as admin_router
from app.routers.auth import router as auth_router
from app.routers.bookings import router as bookings_router
from app.routers.trips import router as trips_router
from app.routers.users import router as users_router

from database import engine
app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # стандартный порт Vite
        "http://127.0.0.1:5173",
        # если у тебя другой порт (например, 5174), добавь его сюда
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)




@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(auth_router)
app.include_router(bookings_router)
app.include_router(trips_router)
app.include_router(users_router)
app.include_router(admin_router)