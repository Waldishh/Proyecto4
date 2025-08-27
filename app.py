

from flask import Flask, render_template, request, jsonify, redirect, session
import mysql.connector

app = Flask(__name__)
app.secret_key = 'clave_secreta'

# Conexión a la base de datos
def get_db_connection():
    return mysql.connector.connect(
        host='localhost',
        user='waldis',
        password='1234',
        database='proyecto4',
        port=3307
    )

# RUTA LOGIN
@app.route('/')
def index():
    return render_template('login.html')

# API LOGIN
@app.route('/api/login', methods=['POST'])
def api_login():
    data = request.get_json()
    usuario_input = data.get('usuario')
    clave = data.get('clave')

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM usuarios WHERE usuario=%s", (usuario_input,))
    usuario = cursor.fetchone()
    conn.close()

    if usuario and usuario['clave'] == clave:
        session['usuario'] = usuario['nombre']
        session['rol'] = usuario['rol']
        return jsonify({'success': True})
    return jsonify({'success': False, 'message': 'Usuario o contraseña incorrectos'})

# MENÚ PRINCIPAL
@app.route('/menu')
def menu():
    if 'usuario' not in session:
        return redirect('/')
    return render_template('menu.html')

# RUTA INICIO
@app.route('/inicio')
def inicio():
    if 'usuario' not in session:
        return redirect('/')
    return render_template('inicio.html')

# RUTA VENTAS
@app.route('/ventas')
def ventas():
    if 'usuario' not in session:
        return redirect('/')
    return render_template('ventas.html')

# RUTA RESERVAS
@app.route('/reservas')
def reservas():
    if 'usuario' not in session:
        return redirect('/')
    return render_template('reservas.html')

# RUTA REPORTES
@app.route('/reportes')
def reportes():
    if 'usuario' not in session:
        return redirect('/')
    return render_template('reportes.html')

# RUTA PRODUCTOS
@app.route('/productos')
def productos():
    if 'usuario' not in session:
        return redirect('/')
    return render_template('productos.html')

@app.route('/api/registro', methods=['POST'])
def api_registro():
    data = request.get_json()
    nombre = data.get('nombre')
    apellido = data.get('apellido')
    usuario = data.get('usuario')
    clave = data.get('clave')
    correo = data.get('correo')

    if not (nombre and apellido and usuario and clave and correo):
        return jsonify({'success': False, 'message': 'Todos los campos son obligatorios'})

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Verificar si el usuario o correo ya existe
    cursor.execute("SELECT * FROM usuarios WHERE usuario=%s OR correo=%s", (usuario, correo))
    existente = cursor.fetchone()
    if existente:
        conn.close()
        return jsonify({'success': False, 'message': 'Usuario o correo ya existe'})

    # Insertar nuevo usuario (corregido con las columnas reales)
    cursor.execute(
        "INSERT INTO usuarios (nombre, apellido, usuario, clave, correo, rol) VALUES (%s, %s, %s, %s, %s, %s)",
        (nombre, apellido, usuario, clave, correo, 'empleado')  # rol por defecto
    )
    conn.commit()
    conn.close()

    return jsonify({'success': True})


# LOGOUT
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
