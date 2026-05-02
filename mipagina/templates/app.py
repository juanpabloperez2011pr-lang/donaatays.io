import os
from flask import Flask, render_template, request, jsonify
from flask_mail import Mail, Message
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', "123")

# Configuración de Flask-Mail para Gmail
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME')
# IMPORTANTE: MAIL_PASSWORD debe ser la "Contraseña de Aplicación" de 16 caracteres de Google
app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD')
app.config['MAIL_DEFAULT_SENDER'] = os.getenv('MAIL_USERNAME')

# Inicializar la extensión (en minúscula para evitar conflictos)
mail = Mail(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/send_email', methods=['POST']) # Asegúrate que en el JS uses /send_email
def send_email():
    try:
        # Obtener datos del formulario enviado por fetch (FormData)
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')

        # Validar que los campos no estén vacíos
        if not name or not email or not message:
            return jsonify({"status": "error", "message": "Todos los campos son obligatorios"}), 400

        # Crear el mensaje
        msg = Message(
            subject= f"Nuevo mensaje de {name}",
            recipients=[app.config['MAIL_USERNAME']] # Te llegará a ti mismo
        )
        msg.body = f"Nombre: {name}\nEmail: {email}\nMensaje: {message}"

        # Enviar el correo
        mail.send(msg)

        # Responder al JavaScript con éxito
        return jsonify({"status": "success", "message": "¡Mensaje enviado correctamente!"}), 200

    except Exception as e:
        # Imprimir el error en la terminal para que puedas debuguear
        print(f"Error detectado: {e}")
        return jsonify({"status": "error", "message": "No se pudo enviar el correo"}), 500

if __name__ == '__main__':
    app.run(debug=True)