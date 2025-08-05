from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.database.database import get_db
from app.schemas import ApplicationCreate
from app.models import Application

router = APIRouter(prefix="/applications", tags=["applications"])


@router.post("/", status_code=201)
def create_application(app: ApplicationCreate, db: Session = Depends(get_db)):
    new_app = Application(**app.model_dump())
    try:
        db.add(new_app)
        db.commit()
    except IntegrityError as e:
        raise HTTPException(
            status_code=400,
        )
    except Exception:
        raise HTTPException(status_code=500)
