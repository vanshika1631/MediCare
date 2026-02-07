from flask import Blueprint, request, jsonify
from functools import wraps
from datetime import datetime
from models import db, Department, Doctor, Service, Appointment
from config import Config

api = Blueprint('api', __name__, url_prefix='/api')


def require_auth(f):
    """Decorator to require basic auth for admin endpoints"""
    @wraps(f)
    def decorated(*args, **kwargs):
        auth = request.headers.get('Authorization')
        
        if not auth:
            return jsonify({'error': 'Missing authorization header'}), 401
        
        try:
            auth_type, credentials = auth.split(' ')
            if auth_type.lower() != 'basic':
                return jsonify({'error': 'Invalid authorization type'}), 401
            
            import base64
            username, password = base64.b64decode(credentials).decode('utf-8').split(':')
            
            if username == Config.ADMIN_USERNAME and password == Config.ADMIN_PASSWORD:
                return f(*args, **kwargs)
            else:
                return jsonify({'error': 'Invalid credentials'}), 401
        except Exception as e:
            return jsonify({'error': 'Invalid authorization header'}), 401
    
    return decorated


# ==================== DEPARTMENTS ====================

@api.route('/departments', methods=['GET'])
def get_departments():
    """Get all departments"""
    departments = Department.query.all()
    return jsonify([dept.to_dict() for dept in departments])


@api.route('/departments', methods=['POST'])
@require_auth
def create_department():
    """Create a new department"""
    data = request.get_json()
    
    if not data or not data.get('name'):
        return jsonify({'error': 'Name is required'}), 400
    
    if Department.query.filter_by(name=data.get('name')).first():
        return jsonify({'error': 'Department already exists'}), 400
    
    dept = Department(
        name=data.get('name'),
        description=data.get('description'),
        icon=data.get('icon')
    )
    
    db.session.add(dept)
    db.session.commit()
    
    return jsonify(dept.to_dict()), 201


@api.route('/departments/<int:dept_id>', methods=['GET'])
def get_department(dept_id):
    """Get a specific department"""
    dept = Department.query.get_or_404(dept_id)
    return jsonify(dept.to_dict())


@api.route('/departments/<int:dept_id>', methods=['PUT'])
@require_auth
def update_department(dept_id):
    """Update a department"""
    dept = Department.query.get_or_404(dept_id)
    data = request.get_json()
    
    if 'name' in data:
        dept.name = data['name']
    if 'description' in data:
        dept.description = data['description']
    if 'icon' in data:
        dept.icon = data['icon']
    
    db.session.commit()
    return jsonify(dept.to_dict())


@api.route('/departments/<int:dept_id>', methods=['DELETE'])
@require_auth
def delete_department(dept_id):
    """Delete a department"""
    dept = Department.query.get_or_404(dept_id)
    db.session.delete(dept)
    db.session.commit()
    return jsonify({'message': 'Department deleted successfully'})


# ==================== DOCTORS ====================

@api.route('/doctors', methods=['GET'])
def get_doctors():
    """Get all doctors"""
    doctors = Doctor.query.all()
    return jsonify([doc.to_dict() for doc in doctors])


@api.route('/doctors', methods=['POST'])
@require_auth
def create_doctor():
    """Create a new doctor"""
    data = request.get_json()
    
    if not data or not data.get('name') or not data.get('department_id'):
        return jsonify({'error': 'Name and department_id are required'}), 400
    
    dept = Department.query.get(data.get('department_id'))
    if not dept:
        return jsonify({'error': 'Department not found'}), 404
    
    doctor = Doctor(
        name=data.get('name'),
        specialty=data.get('specialty', ''),
        department_id=data.get('department_id'),
        education=data.get('education'),
        experience=data.get('experience'),
        availability=data.get('availability'),
        email=data.get('email'),
        phone=data.get('phone')
    )
    
    db.session.add(doctor)
    db.session.commit()
    
    return jsonify(doctor.to_dict()), 201


@api.route('/doctors/<int:doc_id>', methods=['GET'])
def get_doctor(doc_id):
    """Get a specific doctor"""
    doctor = Doctor.query.get_or_404(doc_id)
    return jsonify(doctor.to_dict())


@api.route('/doctors/<int:doc_id>', methods=['PUT'])
@require_auth
def update_doctor(doc_id):
    """Update a doctor"""
    doctor = Doctor.query.get_or_404(doc_id)
    data = request.get_json()
    
    if 'name' in data:
        doctor.name = data['name']
    if 'specialty' in data:
        doctor.specialty = data['specialty']
    if 'education' in data:
        doctor.education = data['education']
    if 'experience' in data:
        doctor.experience = data['experience']
    if 'availability' in data:
        doctor.availability = data['availability']
    if 'email' in data:
        doctor.email = data['email']
    if 'phone' in data:
        doctor.phone = data['phone']
    
    db.session.commit()
    return jsonify(doctor.to_dict())


@api.route('/doctors/<int:doc_id>', methods=['DELETE'])
@require_auth
def delete_doctor(doc_id):
    """Delete a doctor"""
    doctor = Doctor.query.get_or_404(doc_id)
    db.session.delete(doctor)
    db.session.commit()
    return jsonify({'message': 'Doctor deleted successfully'})


# ==================== SERVICES ====================

@api.route('/services', methods=['GET'])
def get_services():
    """Get all services"""
    services = Service.query.all()
    return jsonify([service.to_dict() for service in services])


@api.route('/services', methods=['POST'])
@require_auth
def create_service():
    """Create a new service"""
    data = request.get_json()
    
    if not data or not data.get('name'):
        return jsonify({'error': 'Name is required'}), 400
    
    service = Service(
        name=data.get('name'),
        description=data.get('description'),
        icon=data.get('icon')
    )
    
    db.session.add(service)
    db.session.commit()
    
    return jsonify(service.to_dict()), 201


@api.route('/services/<int:service_id>', methods=['GET'])
def get_service(service_id):
    """Get a specific service"""
    service = Service.query.get_or_404(service_id)
    return jsonify(service.to_dict())


@api.route('/services/<int:service_id>', methods=['PUT'])
@require_auth
def update_service(service_id):
    """Update a service"""
    service = Service.query.get_or_404(service_id)
    data = request.get_json()
    
    if 'name' in data:
        service.name = data['name']
    if 'description' in data:
        service.description = data['description']
    if 'icon' in data:
        service.icon = data['icon']
    
    db.session.commit()
    return jsonify(service.to_dict())


@api.route('/services/<int:service_id>', methods=['DELETE'])
@require_auth
def delete_service(service_id):
    """Delete a service"""
    service = Service.query.get_or_404(service_id)
    db.session.delete(service)
    db.session.commit()
    return jsonify({'message': 'Service deleted successfully'})


# ==================== APPOINTMENTS ====================

@api.route('/appointments', methods=['GET'])
def get_appointments():
    """Get all appointments"""
    appointments = Appointment.query.all()
    return jsonify([apt.to_dict() for apt in appointments])


@api.route('/appointments', methods=['POST'])
def create_appointment():
    """Create a new appointment"""
    data = request.get_json()
    
    required_fields = ['firstName', 'lastName', 'email', 'phone', 'department', 'doctor', 'date', 'time']
    if not all(data.get(field) for field in required_fields):
        return jsonify({'error': 'Missing required fields'}), 400
    
    dept = Department.query.filter_by(name=data.get('department')).first()
    if not dept:
        return jsonify({'error': 'Department not found'}), 404
    
    doctor = Doctor.query.filter_by(name=data.get('doctor')).first()
    if not doctor:
        return jsonify({'error': 'Doctor not found'}), 404
    
    try:
        apt = Appointment(
            first_name=data.get('firstName'),
            last_name=data.get('lastName'),
            email=data.get('email'),
            phone=data.get('phone'),
            department_id=dept.id,
            doctor_id=doctor.id,
            appointment_date=datetime.strptime(data.get('date'), '%Y-%m-%d').date(),
            appointment_time=datetime.strptime(data.get('time'), '%H:%M').time(),
            reason=data.get('reason'),
            status='pending'
        )
        
        db.session.add(apt)
        db.session.commit()
        
        return jsonify(apt.to_dict()), 201
    except ValueError as e:
        return jsonify({'error': f'Invalid date or time format: {str(e)}'}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Error creating appointment: {str(e)}'}), 500


@api.route('/appointments/<int:apt_id>', methods=['GET'])
def get_appointment(apt_id):
    """Get a specific appointment"""
    apt = Appointment.query.get_or_404(apt_id)
    return jsonify(apt.to_dict())


@api.route('/appointments/<int:apt_id>', methods=['PUT'])
@require_auth
def update_appointment(apt_id):
    """Update an appointment"""
    apt = Appointment.query.get_or_404(apt_id)
    data = request.get_json()
    
    if 'status' in data:
        apt.status = data['status']
    
    if 'firstName' in data:
        apt.first_name = data['firstName']
    if 'lastName' in data:
        apt.last_name = data['lastName']
    if 'email' in data:
        apt.email = data['email']
    if 'phone' in data:
        apt.phone = data['phone']
    
    db.session.commit()
    return jsonify(apt.to_dict())


@api.route('/appointments/<int:apt_id>', methods=['DELETE'])
@require_auth
def delete_appointment(apt_id):
    """Delete an appointment"""
    apt = Appointment.query.get_or_404(apt_id)
    db.session.delete(apt)
    db.session.commit()
    return jsonify({'message': 'Appointment deleted successfully'})


# ==================== STATS ====================

@api.route('/stats', methods=['GET'])
@require_auth
def get_stats():
    """Get appointment statistics"""
    total = Appointment.query.count()
    pending = Appointment.query.filter_by(status='pending').count()
    confirmed = Appointment.query.filter_by(status='confirmed').count()
    completed = Appointment.query.filter_by(status='completed').count()
    
    return jsonify({
        'total': total,
        'pending': pending,
        'confirmed': confirmed,
        'completed': completed
    })


# ==================== HEALTH CHECK ====================

@api.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'message': 'Backend is running'}), 200
