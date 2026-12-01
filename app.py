import subprocess
from flask import Flask, request, escape

app = Flask(__name__)

# MITIGACION CWE-78: Lista blanca estricta de comandos permitidos
ALLOWED_COMMANDS = {
    "whoami": ["whoami"],
    "date": ["date"],
    "uptime": ["uptime"]
}

def run_command(command):
    cmd = ALLOWED_COMMANDS.get(command.strip())
    if not cmd:
        return "Error: Comando no permitido por politica de seguridad."
    # shell=False evita la inyeccion de comandos del sistema operativo
    result = subprocess.run(cmd, shell=False, capture_output=True, text=True, timeout=5)
    return result.stdout

# MITIGACION OWASP ZAP: Cabeceras de seguridad HTTP
@app.after_request
def add_security_headers(response):
    response.headers['Content-Security-Policy'] = "default-src 'self'"
    response.headers['Permissions-Policy'] = "geolocation=(), microphone=(), camera=()"
    response.headers['Cross-Origin-Embedder-Policy'] = "require-corp"
    response.headers['Cross-Origin-Opener-Policy'] = "same-origin"
    response.headers['X-Content-Type-Options'] = "nosniff"
    response.headers['X-Frame-Options'] = "DENY"
    response.headers['Cache-Control'] = "no-store, no-cache, must-revalidate, max-age=0"
    return response

@app.route('/')
def home():
    return '''
    <h1>SecureDev - Herramienta de Diagnostico (Segura)</h1>
    <form action="/run" method="get">
        Comando permitido (whoami, date, uptime): <input type="text" name="cmd" value="whoami">
        <input type="submit" value="Ejecutar">
    </form>
    '''

@app.route('/run')
def execute():
    user_command = request.args.get('cmd', '')
    output = run_command(user_command)
    return f"<pre>{escape(output)}</pre>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
