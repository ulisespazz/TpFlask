from flask import Flask, request
# libreria num2words para convertir los numeros a texto
from num2words import num2words # pip install num2words

# creamos la aplicación
app = Flask(__name__)
# endpoint
@app.route('/numero')
# creamos la funcion numero_a_texto()
def numero_a_texto():
    # tomo el num desde la URL
    num = request.args.get('num')
    # verificar numero
    if not num:
        return {"error": "Falta parametro num"}, 400
    # verificar que sea un numero
    if not num.isdigit():
        return {"error": "Debe ser un numero"}, 400
    # convierte el num a texto:
    # int(num) --> convierte a numero
    # num2words() --> lo pasa a texto
    texto = num2words(int(num), lang='es')
    
    return {"resultado": texto}