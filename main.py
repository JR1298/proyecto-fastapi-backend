from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

# --- 3. Simulación de base de datos sobre libros ---
# Tarea: Cambiar nombre y agregar elementos
biblioteca_it_conkal = {
    101: "Introducción a FastAPI",
    102: "Sistemas Distribuidos",
    103: "Seguridad en Redes"
}

# --- 2. Endpoint GET básico ---
# Tarea: Cambiar ruta, contenido y nombre funcional
@app.get("/info-servidor")
def obtener_info_general():
    return {
        "institucion": "IT Conkal",
        "materia": "Tecnología Backend Moderna",
        "estado": "Servidor funcionando correctamente"
    }

# --- 4. Endpoint con parámetro de ruta ---
# Tarea: Cambiar nombre de ruta y variables
@app.get("/biblioteca/consultar/{id_libro}")
def consultar_libro_por_id(id_libro: int):
    # Explicación: Si el id_libro no existe en el diccionario, 
    # Python lanzará un error interno (KeyError) y el servidor devolverá un Error 500.
    titulo = biblioteca_it_conkal[id_libro]
    return {"libro_hallado": titulo}

# --- 5. Validación con manejo de error (404) ---
# Tarea: Personalizar mensaje y detail
@app.get("/biblioteca/validar/{id_libro}")
def buscar_libro_seguro(id_libro: int):
    if id_libro in biblioteca_it_conkal:
        return {"id": id_libro, "titulo": biblioteca_it_conkal[id_libro]}
    else:
        # Explicación: Error 404 es para recursos NO encontrados (culpa del cliente).
        # Error 500 es un error de código o servidor (culpa del programador).
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "error_tipo": "RECURSO_INEXISTENTE",
                "id_solicitado": id_libro,
                "mensaje_ayuda": "El libro no se encuentra en el inventario actual"
            }
        )

# --- 7. Modelo de respuesta con Pydantic ---
# Tarea: Cambiar nombre y atributos
class LibroDetalle(BaseModel):
    id: int
    titulo: str

# --- 9. Modelo con validaciones (Field) ---
# Tarea: Agregar validaciones (longitud mínima)
class LibroValidado(BaseModel):
    # ge=0: Greater or Equal to 0 (El número no puede ser negativo)
    id: int = Field(ge=0, description="El ID debe ser mayor o igual a 0")
    # None permite que el campo sea opcional si no se envía
    titulo: str | None = Field(default=None, min_length=3, max_length=50)

# --- 10. Modelo para recibir datos (Body) ---
# Tarea: Cambiar atributos y definir obligatorios
class LibroEntrada(BaseModel):
    nombre: str  # Obligatorio
    cantidad_paginas: int  # Obligatorio
    categoria: str | None = "Sin categoría" # Opcional

# --- 8. Endpoint POST con response_model ---
# Tarea: Cambiar ruta y lógica
@app.post("/biblioteca/registro-rapido", response_model=LibroDetalle, status_code=status.HTTP_201_CREATED)
def registrar_nombre_libro(titulo_nuevo: str):
    # Explicación: El ID se genera dinámicamente tomando el total actual + 101
    nuevo_id = 100 + len(biblioteca_it_conkal) + 1
    biblioteca_it_conkal[nuevo_id] = titulo_nuevo
    # Explicación: El código 201 Created se usa para confirmar que un nuevo recurso fue creado.
    return {"id": nuevo_id, "titulo": titulo_nuevo}

# --- 11. Endpoint POST con body JSON ---
# Tarea: Ajustar lógica y explicar falta de datos
@app.post("/biblioteca/crear-completo", response_model=LibroValidado, status_code=status.HTTP_201_CREATED)
def crear_desde_json(libro: LibroEntrada):
    nuevo_id = 100 + len(biblioteca_it_conkal) + 1
    biblioteca_it_conkal[nuevo_id] = libro.nombre
    
    # Explicación: Si falta un dato obligatorio (como 'nombre'), FastAPI devuelve 
    # automáticamente un error 422 (Unprocessable Entity) informando el error al cliente.
    return {
        "id": nuevo_id,
        "titulo": libro.nombre
    }