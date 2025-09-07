#!/usr/bin/env python3
"""
Flask application for Sonata Coffee Bar website
"""

from flask import Flask, render_template, request, flash, redirect, url_for
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this-in-production'

# Configuration for file uploads
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf', 'doc', 'docx', 'txt'}
MAX_FILE_SIZE = 16 * 1024 * 1024  # 16MB max file size

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Create upload directory if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    """Check if uploaded file has allowed extension"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Sample location data
LOCATIONS = [
    {
        'name': 'Downtown Location',
        'address': '123 Main Street, Dublin City Centre',
        'phone': '+353 1 234 5678',
        'hours': 'Mon-Fri: 6:00 AM - 8:00 PM, Sat-Sun: 7:00 AM - 9:00 PM',
        'image': 'https://images.unsplash.com/photo-1554118811-1e0d58224f24?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',
        'description': 'Our flagship location in the heart of Dublin, perfect for business meetings and quick coffee breaks.',
        'features': ['Free WiFi', 'Meeting Rooms', 'Outdoor Seating', 'Takeaway Service']
    },
    {
        'name': 'Riverside Location',
        'address': '456 River Walk, Dublin Docklands',
        'phone': '+353 1 234 5679',
        'hours': 'Mon-Fri: 6:30 AM - 7:30 PM, Sat-Sun: 7:30 AM - 8:30 PM',
        'image': 'https://images.unsplash.com/photo-1501339847302-ac426a4a7cbb?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',
        'description': 'Scenic riverside location with beautiful views, ideal for relaxation and casual meetings.',
        'features': ['River Views', 'Free WiFi', 'Pet Friendly', 'Parking Available']
    }
]

@app.route('/')
def home():
    """Home page route"""
    return render_template('index.html', locations=LOCATIONS)

@app.route('/locations')
def locations_page():
    """Locations page route"""
    return render_template('locations.html', locations=LOCATIONS)

@app.route('/careers', methods=['GET', 'POST'])
def careers():
    """Careers page route with form handling"""
    if request.method == 'POST':
        # Get form data
        first_name = request.form.get('first_name', '').strip()
        last_name = request.form.get('last_name', '').strip()
        email = request.form.get('email', '').strip()
        message = request.form.get('message', '').strip()
        
        # Basic validation
        if not first_name or not last_name or not email:
            flash('Please fill in all required fields.', 'error')
            return render_template('careers.html')
        
        # Handle file upload
        uploaded_file = None
        if 'cv_file' in request.files:
            file = request.files['cv_file']
            if file and file.filename != '':
                if allowed_file(file.filename):
                    filename = secure_filename(file.filename)
                    # Add timestamp to avoid filename conflicts
                    import time
                    timestamp = str(int(time.time()))
                    filename = f"{timestamp}_{filename}"
                    file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                    file.save(file_path)
                    uploaded_file = filename
                else:
                    flash('Invalid file type. Please upload PDF, DOC, DOCX, or TXT files only.', 'error')
                    return render_template('careers.html')
        
        # In a real application, you would save this to a database
        # For now, we'll just show a success message
        flash(f'Thank you {first_name}! Your application has been submitted successfully. We will review it and get back to you soon.', 'success')
        
        # Log the application (in production, save to database)
        print(f"New job application received:")
        print(f"Name: {first_name} {last_name}")
        print(f"Email: {email}")
        print(f"Message: {message}")
        print(f"CV File: {uploaded_file}")
        
        return redirect(url_for('careers'))
    
    return render_template('careers.html')

@app.route('/contact')
def contact():
    """Contact page route"""
    return render_template('contact.html', locations=LOCATIONS)

@app.errorhandler(404)
def not_found(error):
    """404 error handler"""
    return render_template('404.html'), 404

@app.errorhandler(413)
def file_too_large(error):
    """File too large error handler"""
    flash('File is too large. Please upload a file smaller than 16MB.', 'error')
    return redirect(url_for('careers'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)