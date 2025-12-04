from flask import Flask, render_template, request, send_file, jsonify, flash, redirect, url_for
import os
import csv
from datetime import datetime
import json

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Change this to a secure secret key

# Configuration
app.config['UPLOAD_FOLDER'] = 'static/images'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Route for the main page
@app.route('/')
def index():
    return render_template('index.html')

# Route to handle contact form submissions
@app.route('/contact', methods=['POST'])
def contact():
    try:
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        message = request.form.get('message', '').strip()

        # Basic validation
        if not name or not email or not message:
            return jsonify({'success': False, 'message': 'All fields are required'}), 400

        # Save to CSV file
        csv_file = 'messages.csv'
        file_exists = os.path.isfile(csv_file)

        with open(csv_file, 'a', newline='', encoding='utf-8') as f:
            fieldnames = ['timestamp', 'name', 'email', 'message']
            writer = csv.DictWriter(f, fieldnames=fieldnames)

            # Write header if file doesn't exist
            if not file_exists:
                writer.writeheader()

            # Write the message
            writer.writerow({
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'name': name,
                'email': email,
                'message': message
            })

        # Optional: Send email notification (you can implement this later)
        # send_email_notification(name, email, message)

        return jsonify({'success': True, 'message': 'Message sent successfully!'})

    except Exception as e:
        print(f"Error saving contact message: {str(e)}")
        return jsonify({'success': False, 'message': 'Failed to send message. Please try again.'}), 500

# Route to download resume
@app.route('/resume')
def download_resume():
    resume_path = 'resume.pdf'
    if os.path.exists(resume_path):
        return send_file(resume_path, as_attachment=True, download_name='Aryan_Chauhan_Resume.pdf')
    else:
        return jsonify({'success': False, 'message': 'Resume file not found'}), 404

# Route to get messages (for admin purposes - optional)
@app.route('/admin/messages')
def get_messages():
    # This is optional - for viewing messages in admin panel
    messages = []
    csv_file = 'messages.csv'

    if os.path.exists(csv_file):
        try:
            with open(csv_file, 'r', newline='', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                messages = list(reader)
                messages.reverse()  # Show newest first
        except Exception as e:
            print(f"Error reading messages: {str(e)}")

    return jsonify(messages)

# Error handlers
@app.errorhandler(404)
def page_not_found(e):
    return render_template('index.html'), 404

@app.errorhandler(500)
def internal_server_error(e):
    return jsonify({'success': False, 'message': 'Internal server error'}), 500

if __name__ == '__main__':
    # Create messages.csv if it doesn't exist
    if not os.path.exists('messages.csv'):
        with open('messages.csv', 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['timestamp', 'name', 'email', 'message'])

    # Create a basic resume.pdf placeholder if it doesn't exist
    if not os.path.exists('resume.pdf'):
        # This is just a placeholder - you'll need to add your actual resume.pdf
        print("Note: Please add your resume.pdf file to the root directory")

    print("🚀 Portfolio Flask App Starting...")
    print("📍 Access at: http://localhost:5000")
    print("📧 Contact messages will be saved to messages.csv")
    print("📄 Resume download available at: /resume")

    app.run(debug=True, host='0.0.0.0', port=5000)
