from main import ejecutar_scraping
from flask import Flask, jsonify
import threading
import uuid

# Guardará los resultados que devuelva la API
resultados = {}

# Bloquea los hilos para que no haya errores de sincronización
locks = {}

# Iniciar el objeto FLASK para la API
api = Flask("API_Web_Scraping")


def tarea_webscraping(request_id, web, accion, id_usuario):
    # Empieza las tareas y tiene control de errores
    try:
        resultado = ejecutar_scraping(web, [accion], id_usuario)  # Obtiene el resultado del scraping

        if "obtener" in accion and resultado == "":
            resultado = f"Error - El usuario '{id_usuario}' no está en la web"  # Si no obtiene resultado, no existe

    except FileNotFoundError:
        resultado = f"No existe ningún archivo con el nombre {web}.json"  # No existe la automatización de esa web

    except KeyError:
        resultado = f"Error: No existe ninguna acción con el nombre de {accion}"  # No existe una acción con ese nombre

    # Guardamos el resultado en el diccionario
    with locks[request_id]:
        resultados[request_id] = resultado


@api.route('/<web>/', methods=['GET'])
@api.route('/<web>/<accion>/', defaults={'parametro': None}, methods=['GET'])
@api.route('/<web>/<accion>/<parametro>', methods=['GET'])
def peticion(web=None, accion=None, parametro=None):
    # No se introduce el parámetro acción, devuelve error
    if not accion:
        return jsonify({"error": "El parámetro 'acción' es obligatorio",
                        "formato": "/web/accion"
                        })

    # Crea un UUID (identificador) para cada una de las peticiones
    request_id = str(uuid.uuid4())

    # Añade el valor 'None' a los resultados porque aún no se ha ejecutado la acción
    resultados[request_id] = None

    # Bloquea el hilo para que no se obtengan los datos antes de que los tenga
    locks[request_id] = threading.Lock()

    hilo = threading.Thread(target=tarea_webscraping, args=(request_id, web, accion, parametro))  # Crea el hilo
    hilo.start()  # Empieza el hilo

    # Para el hilo hasta que tenga el resultado
    hilo.join()

    # Bloqueamos el acceso concurrente para extraer y eliminar de forma segura el resultado de esta petición
    with locks[request_id]:
        resultado = resultados.pop(request_id)

    # Eliminamos el lock, ya que, la petición ha terminado y no se necesita más sincronización
    locks.pop(request_id)

    # Devuelve el resultado en formato json
    return jsonify({"respuesta": resultado})


if __name__ == "__main__":
    api.run()
