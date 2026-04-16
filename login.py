from flask import Flask, request

# creamos la aplicación
app = Flask(__name__)
# endpoint
@app.route('/')
# creamos la funcion login_form()
def login_form():
    return '''
        <h2>Login</h2>
        <form method="POST" action="/login">
            Usuario: <input type="text" name="usuario"><br>
            Contraseña: <input type="password" name="clave"><br>
            <button type="submit">Ingresar</button>
        </form>
    '''