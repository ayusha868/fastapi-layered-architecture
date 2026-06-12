from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import DBItem
from ..schemas import ItemCreate, ItemResponse

router = APIRouter(prefix="/items", tags=["Items Management"])

@router.get("/", response_model=list[ItemResponse])
def read_items(db: Session = Depends(get_db)):
    return db.query(DBItem).all()

@router.post("/", response_model=ItemResponse, status_code=201)
def create_item(item: ItemCreate, db: Session = Depends(get_db)):
    db_item = DBItem(**item.model_dump())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item