import time
from webscraper.selector import Seleccionador
from selenium.webdriver.common.keys import Keys


class ActionRunner:
    def __init__(self, driver):
        # Obtiene el driver que se le ha pasado anteriormente
        self.driver = driver

        # Crea un objeto selector para realizar las selecciones
        self.selector = Seleccionador(driver)

        # Guarda las acciones en un diccionario
        self.acciones = {
            "borrarTexto": lambda com: com.clear(),
            "escribirTexto": lambda com, texto: com.send_keys(texto),
            "pulsarBoton": lambda com: com.click(),
            "esperarSegundos": lambda com, seg: time.sleep(seg[0]),
            "intro": lambda com: com.send_keys(Keys.ENTER),
            "obtenerTexto": lambda com: com.get_attribute('value')
        }

        # Contiene el número de argumentos que hay que realizar para cada acción
        self.campos = {
            "borrarTexto": 1,
            "escribirTexto": 2,
            "pulsarBoton": 1,
            "esperarSegundos": 2,
            "intro": 1,
            "obtenerTexto": 1
        }

    @staticmethod
    def elegir_acciones(instrucciones, acciones_sin_iniciar):
        # Agrega a las acciones la acción que se le ha pasado
        acciones = ["iniciarSesion"] + acciones_sin_iniciar

        # Crea una lista de pasos en las que se agregaran los pasos que tiene que hacer el programa
        lista_pasos = []

        # Obtiene todos los pasos de las dos instrucciones
        for accion in acciones:
            lista_pasos.append(instrucciones[accion]["pasos"])

        # Devuelve la lista con los pasos cambiados
        return lista_pasos

    @staticmethod
    def recorrer_instruccion(lista_instrucciones):
        formato_lista_correcto = []  # Tendrá las instrucciones en el formato correcto
        acciones = []  # Tendrá las acciones en el formato correcto

        # FORMATO -> listaInstrucciones = ["iniciarSesion", "obtenerDNI"]
        for instruccion in lista_instrucciones:
            # FOTMATO -> instruccion = 1º - ["iniciarSesion"] 2º - ["obtenerDNI"]
            for paso in instruccion:

                # Obtiene el método de selección y el id, para seleccionar el elemento de la web
                metodo_seleccion, id_seleccion = paso["seleccion"]

                # Inserta en la lista de las instrucciones los datos obtenidos anteriormente
                formato_lista_correcto.append({
                    "elemento": [metodo_seleccion, id_seleccion]
                })

                # Agrega las acciones que se hacen en cada uno de los pasos a la lista
                acciones.append(paso["acciones"])

        return formato_lista_correcto, acciones

    @staticmethod
    def recorrer_pasos(paso, formato_lista):
        # Dentro se guardará el formato final de la lista
        lista_final = []

        # Obtiene la posición del paso para que se sincronicen los pasos y los elementos
        for pos in range(len(paso)):
            # Obtiene la accion a ejecutar
            accion_ejecutar = paso[pos][0]

            # Obtiene los argumentos
            argumentos = paso[pos][1] if len(paso[pos]) > 1 else []  # Aplana si hay un solo bloque de argumentos

            # Crea un diccionario que contiene el elemento de la posición
            diccionario = formato_lista[pos]

            # Añade la clave "paso" junto con la acción que se va a ejecutar y los argumentos
            diccionario["paso"] = [accion_ejecutar, argumentos]

            # Agrega a la lista final el diccionario con ambos pasos
            lista_final.append(diccionario)

        # Devuelve la lista final
        return lista_final

    def ejecutar_pasos(self, instrucciones_ejecutar, parametro=""):
        # Recorre las instrucciones
        for instruccion in instrucciones_ejecutar:
            # Crea el elemento obteniendo los datos en la instrucción
            elemento = self.selector.seleccionar(instruccion["elemento"][0], instruccion["elemento"][1])

            # Recorre cada una de las acciones que se realizan en los pasos de la instrucción
            for accion in instruccion["paso"]:
                # Para que no dé error en caso de que la acción no tenga parámetros, se hace este "if"
                if not accion:
                    # Obtiene la acción que se tiene que ejecutar
                    accion_ejecutar = accion[0]

                    # Obtiene los argumentos de la acción
                    argumentos = accion[1:]

                    # Realiza cada acción junto a sus argumentos (en caso de que tenga)
                    if accion_ejecutar not in self.acciones:
                        return f"Acción desconocida: {accion_ejecutar} - REVISA EL JSON"

                    elif accion_ejecutar == "escribirTexto" and argumentos == ["n_user"]:
                        self.acciones[accion_ejecutar](elemento, parametro)

                    elif accion_ejecutar == "obtenerTexto":
                        dato = self.acciones[accion_ejecutar](elemento)
                        return dato

                    elif self.campos[accion_ejecutar] == 1:
                        self.acciones[accion_ejecutar](elemento)

                    else:
                        self.acciones[accion_ejecutar](elemento, argumentos)

        return "Instrucción ejecutada correctamente"

    def ejecutar(self, instrucciones, accion, parametro=""):
        # Ejecuta todas las funciones anteriores en orden
        lista_instruccion = self.elegir_acciones(instrucciones, accion)
        formato_lista_instruccion, acciones = self.recorrer_instruccion(lista_instruccion)
        instrucciones_ejecutar = self.recorrer_pasos(acciones, formato_lista_instruccion)

        return self.ejecutar_pasos(instrucciones_ejecutar, parametro)
