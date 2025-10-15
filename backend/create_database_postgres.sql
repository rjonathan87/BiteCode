BEGIN;

CREATE TABLE alembic_version (
    version_num VARCHAR(32) NOT NULL,
    CONSTRAINT alembic_version_pkc PRIMARY KEY (version_num)
);

-- Running upgrade  -> 0001_initial_migration

CREATE TABLE ingredientes (
    id_ingrediente SERIAL NOT NULL,
    nombre VARCHAR,
    unidad_medida VARCHAR,
    PRIMARY KEY (id_ingrediente)
);

CREATE INDEX ix_ingredientes_id_ingrediente ON ingredientes (id_ingrediente);

CREATE UNIQUE INDEX ix_ingredientes_nombre ON ingredientes (nombre);

CREATE TABLE recetas (
    id_receta SERIAL NOT NULL,
    nombre VARCHAR,
    descripcion TEXT,
    categoria VARCHAR,
    PRIMARY KEY (id_receta)
);

CREATE INDEX ix_recetas_id_receta ON recetas (id_receta);

CREATE INDEX ix_recetas_nombre ON recetas (nombre);

CREATE TABLE compras (
    id_compra SERIAL NOT NULL,
    id_ingrediente INTEGER,
    fecha_compra DATE,
    cantidad FLOAT,
    PRIMARY KEY (id_compra),
    FOREIGN KEY(id_ingrediente) REFERENCES ingredientes (id_ingrediente)
);

CREATE INDEX ix_compras_id_compra ON compras (id_compra);

CREATE TABLE ingredientes_recetas (
    id_ingrediente INTEGER NOT NULL,
    id_receta INTEGER NOT NULL,
    cantidad FLOAT,
    PRIMARY KEY (id_ingrediente, id_receta),
    FOREIGN KEY(id_ingrediente) REFERENCES ingredientes (id_ingrediente),
    FOREIGN KEY(id_receta) REFERENCES recetas (id_receta)
);

INSERT INTO alembic_version (version_num) VALUES ('0001_initial_migration') RETURNING alembic_version.version_num;

COMMIT;