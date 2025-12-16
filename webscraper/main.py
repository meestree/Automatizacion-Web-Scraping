from webscraper.drivermanager import DriverManager


def ejecutar_scraping(web, accion, parametro=""):
    # Crea un objeto controlador que se encarga de realizar los pasos
    controlador = DriverManager()

    # Obtiene las instrucciones de la función
    instrucciones = controlador.abrir_instrucciones_ejecutar(web)

    # Agrega la URL al driver
    controlador.agregar_url(instrucciones["iniciarSesion"]["url"])

    # Obtiene el resultado llamando a la función que se encarga de realizar las acciones
    resultado = controlador.realizar_acciones(instrucciones, accion, parametro)

    # Cierra la conexión, es decir, cierra la ventana de Chrome
    controlador.cerrar_conexion()

    # Devuelve el resultado a la API
    return resultado
