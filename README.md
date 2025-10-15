# BiteCode Project

## Descripción del Proyecto

BiteCode es una aplicación web completa diseñada para la gestión eficiente de ingredientes, recetas y compras. Este sistema permite a los usuarios llevar un control detallado de su inventario de ingredientes, crear y organizar recetas utilizando los ingredientes disponibles, y registrar las compras realizadas para reabastecer el stock. Es ideal para pequeños negocios de alimentos, cocineros caseros o cualquier persona que necesite una herramienta robusta para la administración de su cocina o despensa.

## Explicación Técnica

El proyecto BiteCode está construido como una aplicación full-stack, utilizando una arquitectura de microservicios (o al menos una clara separación entre frontend y backend) y desplegado mediante Docker para facilitar su portabilidad y escalabilidad.

### Tecnologías Utilizadas:

*   **Backend:**
    *   **Python:** Lenguaje principal para la lógica del servidor.
    *   **FastAPI:** Framework web moderno y rápido para construir APIs RESTful. Proporciona validación de datos automática, serialización y documentación interactiva (Swagger UI/ReDoc).
    *   **SQLAlchemy:** ORM (Object-Relational Mapper) para interactuar con la base de datos de manera eficiente y orientada a objetos.
    *   **Alembic:** Herramienta de migraciones de base de datos para gestionar cambios en el esquema de la base de datos de forma controlada.
    *   **Base de Datos:** (Asumimos PostgreSQL o similar, ya que es común con FastAPI y Docker Compose).

*   **Frontend:**
    *   **React:** Biblioteca de JavaScript para construir interfaces de usuario interactivas y dinámicas.
    *   **TypeScript:** Superset de JavaScript que añade tipado estático, mejorando la mantenibilidad y detectando errores en tiempo de desarrollo.
    *   **Tailwind CSS:** Framework CSS utility-first para un diseño rápido y altamente personalizable.
    *   **Vite/Create React App:** Herramienta de construcción para el desarrollo frontend (inferido por la estructura de archivos).

*   **Contenedores y Orquestación:**
    *   **Docker:** Plataforma para desarrollar, enviar y ejecutar aplicaciones en contenedores.
    *   **Docker Compose:** Herramienta para definir y ejecutar aplicaciones Docker multi-contenedor.

### Arquitectura:

La aplicación se divide en dos componentes principales:

1.  **Backend (API RESTful):** Desarrollado con Python y FastAPI, expone endpoints para la gestión de ingredientes, recetas y compras. Se comunica con la base de datos a través de SQLAlchemy.
2.  **Frontend (Interfaz de Usuario):** Desarrollado con React y TypeScript, consume la API del backend para mostrar y manipular los datos.

Ambos componentes están encapsulados en contenedores Docker separados, lo que permite un desarrollo, despliegue y escalado independiente. `docker-compose.yml` orquesta estos contenedores, incluyendo la base de datos, para que funcionen como una única aplicación.

## Cómo Poner en Marcha el Proyecto

Asegúrate de tener Docker y Docker Compose instalados en tu sistema.

### Requisitos Previos:

*   **Docker Desktop** (para Windows) o **Docker Engine y Docker Compose** (para Linux).

### 1. Clonar el Repositorio

Abre tu terminal o Git Bash y ejecuta el siguiente comando para clonar el proyecto:

```bash
git clone <URL_DEL_REPOSITORIO>
cd BiteCode
```
*(Reemplaza `<URL_DEL_REPOSITORIO>` con la URL real de tu repositorio)*

### 2. Configuración del Entorno

Crea un archivo `.env` en la raíz del proyecto (al mismo nivel que `docker-compose.yml`) y añade las variables de entorno necesarias. Un ejemplo básico podría ser:

```
# .env
DATABASE_URL=postgresql://user:password@db:5432/mydatabase
SECRET_KEY=your_super_secret_key
```
*(Asegúrate de ajustar los valores según tus necesidades y la configuración de tu base de datos en `docker-compose.yml`)*

### 3. Iniciar la Aplicación con Docker Compose

Navega a la raíz del proyecto donde se encuentra el archivo `docker-compose.yml`.

#### En Windows (usando Docker Desktop)

1.  Abre **Docker Desktop** y asegúrate de que esté en ejecución.
2.  Abre tu terminal (CMD, PowerShell o Git Bash) en la raíz del proyecto.
3.  Ejecuta el siguiente comando para construir las imágenes y levantar los servicios:

    ```bash
    docker-compose up --build -d
    ```
    *   `--build`: Construye las imágenes de Docker desde cero (necesario la primera vez o después de cambios en los Dockerfiles).
    *   `-d`: Ejecuta los contenedores en segundo plano (detached mode).

4.  Espera unos minutos a que todos los servicios se inicien y la base de datos se inicialice.

#### En Linux

1.  Abre tu terminal en la raíz del proyecto.
2.  Ejecuta el siguiente comando para construir las imágenes y levantar los servicios:

    ```bash
    docker-compose up --build -d
    ```
    *   `--build`: Construye las imágenes de Docker desde cero (necesario la primera vez o después de cambios en los Dockerfiles).
    *   `-d`: Ejecuta los contenedores en segundo plano (detached mode).

3.  Espera unos minutos a que todos los servicios se inicien y la base de datos se inicialice.

### 4. Acceder a la Aplicación

Una vez que todos los contenedores estén en funcionamiento:

*   **Frontend:** Abre tu navegador web y navega a `http://localhost:3000` (o el puerto configurado para el frontend).
*   **Backend API (Documentación):** Puedes acceder a la documentación interactiva de la API (Swagger UI) en `http://localhost:8000/docs` (o el puerto configurado para el backend).

### 5. Detener la Aplicación

Para detener y eliminar los contenedores, redes y volúmenes creados por Docker Compose, ejecuta en la raíz del proyecto:

```bash
docker-compose down
```

Para detener solo los contenedores sin eliminarlos:

```bash
docker-compose stop
```

¡Listo! Con estos pasos, deberías tener el proyecto BiteCode funcionando en tu entorno.