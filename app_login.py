from flask import Flask, request, jsonify, render_template, redirect, url_for
from models import db, User
from config import Config
from flask_cors import CORS
import traceback
import pyotp
import qrcode
import io
import base64

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)
CORS(app)  # Enable CORS for all routes

# Inicializar la db y crear admin
def setup_db():
    try:
        admin = User.query.filter_by(username='admin').first()
        if not admin:
            secret = pyotp.random_base32()
            admin = User(
                username='admin', 
                password='admin123', 
                email='admin@example.com',
                role='admin',
                totp_secret=secret
            )
            db.session.add(admin)
            db.session.commit()
            print("Admin user created successfully with TOTP secret:", secret)
    except Exception as e:
        db.session.rollback()
        print(f"Error creating admin user: {e}")

with app.app_context():
    # Make sure table schema is updated with the totp_secret column
    db.create_all()
    setup_db()

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/products')
def products_page():
    return render_template('products.html')

@app.route('/admin')
def admin_page():
    return render_template('admin.html')

# Step 1: Username/password verification
@app.route('/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        username = data.get('username', '').strip()
        password = data.get('password', '')
        
        if not username or not password:
            return jsonify({'message': 'Se requieren usuario y contraseña'}), 400
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.password == password:
            # Check if user has TOTP secret
            if user.totp_secret:
                # User already has TOTP setup, return success and move to 2FA stage
                return jsonify({
                    'message': 'Password verified',
                    'needsOtp': True,
                    'userId': user.id
                }), 200
            else:
                # User doesn't have TOTP setup, generate and save a new secret
                secret = pyotp.random_base32()
                user.totp_secret = secret
                db.session.commit()
                
                # Generate provisioning URI for QR code
                totp = pyotp.TOTP(secret)
                uri = totp.provisioning_uri(name=user.email, issuer_name="MyFlaskApp")
                
                # Create QR code
                img = qrcode.make(uri)
                buf = io.BytesIO()
                img.save(buf, format='PNG')
                buf.seek(0)
                base64_image = base64.b64encode(buf.getvalue()).decode('utf-8')
                
                return jsonify({
                    'message': 'Setup 2FA',
                    'needsOtpSetup': True,
                    'userId': user.id,
                    'qrImage': base64_image
                }), 200
        else:
            return jsonify({'message': 'Usuario o contraseña incorrectos'}), 401
    except Exception as e:
        print(f"Login error: {str(e)}")
        print(traceback.format_exc())
        return jsonify({'message': 'Error de servidor interno'}), 500

# Step 2: Verify OTP code
@app.route('/verify-otp', methods=['POST'])
def verify_otp():
    try:
        data = request.get_json()
        user_id = data.get('userId')
        token = data.get('token')
        
        if not user_id or not token:
            return jsonify({'message': 'Missing user ID or token'}), 400
        
        user = User.query.get(user_id)
        if not user:
            return jsonify({'message': 'Usuario no encontrado'}), 404
        
        totp = pyotp.TOTP(user.totp_secret)
        if totp.verify(token):
            return jsonify({
                'message': 'Login successful',
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'role': user.role
                }
            }), 200
        else:
            return jsonify({'message': 'Código incorrecto'}), 401
    except Exception as e:
        print(f"OTP verification error: {str(e)}")
        print(traceback.format_exc())
        return jsonify({'message': 'Error de servidor interno'}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)