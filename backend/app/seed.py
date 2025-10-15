import os
from datetime import date
from sqlalchemy.orm import Session
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.models import Base, Ingrediente, Receta, IngredienteReceta, Compra

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@db:5432/recetario_db")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def seed_data():
    db = next(get_db())
    try:
        # Create tables if they don't exist (for initial setup without Alembic)
        Base.metadata.create_all(bind=engine)

        # Check if data already exists to prevent duplicates
        if db.query(Ingrediente).count() > 0:
            print("Database already seeded. Skipping.")
            return

        print("Seeding database with example data...")

        # Ingredientes
        ingrediente_harina = Ingrediente(nombre="Harina", unidad_medida="gramos")
        ingrediente_azucar = Ingrediente(nombre="Azúcar", unidad_medida="gramos")
        ingrediente_huevos = Ingrediente(nombre="Huevos", unidad_medida="unidades")
        ingrediente_chocolate = Ingrediente(nombre="Chocolate", unidad_medida="gramos")
        ingrediente_patatas = Ingrediente(nombre="Patatas", unidad_medida="gramos")

        db.add_all([ingrediente_harina, ingrediente_azucar, ingrediente_huevos, ingrediente_chocolate, ingrediente_patatas])
        db.commit()
        db.refresh(ingrediente_harina)
        db.refresh(ingrediente_azucar)
        db.refresh(ingrediente_huevos)
        db.refresh(ingrediente_chocolate)
        db.refresh(ingrediente_patatas)

        # Recetas
        receta_pastel_chocolate = Receta(
            nombre="Pastel de Chocolate",
            descripcion="Un delicioso pastel de chocolate casero.",
            categoria="Postre"
        )
        receta_tortilla_espanola = Receta(
            nombre="Tortilla Española",
            descripcion="Receta tradicional de tortilla de patatas.",
            categoria="Plato Principal"
        )

        db.add_all([receta_pastel_chocolate, receta_tortilla_espanola])
        db.commit()
        db.refresh(receta_pastel_chocolate)
        db.refresh(receta_tortilla_espanola)

        # IngredienteReceta (relationships)
        db.add_all([
            IngredienteReceta(id_receta=receta_pastel_chocolate.id_receta, id_ingrediente=ingrediente_harina.id_ingrediente, cantidad=200.0),
            IngredienteReceta(id_receta=receta_pastel_chocolate.id_receta, id_ingrediente=ingrediente_azucar.id_ingrediente, cantidad=150.0),
            IngredienteReceta(id_receta=receta_pastel_chocolate.id_receta, id_ingrediente=ingrediente_huevos.id_ingrediente, cantidad=3.0),
            IngredienteReceta(id_receta=receta_pastel_chocolate.id_receta, id_ingrediente=ingrediente_chocolate.id_ingrediente, cantidad=100.0),
            IngredienteReceta(id_receta=receta_tortilla_espanola.id_receta, id_ingrediente=ingrediente_huevos.id_ingrediente, cantidad=4.0),
            IngredienteReceta(id_receta=receta_tortilla_espanola.id_receta, id_ingrediente=ingrediente_patatas.id_ingrediente, cantidad=500.0)
        ])
        db.commit()

        # Compras
        db.add_all([
            Compra(id_ingrediente=ingrediente_harina.id_ingrediente, fecha_compra=date(2025, 10, 14), cantidad=1000.0),
            Compra(id_ingrediente=ingrediente_huevos.id_ingrediente, fecha_compra=date(2025, 10, 13), cantidad=12.0)
        ])
        db.commit()

        print("Database seeding complete.")

    except Exception as e:
        print(f"Error during seeding: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_data()
