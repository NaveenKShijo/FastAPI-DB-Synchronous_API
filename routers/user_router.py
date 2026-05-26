from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session

import crud
import schemas
from database import get_db 

router = APIRouter(prefix = "/users", tags = ['Users']) # tags is used to group the API endpoints of this resource in Swagger UI

@router.get("/", response_model = list[schemas.UserResponse])
def get_users(name: str = None, skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    # FastAPI automatically registers name, skip & limit as query parameters.
    # http://127.0.0.1:8000/users/?skip=0&limit=5&name=Naveen

    return crud.get_users(db, skip, limit, name)

@router.get("/{user_id}", response_model = schemas.UserResponse)    
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = crud.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code = 404, detail="User Not Found")
    return user

@router.post("/", response_model = schemas.UserResponse)
def create_user(user: schemas.UserCreate, db:Session = Depends(get_db)):
    return crud.create_user(db, user)

@router.delete("/{user_id}", response_model = schemas.UserResponse)    
def delete_user(user_id: int, db: Session = Depends(get_db)):   
    user = crud.delete_user(db, user_id)
    if not user:
        raise HTTPException(status_code = 404, detail = 'User Not Found')
    return user

@router.put("/{user_id}", response_model = schemas.UserResponse)
def update_user(user_id: int, user_data: schemas.UserUpdate, db: Session = Depends(get_db)):
    user = crud.update_user(db, user_id, user_data)
    if not user:
        raise HTTPException(status_code = 404, detail = "User Not Found")
    return user

@router.patch("/{user_id}", response_model = schemas.UserResponse)
def patch_user(user_id: int, user_data: schemas.UserPatch, db: Session = Depends(get_db)):
    user = crud.patch_user(db, user_id, user_data)
    if not user:
        raise HTTPException(status_code = 404, detail = "User Not Found")
    return user
