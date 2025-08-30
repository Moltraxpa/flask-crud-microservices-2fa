import pyotp
import qrcode
import io
import base64
from flask import Flask, request, jsonify, render_template, send_file

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('gauth_test.html')

@app.route('/generate_qr', methods=['GET'])
def generate_qr():
    # Generate a random secret
    secret = pyotp.random_base32()
    # Generate provisioning URI
    totp = pyotp.TOTP(secret)
    uri = totp.provisioning_uri(name="testuser@example.com", issuer_name="MyApp")

    # Create QR code image
    img = qrcode.make(uri)
    buf = io.BytesIO()
    img.save(buf, format='PNG')
    buf.seek(0)

    # Return the image as Base64 plus the secret in JSON
    base64_image = base64.b64encode(buf.getvalue()).decode('utf-8')
    return jsonify({'secret': secret, 'qr_image': base64_image})

@app.route('/verify_otp', methods=['POST'])
def verify_otp():
    data = request.get_json()
    secret = data.get('secret')
    token = data.get('token')
    if not secret or not token:
        return jsonify({'valid': False, 'message': 'Missing secret or token'}), 400
    
    totp = pyotp.TOTP(secret)
    is_valid = totp.verify(token)
    return jsonify({'valid': is_valid})

@app.route('/generate_secret', methods=['GET'])
def generate_secret():
    secret = pyotp.random_base32()
    return jsonify({'secret': secret})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)