from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from app.database import Users, get_db_session
from app.schema import UserCreate, UserRead, UserUpdate

user_router = APIRouter(prefix="/users")


@user_router.get("/", response_model=list[UserRead])
def get_users(db: Session = Depends(get_db_session)):
    users = db.exec(select(Users)).all()
    return users

@user_router.get("/{user_id}", response_model=UserRead)
def get_user(user_id: int, db: Session = Depends(get_db_session)):
    user = db.get(Users, user_id)
    if not user:
      raise HTTPException(status_code=404, detail="User not found!")
    return user

@user_router.delete("/{user_id}", response_model=UserRead)
def delete_user(user_id: int, db: Session = Depends(get_db_session)):
    user = db.get(Users, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found!")
    db.delete(user)
    db.commit()
    return user

@user_router.post("/", response_model=UserRead)
def create_user(user: UserCreate, db: Session = Depends(get_db_session)):
    db_user = db.exec(select(Users).where(Users.email == user.email)).all()
    if db_user:
      raise HTTPException(
        status_code=403, detail="This email address is already exist."
      )
    new_user = Users(
      name=user.name, email=user.email, password=user.password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user.model_dump()

@user_router.patch("/{user_id}", response_model=UserRead)
def update_user(user_id: int, user: UserUpdate, db: Session = Depends(get_db_session)):
    db_user = db.get(Users, user_id)
    if not db_user:
      raise HTTPException(status_code=404, detail="User not found!")
    if user.name:
      db_user.name = user.name
    if user.password:
      db_user.password = user.password
    if user.status:
      db_user.status = user.status
    db.commit()
    db.refresh(db_user)
    return db_user    