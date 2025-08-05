from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.database.database import get_db
from app.schemas import CompanyBase, CompanyResponse
from app.models import Company

router = APIRouter(prefix="/companies", tags=["companies"])


@router.get("/", response_model=list[CompanyResponse])
def get_users(db: Session = Depends(get_db)):
    return db.query(Company).all()


@router.post("/", status_code=201)
def create_company(company: CompanyBase, db: Session = Depends(get_db)):
    new_company = Company(
        **company.model_dump(),
    )
    try:
        db.add(new_company)
        db.commit()
    except IntegrityError as e:
        raise HTTPException(
            status_code=400,
        )
    except Exception as e:
        print(e)
        raise HTTPException(status_code=500)

