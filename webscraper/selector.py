from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Seleccionador:
    def __init__(self, driver):
        # Obtiene el driver del drivermanager
        self.driver = driver

        # Crea un objeto WAIT para realizar las selecciones
        self.wait = WebDriverWait(driver, timeout=10, poll_frequency=0.5)

        # Contiene las selecciones que se pueden realizar
        self.relacion_selecciones = {
            "seleccionarPorId": lambda valor: self.wait.until(EC.visibility_of_element_located((By.ID, valor))),
            "seleccionarPorTextoDeEnlace": lambda valor: self.wait.until(EC.visibility_of_element_located((By.PARTIAL_LINK_TEXT, valor))),
            "seleccionarPorXPATH": lambda valor: self.wait.until(EC.visibility_of_element_located((By.XPATH, valor))),
            "seleccionarPorNombre": lambda valor: self.wait.until(EC.visibility_of_element_located((By.NAME, valor))),
            "seleccionarPorClase": lambda valor: self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME, valor)))
        }

    def seleccionar(self, metodo, valor):
        # Se encarga de seleccionar los campos de la página web
        if metodo not in self.relacion_selecciones:  # Si no existe el metodo, se devuelve error
            raise ValueError(f"El método de seleccion: {metodo} no reconocido - REVISA EL JSON")

        # Devuelve la selección
        return self.relacion_selecciones[metodo](valor)
