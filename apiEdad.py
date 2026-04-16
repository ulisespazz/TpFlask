from flask import Flask, request
from datetime import datetime

# creamos la aplicación
app = Flask(__name__)

# endpoint
@app.route('/edad')

# creamos la funcion calcular_edad()
def calcular_edad():
    # recibe el dato fecha en formato: YYYY-MM-DD, desde la URL
    fecha = request.args.get('fecha')
    # convertir el texto en fecha
    nacimiento = datetime.strptime(fecha, '%Y-%m-%d')
    # obtener la fecha actual
    hoy = datetime.today()
    # resta de años
    edad = hoy.year - nacimiento.year
    # si todavía no cumplió años:
    if (hoy.month, hoy.day) < (nacimiento.month, nacimiento.day):
        edad -= 1

    return{"Edad:":edad}