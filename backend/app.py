from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from dotenv import load_dotenv
import smtplib
from email.mime.text import MIMEText  # ← FIXED: MIMEText not MimeText
from email.mime.multipart import MIMEMultipart  # ← FIXED: MIMEMultipart not MimeMultipart
import json

load_dotenv()

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

class ContactService:
    @staticmethod
    def send_email(form_data):
        """Send email with form data"""
        try:
            # For development, just log the email
            if os.getenv('FLASK_ENV') == 'development':
                print(f"DEV EMAIL - From: {form_data['name']} <{form_data['email']}>")
                print(f"Message: {form_data['message']}")
                return True, "Message logged successfully (development mode)"
            
            # Production email sending
            smtp_server = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
            smtp_port = int(os.getenv('SMTP_PORT', 587))
            smtp_username = os.getenv('SMTP_USERNAME')
            smtp_password = os.getenv('SMTP_PASSWORD')
            recipient_email = os.getenv('RECIPIENT_EMAIL', smtp_username)
            
            if not smtp_username or not smtp_password:
                return False, "Email configuration missing"
            
            # Create message
            msg = MIMEMultipart()  # ← FIXED
            msg['From'] = smtp_username
            msg['To'] = recipient_email
            msg['Subject'] = f"Nouveau message de {form_data['name']} - Renovation Ecotech"
            
            # Email body
            body = f"""
            Nouveau message de contact depuis le site Renovation Ecotech:
            
            Nom: {form_data['name']}
            Email: {form_data['email']}
            Téléphone: {form_data.get('phone', 'Non fourni')}
            
            Message:
            {form_data['message']}
            
            ---
            Cet email a été envoyé depuis le formulaire de contact du site.
            """
            
            msg.attach(MIMEText(body, 'plain'))  # ← FIXED
            
            # Send email
            with smtplib.SMTP(smtp_server, smtp_port) as server:
                server.starttls()
                server.login(smtp_username, smtp_password)
                server.send_message(msg)
            
            return True, "Message envoyé avec succès"
            
        except Exception as e:
            return False, f"Erreur lors de l'envoi: {str(e)}"

@app.route('/api/contact', methods=['POST'])
def contact():
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['name', 'email', 'message']
        for field in required_fields:
            if not data.get(field):
                return jsonify({
                    'success': False,
                    'message': f'Le champ {field} est requis'
                }), 400
        
        # Validate email format
        if '@' not in data['email']:
            return jsonify({
                'success': False,
                'message': 'Format d\'email invalide'
            }), 400
        
        # Send email
        success, message = ContactService.send_email(data)
        
        if success:
            return jsonify({
                'success': True,
                'message': message
            })
        else:
            return jsonify({
                'success': False,
                'message': message
            }), 500
            
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Erreur serveur: {str(e)}'
        }), 500

@app.route('/api/services', methods=['GET'])
def get_services():
    """Get list of services"""
    services = [
        {
            "id": 1,
            "title": "Rénovation Complète",
            "description": "Transformation complète de votre espace de vie avec des matériaux écologiques.",
            "icon": "🏠"
        },
        {
            "id": 2,
            "title": "Isolation Thermique", 
            "description": "Solutions d'isolation performantes pour réduire votre consommation d'énergie.",
            "icon": "❄️"
        },
        {
            "id": 3,
            "title": "Énergies Renouvelables",
            "description": "Installation de panneaux solaires et systèmes énergétiques durables.",
            "icon": "☀️"
        },
        {
            "id": 4, 
            "title": "Rénovation Économique",
            "description": "Des solutions adaptées à votre budget sans compromis sur la qualité.",
            "icon": "💰"
        }
    ]
    return jsonify(services)

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy', 
        'message': 'Backend is running',
        'version': '1.0.0'
    })

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({'success': False, 'message': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'success': False, 'message': 'Internal server error'}), 500

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_ENV') == 'development'
    app.run(debug=debug, host='0.0.0.0', port=port)