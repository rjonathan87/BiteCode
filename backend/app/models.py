from sqlalchemy import Column, Integer, String, Text, Float, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Ingrediente(Base):
    __tablename__ = "ingredientes"

    id_ingrediente = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, unique=True, index=True)
    unidad_medida = Column(String)

    ingredientes_recetas = relationship("IngredienteReceta", back_populates="ingrediente")
    compras = relationship("Compra", back_populates="ingrediente")

class Receta(Base):
    __tablename__ = "recetas"

    id_receta = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, index=True)
    descripcion = Column(Text)
    categoria = Column(String, nullable=True) # Added as per plan_creacion_sistema.md

    ingredientes_recetas = relationship("IngredienteReceta", back_populates="receta", cascade="all, delete-orphan")

class IngredienteReceta(Base):
    __tablename__ = "ingredientes_recetas"

    id_ingrediente = Column(Integer, ForeignKey("ingredientes.id_ingrediente"), primary_key=True)
    id_receta = Column(Integer, ForeignKey("recetas.id_receta"), primary_key=True)
    cantidad = Column(Float)

    ingrediente = relationship("Ingrediente", back_populates="ingredientes_recetas")
    receta = relationship("Receta", back_populates="ingredientes_recetas")

class Compra(Base):
    __tablename__ = "compras"

    id_compra = Column(Integer, primary_key=True, index=True)
    id_ingrediente = Column(Integer, ForeignKey("ingredientes.id_ingrediente"))
    fecha_compra = Column(Date)
    cantidad = Column(Float)

    ingrediente = relationship("Ingrediente", back_populates="compras")
