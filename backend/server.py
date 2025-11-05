from flask import Flask, render_template
from flask_socketio import SocketIO, emit

app = Flask(__name__)

socketio = SocketIO(app, cors_allowed_origins="*", async_mode='eventlet')

@socketio.on('connect')
def handle_connect():
    print("usuario conectado")
    emit('status', {'message': 'Conectado al chat'}, broadcast=True)

@socketio.on('disconnect')
def handle_disconnect():
    print("usuario desconectado")
    emit('status', {'message': 'Usuario desconectado'}, broadcast=True)

@socketio.on('message') 
def handle_message(data):
    print(f'nuevo mensaje: {data["message"]} de {data.get("username")}')
    message_data = {
        'message': data['message'],
        'username': data.get("username"),
        'timestamp': data.get("timestamp")
    }
    emit('response', message_data, broadcast=True)


@app.route('/')
def index():
    return '<h1>Bienvenidos</h1> <br/> <p>Ingrese a localhost:3000<p/>'


if __name__ == '__main__':
    socketio.run(app, debug=True, host='0.0.0.0', port=5000)