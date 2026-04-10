# 1. Importación de librería
import requests

# URL base local (cuando despliegues en Render, cambiarás esta URL por la pública)
URL_BASE = "http://127.0.0.1:8000"

# 2. Prueba GET básica
def prueba_get_info():
    print("--- 2. PRUEBA GET BÁSICA ---")
    # Consumimos la ruta que creamos en main.py
    respuesta = requests.get(f"{URL_BASE}/info-servidor")
    
    print("JSON devuelto:", respuesta.json())
    print("Código de estado:", respuesta.status_code)
    # Explicación del resultado: El servidor nos devuelve un código 200 (OK) 
    # y el JSON con la información general de la API de IT Conkal.

# 3. Manejo de error 404
def prueba_error_404():
    print("\n--- 3. PRUEBA DE ERROR 404 ---")
    # Buscamos el ID 999, el cual sabemos que no existe en nuestra biblioteca
    respuesta = requests.get(f"{URL_BASE}/biblioteca/validar/999")
    
    if respuesta.status_code == 404:
        # Extraemos el diccionario 'detail' que configuramos en HTTPException
        detail = respuesta.json()["detail"]
        print("Tipo de Error:", detail["error_tipo"])
        print("ID Solicitado:", detail["id_solicitado"])
        print("Sugerencia:", detail["mensaje_ayuda"])
    else:
        print(respuesta.json())
        
    # Justificación: Ocurre porque la lógica de nuestro endpoint evalúa si la llave (999) 
    # está en el diccionario. Como no está, lanza una excepción controlada 404 Not Found.

# 4. POST con parámetros (params)
def prueba_post_params():
    print("\n--- 4. PRUEBA POST CON PARÁMETROS ---")
    # Enviamos el dato a través de la URL (Query Parameter)
    respuesta = requests.post(
        f"{URL_BASE}/biblioteca/registro-rapido",
        params={"titulo_nuevo": "Internet de las Cosas"}
    )
    
    print("Respuesta:", respuesta.json())
    print("Código de estado:", respuesta.status_code)
    
    # Explicación: El parámetro viaja adjunto a la URL 
    # (?titulo_nuevo=Internet+de+las+Cosas). FastAPI lo detecta automáticamente 
    # como un parámetro de la función 'registrar_nombre_libro' y procesa el registro.

# 5. POST con JSON (body)
def prueba_post_json():
    print("\n--- 5. PRUEBA POST CON JSON (BODY) ---")
    # Enviamos un objeto JSON en el cuerpo de la petición.
    # Los atributos deben coincidir con el modelo 'LibroEntrada' de main.py
    respuesta = requests.post(
        f"{URL_BASE}/biblioteca/crear-completo",
        json={
            "nombre": "Sistemas Embebidos con ESP32",
            "cantidad_paginas": 320,
            "categoria": "Electrónica"
        }
    )
    
    print("JSON decodificado:", respuesta.json())
    print("status:", respuesta.status_code)
    print("content-type:", respuesta.headers.get("content-type"))
    print("text (crudo):", respuesta.text)
    
    # Relación con el modelo: FastAPI toma el texto crudo (JSON string), 
    # lo convierte mediante Pydantic al modelo 'LibroEntrada', valida que 
    # no falten datos obligatorios y recién ahí ejecuta el código de la función.

# Bloque principal de ejecución
if __name__ == "__main__":
    prueba_get_info()
    prueba_error_404()
    prueba_post_params()
    prueba_post_json()