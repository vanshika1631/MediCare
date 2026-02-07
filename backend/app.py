import os
from flask import Flask, jsonify
from flask_cors import CORS
from config import config
from models import db, Department, Doctor, Service
from routes import api
from datetime import datetime, time


def create_app(config_name=None):
    """Application factory function"""
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'development')
    
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Initialize extensions
    db.init_app(app)
    CORS(app, resources={r"/api/*": {"origins": "*"}})
    
    # Register blueprints
    app.register_blueprint(api)
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(e):
        return jsonify({'error': 'Resource not found'}), 404
    
    @app.errorhandler(500)
    def internal_error(e):
        db.session.rollback()
        return jsonify({'error': 'Internal server error'}), 500
    
    # Create tables and seed data if needed
    with app.app_context():
        db.create_all()
        seed_database()
    
    return app


def seed_database():
    """Seed the database with initial data"""
    # Check if data already exists
    if Department.query.first():
        return
    
    # Departments
    departments_data = [
        {'name': 'Cardiology', 'description': 'Heart and Cardiovascular Diseases', 'icon': '❤️'},
        {'name': 'Neurology', 'description': 'Nervous System Disorders', 'icon': '🧠'},
        {'name': 'Orthopedics', 'description': 'Bone and Joint Surgery', 'icon': '🦴'},
        {'name': 'Pediatrics', 'description': 'Children\'s Medical Care', 'icon': '👶'},
        {'name': 'Dermatology', 'description': 'Skin and Dermatological Care', 'icon': '🧴'},
    ]
    
    departments = []
    for dept_data in departments_data:
        dept = Department(**dept_data)
        db.session.add(dept)
        departments.append(dept)
    
    db.session.commit()
    
    # Doctors
    doctors_data = [
        {
            'name': 'Dr. Sarah Mitchell',
            'specialty': 'Interventional Cardiologist',
            'department_id': departments[0].id,
            'education': 'MD from Johns Hopkins University',
            'experience': '12 years',
            'availability': 'Mon-Fri',
            'email': 'sarah.mitchell@medicare.com',
            'phone': '+1-555-0101'
        },
        {
            'name': 'Dr. Michael Chen',
            'specialty': 'Neurologist',
            'department_id': departments[1].id,
            'education': 'MD from Stanford University',
            'experience': '10 years',
            'availability': 'Tue-Sat',
            'email': 'michael.chen@medicare.com',
            'phone': '+1-555-0102'
        },
        {
            'name': 'Dr. Emily Rodriguez',
            'specialty': 'Orthopedic Surgeon',
            'department_id': departments[2].id,
            'education': 'MD from Harvard Medical School',
            'experience': '15 years',
            'availability': 'Mon-Thu',
            'email': 'emily.rodriguez@medicare.com',
            'phone': '+1-555-0103'
        },
        {
            'name': 'Dr. James Wilson',
            'specialty': 'Pediatrician',
            'department_id': departments[3].id,
            'education': 'MD from Yale University',
            'experience': '8 years',
            'availability': 'Wed-Sat',
            'email': 'james.wilson@medicare.com',
            'phone': '+1-555-0104'
        },
        {
            'name': 'Dr. Lisa Anderson',
            'specialty': 'Dermatologist',
            'department_id': departments[4].id,
            'education': 'MD from Columbia University',
            'experience': '11 years',
            'availability': 'Thu-Mon',
            'email': 'lisa.anderson@medicare.com',
            'phone': '+1-555-0105'
        },
    ]
    
    for doctor_data in doctors_data:
        doctor = Doctor(**doctor_data)
        db.session.add(doctor)
    
    db.session.commit()
    
    # Services
    services_data = [
        {
            'name': '24/7 Emergency Care',
            'description': 'Round-the-clock emergency services available for critical patient care',
            'icon': '🚑'
        },
        {
            'name': 'Advanced Diagnostics',
            'description': 'State-of-the-art imaging and diagnostic technology',
            'icon': '🔬'
        },
        {
            'name': 'Surgical Excellence',
            'description': 'Expert surgical interventions with minimal invasive techniques',
            'icon': '⚕️'
        },
        {
            'name': 'Patient Recovery',
            'description': 'Comprehensive rehabilitation and recovery programs',
            'icon': '💪'
        },
        {
            'name': 'Preventive Care',
            'description': 'Health screenings and preventive wellness programs',
            'icon': '🛡️'
        },
        {
            'name': 'Specialty Care',
            'description': 'Comprehensive care across multiple medical specialties',
            'icon': '🏥'
        },
    ]
    
    for service_data in services_data:
        service = Service(**service_data)
        db.session.add(service)
    
    db.session.commit()


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
