from flask import Flask, render_template
from flask_socketio import SocketIO, emit

app = Flask(__name__)
app.config['SECRET_KEY'] = 'MI_SUPER_SECRETO'

socketio = SocketIO(app,cors_allowed_origins="*",async_mode='threading')

@socketio.on('connect')
def handle_connect():
    print('Usuario conectado')
    emit('status', {'message': 'Conexión establecida'}, broadcast=True)

@socketio.on('disconnect')
def handle_disconnect():    
    print('Usuario desconectado')
    emit('status', {'message': 'Usuario desconectado'}, broadcast=True)

@socketio.on('message')
def handle_message(data):
    print(f'Nuevo mensaje: {data["message"]} de : {data["username"]}')
    message_data = {
        'username': data.get('username'),
        'message': data.get('message'),
        'timestamp': data.get('timestamp')
    }
    emit('message', message_data, broadcast=True)

@app.route('/')
def index():
    return '<H1>Servidor de SocketIO en funcionamiento</H1> <p>Ingrese a localhost3000 para ver el cliente</p>'
if __name__ == '_main_':
    socketio.run(app, debug=True, host='0.0.0.0', port=5000)