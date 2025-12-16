# Proyecto Web Scraping Automatizado

![Estado](https://img.shields.io/badge/status-en%20desarrollo-yellow)

## Descripción

Este proyecto permite automatizar tareas de web scraping mediante una extensión de navegador que graba acciones del
usuario (clics, inputs, etc.), y un sistema en Python que interpreta y ejecuta estas acciones automáticamente. Está
diseñado para facilitar tareas repetitivas sin necesidad de conocimientos avanzados de programación.

---

## Características

- Extensión de Chrome para grabar acciones en la web.
- Guardado de automatizaciones en formato JSON.
- Interpretador en Python que ejecuta acciones grabadas.
- Soporte para clics, inputs de texto, envío con "enter".
- Estructura modular y fácil de mantener.

---

## Estructura del Proyecto

- `/data/Automatizaciones/`  
  Carpeta que contiene archivos JSON con las instrucciones y pasos de cada automatización.

- `/extension_chrome/`  
  Extensión de Chrome para grabar interacciones del usuario y generar archivos JSON con las acciones.

- `api.py`  
  Servidor Flask que expone la API para recibir peticiones y ejecutar automatizaciones.

- `drivermanager.py`  
  Módulo que gestiona las instancias de Selenium y ejecuta las acciones definidas.

- `runner.py`  
  Código encargado de interpretar y traducir el JSON de instrucciones en comandos para el navegador.

- `mainFile.py`  
  Script principal para lanzar ejecuciones locales o pruebas.

- Otros módulos auxiliares como `selector.py`, `translator.py`

---

## Requisitos

- Python 3.11 o superior  
- Selenium  
- Flask  
- Google Chrome y ChromeDriver compatibles  
- Otros paquetes según `requirements.txt`  

---

## Instalación y Uso

### 1. Clona este repositorio
        

### 2. Instala las dependencias:

    pip install -r requirements.txt

### 3. Instala la extensión de Chrome desde `extension_chrome/` (modo desarrollador).
Pulsar sobre el apartado de "Modo Desarrollador" y "Cargar descomprimida. Una vez hecho eso, seleccionar la ruta de la
carpeta "extension_chrome".

![ImagenModoDesarrollador](data/Capturas%20readme/Captura1.png)

### 4. Usa la extensión para grabar una automatización.
Para utilizar la extensión, pulsa sobre la pieza del puzle y luego sobre la extensión. En caso de que quieras tener un
acceso más rápido, puedes pulsar sobre la chincheta para marcarla.

![ImagenExtension](data/Capturas%20readme/Captura2.png)

El botón de "Grabar acciones (1)" se encarga de activar la grabación de acciones, lo que graba todas las acciones que
se realizarán desde ese momento en el navegador.

El apartado de "Acciones grabadas (2)" se encarga de mostrar las acciones que ya están grabadas, lo que permite
previsualizar el archivo que se va a generar sin tener que descargarlo.

![ImagenModoDesarrollador](data/Capturas%20readme/Captura3.png)

Una vez descargues el archivo, tendrá un formato como el que se puede ver a continuación.
#### Ejemplo de acciones
```json
[
  {
    "selector": {
      "tipo": "name",
      "valor": "search_query"
    },
    "tipo": "textInput",
    "valor": "ejemplo documentacion"
  }
]
```

Además, en la extensión se vería tal que así:

![ImagenModoDesarrollador](data/Capturas%20readme/Captura4.png)

Una vez que desactives la grabación, ya no grabará más acciones y cuando se vuelva a activar, se borrarán las acciones
que se han grabado anteriormente.

### 5. Guarda el archivo JSON generado en la carpeta `Automatizaciones/`
Pulsa sobre el botón de "Descargar" y se descargará el archivo necesario.

> **ADVERTENCIA**: en caso de que no sea el primer archivo, tendrás que renombrarlo para que se llame exactamente
> "acciones_grabadas.json"

### 6. Ejecuta el codigo `translator.py` siguiendo las instrucciones.

    python translator.py

### 7. Ejecuta el código `api.py` si quieres ejecutarlo en local. 

    python api.py

### 8. Con el postman o alguna herramienta para realizar peticiones, realiza las peticiones siguiendo el formato
Con el "POSTMAN" se pueden hacer las peticiones con el siguiente formato, la misma API se encarga de decirte el formato
en caso de que sea incorrecto o no cumpla con los requisitos.

Hay que sustituir las palabras "web" por la web que tiene las acciones grabadas y "accion" por el nombrede la acción
que se quiere realizar

![ImagenModoDesarrollador](data/Capturas%20readme/Captura5.png)

---


## Licencia

Este proyecto está licenciado bajo los términos de la **Creative Commons Atribución-NoComercial 4.0 Internacional
(CC BY-NC 4.0)**.

Esto significa que puedes copiar, modificar y compartir el contenido con fines no comerciales, siempre y cuando se dé
el crédito adecuado al autor original.

### **Iker** – ikermestrem08@gmail.com
