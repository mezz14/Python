import json
import pandas as pd
from sqlalchemy import create_engine, text

# ---------- CONFIGURA TU CONEXIÓN ----------
usuario = "root"                  # usuario MySQL
password = "Yo14032006%"          # contraseña MySQL
host = "localhost"                # normalmente localhost
puerto = 3306                     # puerto por defecto de MySQL
basedatos = "UniDeLuque"          # base de datos

# Crear engine de SQLAlchemy
engine = create_engine(f"mysql+pymysql://{usuario}:{password}@{host}:{puerto}/{basedatos}")

# ---------- LEER JSON ----------
ruta_json = r"C:\Data\universidad.json"  
with open(ruta_json, "r", encoding="utf-8") as f:
    data = json.load(f)

# ---------- CREAR DATAFRAMES ----------
df_alumnos = pd.DataFrame(data["alumnos"])
df_carreras = pd.DataFrame(data["carreras"])
df_materias = pd.DataFrame(data["materias"])

# ---------- CREAR TABLAS EN MYSQL CON RELACIONES ----------
with engine.connect() as conn:
    conn.execute(text("SET FOREIGN_KEY_CHECKS=0;"))
    
    # Borrar si ya existían (para evitar choques de tipos)
    conn.execute(text("DROP TABLE IF EXISTS alumnos;"))
    conn.execute(text("DROP TABLE IF EXISTS materias;"))
    conn.execute(text("DROP TABLE IF EXISTS carreras;"))
    
    # Crear tabla carreras
    conn.execute(text("""
        CREATE TABLE carreras (
            id_carrera INT PRIMARY KEY,
            nombre_carrera VARCHAR(255) NOT NULL
        );
    """))
    
    # Crear tabla materias
    conn.execute(text("""
        CREATE TABLE materias (
            id_materia INT PRIMARY KEY,
            nombre_materia VARCHAR(255) NOT NULL,
            id_carrera INT,
            FOREIGN KEY (id_carrera) REFERENCES carreras(id_carrera)
        );
    """))
    
    # Crear tabla alumnos
    conn.execute(text("""
        CREATE TABLE alumnos (
            id_alumno INT PRIMARY KEY,
            nombre VARCHAR(255) NOT NULL,
            id_carrera INT,
            FOREIGN KEY (id_carrera) REFERENCES carreras(id_carrera)
        );
    """))
    
    conn.execute(text("SET FOREIGN_KEY_CHECKS=1;"))

# ---------- CARGAR DATOS EN LAS TABLAS ----------
with engine.begin() as conn:
    df_carreras.to_sql("carreras", con=conn, if_exists="append", index=False)
    df_materias.to_sql("materias", con=conn, if_exists="append", index=False)
    df_alumnos.to_sql("alumnos", con=conn, if_exists="append", index=False)

print("✅ Datos cargados correctamente en MySQL Workbench")
