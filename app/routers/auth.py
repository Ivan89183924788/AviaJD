from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from app.schemas.user import UserCreate, UserLogin
from app.services.user_service import UserService
from database import get_db

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register")
async def register(data:UserCreate,db:AsyncSession=Depends(get_db)):
    return await UserService.create_user(db,data)
# @router.post("/login")
# async def login(data:UserLogin,db:AsyncSession=Depends(get_db)):
#     user = await UserService.login(db,data.email,data.password)
#     if not user:
#         raise HTTPException(status_code=401,detail="Incorrect email or password")
#     return {"message":"login success","user_id":user.id}

@router.post("/login")
async def login(data: UserLogin, db: AsyncSession = Depends(get_db)):
    user = await UserService.login(db, data.email, data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Incorrect email or password")

    # Возвращаем ровно то, что нужно фронтенду
    return {
        "id": user.id,
        "email": user.email,
        "role": user.role,
        "full_name": user.full_name,  # если есть в модели, иначе можно убрать
    }

