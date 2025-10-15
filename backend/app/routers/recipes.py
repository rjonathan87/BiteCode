from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, joinedload
from typing import List, Optional

from .. import crud, schemas, models
from ..database import get_db

router = APIRouter(
    prefix="/recipes",
    tags=["recipes"],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=schemas.Receta)
def create_receta(receta: schemas.RecetaCreate, db: Session = Depends(get_db)):
    return crud.create_receta(db=db, receta=receta)

@router.get("/", response_model=List[schemas.Receta])
def read_recetas(skip: int = 0, limit: int = 100, category: Optional[str] = None, search: Optional[str] = None, db: Session = Depends(get_db)):
    recetas = crud.get_recetas(db, skip=skip, limit=limit, categoria=category, search=search)
    return recetas

@router.get("/{receta_id}", response_model=schemas.Receta)
def read_receta(receta_id: int, db: Session = Depends(get_db)):
    db_receta = crud.get_receta(db, receta_id=receta_id)
    if db_receta is None:
        raise HTTPException(status_code=404, detail="Receta not found")
    return db_receta

@router.put("/{receta_id}", response_model=schemas.Receta)
def update_receta(receta_id: int, receta: schemas.RecetaCreate, db: Session = Depends(get_db)):
    db_receta = crud.update_receta(db, receta_id, receta)
    if db_receta is None:
        raise HTTPException(status_code=404, detail="Receta not found")
    return db_receta

@router.delete("/{receta_id}")
def delete_receta(receta_id: int, db: Session = Depends(get_db)):
    db_receta = crud.delete_receta(db, receta_id)
    if db_receta is None:
        raise HTTPException(status_code=404, detail="Receta not found")
    return {"detail": "Receta deleted"}

@router.get("/available/", response_model=List[schemas.Receta])
def get_available_recipes(
    ingredient_ids: List[int] = Query(..., description="List of available ingredient IDs"),
    db: Session = Depends(get_db)
):
    # Get all recipes
    all_recipes = db.query(models.Receta).options(joinedload(models.Receta.ingredientes_recetas)).all()
    available_recipes = []

    for recipe in all_recipes:
        # Get ingredients required for the current recipe
        required_ingredients = recipe.ingredientes_recetas

        # Check if all required ingredients are in the available_ingredient_ids list
        is_available = True
        for req_ing in required_ingredients:
            if req_ing.id_ingrediente not in ingredient_ids:
                is_available = False
                break
        
        if is_available:
            # Manually construct the Pydantic Receta object with nested ingredients
            recipe_schema = schemas.Receta.from_orm(recipe)
            recipe_schema.ingredientes_recetas = [
                schemas.IngredienteReceta.from_orm(ir) for ir in required_ingredients
            ]
            available_recipes.append(recipe_schema)

    return available_recipes
