from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from webscraper.runner import ActionRunner
import json


class DriverManager:
    def __init__(self):
        # Contiene los parámetros que se le añadirán al driver
        chrome_options = Options()
        chrome_options.add_argument("--start-maximized")
        #chrome_options.add_argument("--headless")

        # Crea el driver, pero, aun sin la URL, van a tener que llamar a la función "agregar URL"
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)

        # Crea un objeto interpretador que interpreta las instrucciones
        self.interpretador = ActionRunner(self.driver)

    @staticmethod
    def abrir_instrucciones_ejecutar(web):  # Abre las instrucciones que tiene que ejecutar
        with open(f"../data/Automatizaciones/{web}.json") as f:
            return json.load(f)  # Devuelve el archivo cargado

    def agregar_url(self, url):
        # Añade la URL al driver que hemos creado en el init
        self.driver.get(url)

    def realizar_acciones(self, instrucciones, accion, id_user=""):
        # Obtiene el resultado
        return self.interpretador.ejecutar(instrucciones, accion, id_user)

    def cerrar_conexion(self):
        # Cierra la conexión
        self.driver.quit()
