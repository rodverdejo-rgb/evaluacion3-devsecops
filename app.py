import os
from flask import Flask, request

app = Flask(__name__)

def run_command(command):
    # VULNERABILIDAD: La entrada del usuario se inserta directamente en el comando del sistema
    return os.popen(command).read()

@app.route('/')
def home():
    return '''
    <h1>SecureDev - Herramienta de Diagnostico</h1>
    <form action="/run" method="get">
        Comando: <input type="text" name="cmd" value="whoami">
        <input type="submit" value="Ejecutar">
    </form>
    '''

@app.route('/run')
def execute():
    user_command = request.args.get('cmd', '')
    output = run_command(user_command)
    return f"<pre>{output}</pre>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
