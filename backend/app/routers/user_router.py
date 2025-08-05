from fastapi import APIRouter, Depends, HTTPException, status
from app.models import User, Role
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.database.database import get_db
from app.schemas import UserCreate, UserResponse
from app.utils.enums import UserTypeEnum
from datetime import datetime

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/", response_model=list[UserResponse])
def get_users(db: Session = Depends(get_db)):
    return db.query(User).all()


@router.get("/{user_id}", response_model=UserResponse)
def get_users(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404)
    return user


@router.post("/", status_code=201)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    try:
        roles = db.query(Role).filter(Role.id.in_(user.role_ids)).all()
        if len(roles) != len(user.role_ids):
            raise HTTPException(
                status_code=400,
                detail="Invalid role IDs",
            )
        new_user = User(**user.model_dump(exclude={"role_ids"}))
        new_user.roles = roles
        if new_user.user_type == UserTypeEnum.CUSTOMER:
            new_user.customer_reference = f"CUST-{datetime.now()}"
        db.add(new_user)
        db.commit()
    except IntegrityError:
        raise HTTPException(status_code=400)
    except Exception as e:
        print(e)
        raise HTTPException(status_code=500)


@router.put("/{user_id}")
def update_user(user_id: int, user_update: UserCreate, db: Session = Depends(get_db)):
    user = db.query(User).get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    try:
        for field, value in user_update.model_dump(exclude={"role_ids"}).items():
            setattr(user, field, value)

        if user_update.role_ids is not None:
            roles = db.query(Role).filter(Role.id.in_(user_update.role_ids)).all()
            if len(roles) != len(user_update.role_ids):
                raise HTTPException(status_code=400, detail="Invalid roles")
            user.roles = roles
        db.commit()
    except IntegrityError:
        raise HTTPException(status_code=400)
    except Exception as e:
        print(e)
        raise HTTPException(status_code=500)


@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    try:
        db.delete(user)
        db.commit()
    except IntegrityError:
        raise HTTPException(status_code=400)
    except Exception as e:
        print(e)
        raise HTTPException(status_code=500)
