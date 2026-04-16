from flask import Flask, request
# creamos la aplicación
app = Flask(__name__)

def calcular_verificador_cuil(prefijo, dni):
    # pesos oficiales que se usan para multiplicar cada dígito
    pesos = [5, 4, 3, 2, 7, 6, 5, 4, 3, 2]

    # Unimos prefijo (20 o 27) + DNI sin guiones
    base = prefijo + dni

    total = 0
    # Recorremos cada número del CUIL
    for i in range(len(base)):
        # Convertimos cada caracter a número y lo multiplicamos por su peso
        total += int(base[i]) * pesos[i]
    # Sacamos el resto de la división por 11
    resto = total % 11
    # Fórmula del dígito verificador
    digito = 11 - resto
    # Casos especiales del sistema CUIL:
    if digito == 11:
        digito = 0
    elif digito == 10:
        digito = 9

    return str(digito)

# endpoint
@app.route('/cuil')
def obtener_cuil():
    # Tomamos el DNI desde la URL (?dni=12345678)
    dni = request.args.get('dni')
    # Tomamos el sexo desde la URL (?sexo=M o F)
    # Si no viene, asumimos masculino por defecto
    sexo = request.args.get('sexo', 'M') 
    # Validación que exista el DNI
    if not dni:
        return {"error": "Falta parametro dni"}, 400
    # Validación que el DNI sea solo números
    if not dni.isdigit():
        return {"error": "DNI invalido"}, 400
    # Elegimos prefijo según sexo
    # 20 = masculino
    # 27 = femenino
    if sexo.upper() == 'F':
        prefijo = "27"
    else:
        prefijo = "20"
    # Calculamos el dígito verificador llamando a la función
    verificador = calcular_verificador_cuil(prefijo, dni)
    # Armamos el CUIL final
    cuil = f"{prefijo}-{dni}-{verificador}"

    return {"cuil": cuil}