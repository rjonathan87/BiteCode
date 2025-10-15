from sqlalchemy.orm import Session, joinedload
from . import models, schemas

# Ingredientes
def get_ingrediente(db: Session, ingrediente_id: int):
    return db.query(models.Ingrediente).filter(models.Ingrediente.id_ingrediente == ingrediente_id).first()

def get_ingrediente_by_nombre(db: Session, nombre: str):
    return db.query(models.Ingrediente).filter(models.Ingrediente.nombre == nombre).first()

def get_ingredientes(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Ingrediente).offset(skip).limit(limit).all()

def create_ingrediente(db: Session, ingrediente: schemas.IngredienteCreate):
    db_ingrediente = models.Ingrediente(nombre=ingrediente.nombre, unidad_medida=ingrediente.unidad_medida)
    db.add(db_ingrediente)
    db.commit()
    db.refresh(db_ingrediente)
    return db_ingrediente

def update_ingrediente(db: Session, ingrediente_id: int, ingrediente: schemas.IngredienteCreate):
    db_ingrediente = get_ingrediente(db, ingrediente_id)
    if db_ingrediente:
        db_ingrediente.nombre = ingrediente.nombre
        db_ingrediente.unidad_medida = ingrediente.unidad_medida
        db.commit()
        db.refresh(db_ingrediente)
    return db_ingrediente

def delete_ingrediente(db: Session, ingrediente_id: int):
    db_ingrediente = get_ingrediente(db, ingrediente_id)
    if db_ingrediente:
        db.delete(db_ingrediente)
        db.commit()
    return db_ingrediente

# Recetas
def get_receta(db: Session, receta_id: int):
    return db.query(models.Receta).options(joinedload(models.Receta.ingredientes_recetas)).filter(models.Receta.id_receta == receta_id).first()

def get_recetas(db: Session, skip: int = 0, limit: int = 100, categoria: str = None, search: str = None):
    query = db.query(models.Receta).options(joinedload(models.Receta.ingredientes_recetas))
    if categoria:
        query = query.filter(models.Receta.categoria == categoria)
    if search:
        query = query.filter(
            (models.Receta.nombre.ilike(f'%{search}%')) |
            (models.Receta.descripcion.ilike(f'%{search}%'))
        )
    return query.offset(skip).limit(limit).all()

def create_receta(db: Session, receta: schemas.RecetaCreate):
    db_receta = models.Receta(nombre=receta.nombre, descripcion=receta.descripcion, categoria=receta.categoria)
    db.add(db_receta)
    db.commit()
    db.refresh(db_receta)

    for ingrediente_receta_data in receta.ingredientes_recetas:
        db_ingrediente_receta = models.IngredienteReceta(
            id_receta=db_receta.id_receta,
            id_ingrediente=ingrediente_receta_data.id_ingrediente,
            cantidad=ingrediente_receta_data.cantidad
        )
        db.add(db_ingrediente_receta)
    db.commit()
    db.refresh(db_receta, attribute_names=["ingredientes_recetas"])
    
    # Manually construct the Pydantic Receta object with nested ingredients
    receta_schema = schemas.Receta.from_orm(db_receta)
    receta_schema.ingredientes_recetas = [
        schemas.IngredienteReceta.from_orm(ir) for ir in db_receta.ingredientes_recetas
    ]
    return receta_schema

def update_receta(db: Session, receta_id: int, receta: schemas.RecetaCreate):
    db_receta = db.query(models.Receta).options(joinedload(models.Receta.ingredientes_recetas)).filter(models.Receta.id_receta == receta_id).first()
    if db_receta:
        db_receta.nombre = receta.nombre
        db_receta.descripcion = receta.descripcion
        db_receta.categoria = receta.categoria
        
        # Update ingredientes_recetas
        db.query(models.IngredienteReceta).filter(models.IngredienteReceta.id_receta == receta_id).delete()
        for ingrediente_receta_data in receta.ingredientes_recetas:
            db_ingrediente_receta = models.IngredienteReceta(
                id_receta=receta_id,
                id_ingrediente=ingrediente_receta_data.id_ingrediente,
                cantidad=ingrediente_receta_data.cantidad
            )
            db.add(db_ingrediente_receta)

        db.commit()
        db.refresh(db_receta, attribute_names=["ingredientes_recetas"])
        
        # Manually construct the Pydantic Receta object with nested ingredients
        receta_schema = schemas.Receta.from_orm(db_receta)
        receta_schema.ingredientes_recetas = [
            schemas.IngredienteReceta.from_orm(ir) for ir in db_receta.ingredientes_recetas
        ]
        return receta_schema
    return None

def delete_receta(db: Session, receta_id: int):
    db_receta = get_receta(db, receta_id)
    if db_receta:
        db.query(models.IngredienteReceta).filter(models.IngredienteReceta.id_receta == receta_id).delete()
        db.delete(db_receta)
        db.commit()
    return db_receta

# Compras
def get_compra(db: Session, compra_id: int):
    return db.query(models.Compra).filter(models.Compra.id_compra == compra_id).first()

def get_compras(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Compra).offset(skip).limit(limit).all()

def create_compra(db: Session, compra: schemas.CompraCreate):
    db_compra = models.Compra(id_ingrediente=compra.id_ingrediente, fecha_compra=compra.fecha_compra, cantidad=compra.cantidad)
    db.add(db_compra)
    db.commit()
    db.refresh(db_compra)
    return db_compra

def update_compra(db: Session, compra_id: int, compra: schemas.CompraCreate):
    db_compra = get_compra(db, compra_id)
    if db_compra:
        db_compra.id_ingrediente = compra.id_ingrediente
        db_compra.fecha_compra = compra.fecha_compra
        db_compra.cantidad = compra.cantidad
        db.commit()
        db.refresh(db_compra)
    return db_compra

def delete_compra(db: Session, compra_id: int):
    db_compra = get_compra(db, compra_id)
    if db_compra:
        db.delete(db_compra)
        db.commit()
    return db_compra
