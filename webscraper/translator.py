import json


class Translator():
    def __init__(self, ruta):
        self.ruta = ruta

        self.archivo_acabado = {
            "pasos": [

            ]
        }

    def abrir_archivo(self):
        try:
            #  Abre el archivo y lo mete en una variable llamada acciones
            with open(f"../data/Automatizaciones/{self.ruta}", "r") as file:
                acciones = json.load(file)

            #  Llama a la siguiente función, que se encarga de recorrer todas las funciones
            self.recorrer_lista(acciones)

        except json.decoder.JSONDecodeError:
            pass

    def recorrer_lista(self, acciones):
        for indv_accion in acciones:
            # Guarda cada uno de los valores de cada interacción en un diccionario llamado "valores interaccion"
            valores_interaccion = {}

            valores_interaccion["tipo_identificacion"] = indv_accion["selector"]["tipo"]
            valores_interaccion["identificador"] = indv_accion["selector"]["valor"]
            valores_interaccion["tipo_interaccion"] = indv_accion["tipo"]

            if indv_accion["tipo"] != "click" and indv_accion["tipo"] != "enter":
                valores_interaccion["valor_interaccion"] = indv_accion["valor"]

            # Cambia los valores de la interación, es decir, los traduce
            self.cambiar_interaccion(valores_interaccion)

    @staticmethod
    def tipo_id_trad(valor):
        # Convierte el tipo de identificador en el formato adecuado
        relaciones = {
            "id": "seleccionarPorId",
            "xpath": "seleccionarPorXPATH",
            "linkText": "seleccionarPorTextoDeEnlace",
            "name": "seleccionarPorNombre",
            "class": "seleccionarPorClase"
        }

        return relaciones[valor]

    @staticmethod
    def tipo_inter_trad(valor):
        # Convierte el tipo de interación en el formato adecuado
        relaciones = {
            "click": "pulsarBoton",
            "textInput": "escribirTexto",
            "enter": "Keys.ENTER"
        }

        return relaciones[valor]

    def cambiar_interaccion(self, interaccion):
        # Cambia la interración por el formato adecuado llamando a las funciones de arriba
        interaccion["tipo_identificacion"] = self.tipo_id_trad(interaccion["tipo_identificacion"])
        interaccion["tipo_interaccion"] = self.tipo_inter_trad(interaccion["tipo_interaccion"])

        self.devolver_formato(interaccion)

    def formato_click(self, interaccion):
        # Contiene el formato de la accion "click"
        self.formatear_archivo({
            "seleccion": [interaccion["tipo_identificacion"], interaccion["identificador"]],
            "acciones": [
                [interaccion["tipo_interaccion"]]
            ]
        })

    def formato_texto(self, interaccion):
        # Contiene el formato de la accion "texto"
        self.formatear_archivo({
            "seleccion": [interaccion["tipo_identificacion"], interaccion["identificador"]],
            "acciones": [
                ["borrarTexto"],
                [interaccion["tipo_interaccion"], interaccion["valor_interaccion"]],
            ]
        })

    def devolver_formato(self, interaccion):
        # Devuelve el formato adecuado
        if interaccion["tipo_interaccion"] == "pulsarBoton" or interaccion["tipo_interaccion"] == "Keys.ENTER":
            self.formato_click(interaccion)
        else:
            self.formato_texto(interaccion)

    def formatear_archivo(self, diccionario):
        # Añade el formato al diccionario para dejarlo preparado para el json
        self.archivo_acabado["pasos"].append(
            diccionario
        )

    def guardar(self, nombre_accion, url, nombre_web):
        # Abre el archivo y en caso de que no exista, crea un diccionario nuevo
        try:
            with open(f"../data/Automatizaciones/{nombre_web}.json", encoding="utf-8") as f:
                archivo = json.load(f)

        except FileNotFoundError:
            archivo = {}

        # Añade al archivo los pasos
        archivo[nombre_accion] = self.archivo_acabado

        # Si no hay url, la añade
        if url != "":
            archivo[nombre_accion]["url"] = url

        # Agrega al json toda la información
        with open(f"../data/Automatizaciones/{nombre_web}.json", "w", encoding="utf-8") as f:
            json.dump(archivo, f, indent=2)