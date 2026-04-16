from flask import Flask, request
# creamos la aplicación
app = Flask(__name__)
# lista que almacena todas las personas
personas = []
# genera IDs únicos automáticamente
next_id = 1 
# endpoint
@app.route('/')
def home():
    filas = ""   # 
    for p in personas:  # recorer personas y crea una fila
        filas += f"""   
        <tr>
            <td>{p['id']}</td>
            <td>{p['dni']}</td>
            <td>{p['nombre']}</td>
            <td>
                <a href="/editar/{p['id']}" class="btn btn-warning btn-sm">Editar</a>
                <a href="/eliminar/{p['id']}" class="btn btn-danger btn-sm">Eliminar</a>
            </td>
        </tr>
        """

    return f"""
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">

    <div class="container mt-4">
        <h2>Personas</h2>

        <form method="POST" action="/agregar" class="mb-3">
            <input name="dni" placeholder="DNI" required>
            <input name="nombre" placeholder="Nombre" required>
            <button class="btn btn-success">Agregar nuevo</button>
        </form>

        <table class="table table-bordered">
            <tr>
                <th>ID</th>
                <th>DNI</th>
                <th>Nombres</th>
                <th>Acciones</th>
            </tr>
            {filas}
        </table>
    </div>
    """


@app.route('/agregar', methods=['POST'])
# funcion agregar()
def agregar():
    global next_id 
    # agregar una nueva persona a la lista
    personas.append({
        "id": next_id,
        "dni": request.form.get('dni'),
        "nombre": request.form.get('nombre')
    })
    
    next_id += 1

    return '''
    <script>
        alert("Agregado correctamente");
        window.location.href="/";
    </script>
    '''


@app.route('/eliminar/<int:id>')
# funcion eliminar(id)
def eliminar(id):
    global personas
    # crea una nueva lista excluyendo la persona con ese ID
    personas = [p for p in personas if p['id'] != id]

    return '''
    <script>
        alert("Eliminado correctamente");
        window.location.href="/";
    </script>
    '''


@app.route('/editar/<int:id>')
# funcion editar(id)
def editar(id):
    # busca la persona con ese ID
    p = next(x for x in personas if x['id'] == id)

    return f"""
    <h3>Editar</h3>
    <form method="POST" action="/actualizar/{id}">
        <input name="dni" value="{p['dni']}">
        <input name="nombre" value="{p['nombre']}">
        <button>Guardar</button>
    </form>
    """


@app.route('/actualizar/<int:id>', methods=['POST'])
def actualizar(id): 
    #Busca la persona con ese ID y actualiza los datos
    for p in personas:
        if p['id'] == id:
            p['dni'] = request.form.get('dni')
            p['nombre'] = request.form.get('nombre')

    return '''
    <script>
        alert("Editado correctamente");
        window.location.href="/";
    </script>
    '''