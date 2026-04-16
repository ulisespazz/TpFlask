from flask import Flask, request
# creamos la aplicación
app = Flask(__name__)
# endpoint
@app.route('/')
def formulario():
    return '''
        <h2>Facturador</h2>
        <form method="POST" action="/facturar">
            Monto: <input type="number" name="monto"><br>
            Tipo Doc: <input type="text" name="tipo"><br>
            Nro Doc: <input type="text" name="numero"><br>
            <button type="submit">Facturar</button>
        </form>
    '''
# otro endpoint
@app.route('/facturar', methods=['POST'])
# creamos la funcion facturar()
def facturar():
    # obtener los datos ingresados en el formulario
    monto = request.form.get('monto')
    tipo = request.form.get('tipo')
    numero = request.form.get('numero')
    # verificar que el monto exista
    if not monto:
        return "Error: falta monto"
    # paso el monto a float
    monto = float(monto)

    # regla de montos mayores a 10000
    if monto > 10000 and (not tipo or not numero):
        return "Error: para montos mayores a 10000 debe ingresar documento"

    # ticket
    ticket = f"""
    <h2>Ticket</h2>
    <p>Monto: ${monto}</p>
    <p>Documento: {tipo} {numero}</p>
    """

    # QR simple (simulado con imagen)
    qr = f"""
    <img src="https://api.qrserver.com/v1/create-qr-code/?size=150x150&data=Monto:{monto}" />
    """
    return ticket + qr