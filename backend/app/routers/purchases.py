from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from .. import crud, schemas
from ..database import get_db

router = APIRouter(
    prefix="/purchases",
    tags=["purchases"],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=schemas.Compra)
def create_compra(compra: schemas.CompraCreate, db: Session = Depends(get_db)):
    return crud.create_compra(db=db, compra=compra)

@router.get("/", response_model=List[schemas.Compra])
def read_compras(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    compras = crud.get_compras(db, skip=skip, limit=limit)
    return compras

@router.get("/{compra_id}", response_model=schemas.Compra)
def read_compra(compra_id: int, db: Session = Depends(get_db)):
    db_compra = crud.get_compra(db, compra_id=compra_id)
    if db_compra is None:
        raise HTTPException(status_code=404, detail="Compra not found")
    return db_compra

@router.put("/{compra_id}", response_model=schemas.Compra)
def update_compra(compra_id: int, compra: schemas.CompraCreate, db: Session = Depends(get_db)):
    db_compra = crud.update_compra(db, compra_id, compra)
    if db_compra is None:
        raise HTTPException(status_code=404, detail="Compra not found")
    return db_compra

@router.delete("/{compra_id}")
def delete_compra(compra_id: int, db: Session = Depends(get_db)):
    db_compra = crud.delete_compra(db, compra_id)
    if db_compra is None:
        raise HTTPException(status_code=404, detail="Compra not found")
    return {"detail": "Compra deleted"}
