from pydantic import BaseModel
from typing import List, Optional
from datetime import date

class IngredienteBase(BaseModel):
    nombre: str
    unidad_medida: str

class IngredienteCreate(IngredienteBase):
    pass

class Ingrediente(IngredienteBase):
    id_ingrediente: int

    class Config:
        from_attributes = True

class IngredienteRecetaBase(BaseModel):
    id_ingrediente: int
    cantidad: float

class IngredienteRecetaCreate(IngredienteRecetaBase):
    pass

class IngredienteReceta(IngredienteRecetaBase):
    id_receta: int

    class Config:
        from_attributes = True

class RecetaBase(BaseModel):
    nombre: str
    descripcion: str
    categoria: Optional[str] = None

class RecetaCreate(RecetaBase):
    ingredientes_recetas: List[IngredienteRecetaCreate]

class Receta(RecetaBase):
    id_receta: int
    ingredientes_recetas: List[IngredienteReceta]

    class Config:
        from_attributes = True

class CompraBase(BaseModel):
    id_ingrediente: int
    fecha_compra: date
    cantidad: float

class CompraCreate(CompraBase):
    pass

class Compra(CompraBase):
    id_compra: int

    class Config:
        from_attributes = True