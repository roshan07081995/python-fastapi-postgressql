from fastapi import FastAPI, Response, status, HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session
from .. import models, schemas, utils
from .. database import get_db

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.UserResponse)
async def create_user(payload: schemas.UserBase, db: Session  = Depends(get_db)):
    pwd_contexted_password = utils.hash(payload.password)
    payload.password = pwd_contexted_password

    user_dict = models.User(**payload.dict())
    db.add(user_dict)
    db.commit()
    db.refresh(user_dict)
    return user_dict

@router.get("/{id}", response_model=schemas.UserResponse)
async def get_user(id: int, db: Session  = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == id).first()
    if user:
        return user
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"user with id: {id} was not found")