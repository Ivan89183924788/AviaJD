from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.models import Trip
class TripService:
    @staticmethod
    async def create_trip(db:AsyncSession,data):
        trip = Trip(**data.dict())
        db.add(trip)
        await db.commit()
        return trip

    @staticmethod
    async def get_by_id(db:AsyncSession,trip_id:int):
        result=await db.execute(select(Trip).where(Trip.id == trip_id))
        return result.scalar_one_or_none()

    @staticmethod
    async def get_all(db: AsyncSession,
                      from_city: str | None = None,
                      to_city: str | None = None):
        result_f = select(Trip)
        if from_city:
            result_f = result_f.where(Trip.from_city == from_city)
        if to_city:
            result_f = result_f.where(Trip.to_city == to_city)
        results = await db.execute(result_f)
        return results.scalars().all()


    @staticmethod
    async def update_trip(db:AsyncSession,trip_id:int,data):
        result = await db.execute(select(Trip).where(Trip.id == trip_id))
        trip = result.scalar_one_or_none()
        if not trip:
            return None

        if data.price is not None:
            trip.price = data.price
        if data.departure_date is not None:
            trip.departure_date = data.departure_date
        if data.departure_time is not None:
            trip.departure_time = data.departure_time
        if data.return_date is not None:
            trip.return_date = data.return_date
        if data.return_time is not None:
            trip.return_time = data.return_time
        if data.carrier is not None:
            trip.carrier = data.carrier
        if data.transport is not None:
            trip.transport = data.transport
        await db.commit()
        await db.refresh(trip)
        return trip