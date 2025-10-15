from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from .. import crud, schemas
from ..database import get_db

router = APIRouter(
    prefix="/ingredients",
    tags=["ingredients"],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=schemas.Ingrediente)
def create_ingrediente(ingrediente: schemas.IngredienteCreate, db: Session = Depends(get_db)):
    db_ingrediente = crud.get_ingrediente_by_nombre(db, nombre=ingrediente.nombre)
    if db_ingrediente:
        raise HTTPException(status_code=400, detail="Ingrediente already registered")
    return crud.create_ingrediente(db=db, ingrediente=ingrediente)

@router.get("/", response_model=List[schemas.Ingrediente])
def read_ingredientes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    ingredientes = crud.get_ingredientes(db, skip=skip, limit=limit)
    return ingredientes

@router.get("/{ingrediente_id}", response_model=schemas.Ingrediente)
def read_ingrediente(ingrediente_id: int, db: Session = Depends(get_db)):
    db_ingrediente = crud.get_ingrediente(db, ingrediente_id=ingrediente_id)
    if db_ingrediente is None:
        raise HTTPException(status_code=404, detail="Ingrediente not found")
    return db_ingrediente

@router.put("/{ingrediente_id}", response_model=schemas.Ingrediente)
def update_ingrediente(ingrediente_id: int, ingrediente: schemas.IngredienteCreate, db: Session = Depends(get_db)):
    db_ingrediente = crud.update_ingrediente(db, ingrediente_id, ingrediente)
    if db_ingrediente is None:
        raise HTTPException(status_code=404, detail="Ingrediente not found")
    return db_ingrediente

@router.delete("/{ingrediente_id}")
def delete_ingrediente(ingrediente_id: int, db: Session = Depends(get_db)):
    db_ingrediente = crud.delete_ingrediente(db, ingrediente_id)
    if db_ingrediente is None:
        raise HTTPException(status_code=404, detail="Ingrediente not found")
    return {"detail": "Ingrediente deleted"}
