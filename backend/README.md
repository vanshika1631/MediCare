# Hospital Management System - Backend API

A Python Flask-based REST API backend for the hospital management system. Handles appointment booking, doctor/department management, and admin dashboard functionality.

## Features

- **REST API** with 25+ endpoints
- **SQLite Database** with automatic data seeding
- **Department Management**: CRUD operations for hospital departments
- **Doctor Management**: Manage doctor profiles and availability
- **Service Management**: Manage hospital services
- **Appointment Booking**: Create and manage patient appointments
- **Admin Dashboard**: View appointment statistics and manage appointments
- **Basic Authentication**: Protect admin endpoints
- **CORS Support**: Allow frontend to communicate from different origins

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup Steps

1. **Install Dependencies**

```bash
cd backend
pip install -r requirements.txt
```

2. **Start the Backend**

```bash
python app.py
```

The API will be available at `http://localhost:5000`

Health check: `http://localhost:5000/api/health`

## API Endpoints

### Authentication
Admin endpoints require Basic Authentication header:
```
Authorization: Basic base64(username:password)
```

Default credentials:
- Username: `admin`
- Password: `admin123`

### Departments
- `GET /api/departments` - Get all departments
- `POST /api/departments` - Create department (admin)
- `PUT /api/departments/<id>` - Update department (admin)
- `DELETE /api/departments/<id>` - Delete department (admin)

### Doctors
- `GET /api/doctors` - Get all doctors
- `POST /api/doctors` - Create doctor (admin)
- `PUT /api/doctors/<id>` - Update doctor (admin)
- `DELETE /api/doctors/<id>` - Delete doctor (admin)

### Services
- `GET /api/services` - Get all services
- `POST /api/services` - Create service (admin)
- `PUT /api/services/<id>` - Update service (admin)
- `DELETE /api/services/<id>` - Delete service (admin)

### Appointments
- `GET /api/appointments` - Get all appointments
- `POST /api/appointments` - Create appointment
- `PUT /api/appointments/<id>` - Update appointment (admin)
- `DELETE /api/appointments/<id>` - Delete appointment (admin)

### Statistics
- `GET /api/stats` - Get appointment statistics (admin)

### Health Check
- `GET /api/health` - System health status

## Database Models

### Department
- `id` (Integer, Primary Key)
- `name` (String, Unique)
- `description` (Text)
- `icon` (String)

### Doctor
- `id` (Integer, Primary Key)
- `name` (String)
- `specialty` (String)
- `department_id` (Foreign Key)
- `education` (String)
- `experience` (String)
- `availability` (String)
- `email` (String)
- `phone` (String)

### Service
- `id` (Integer, Primary Key)
- `name` (String)
- `description` (Text)
- `icon` (String)

### Appointment
- `id` (Integer, Primary Key)
- `first_name` (String)
- `last_name` (String)
- `email` (String)
- `phone` (String)
- `department_id` (Foreign Key)
- `doctor_id` (Foreign Key)
- `appointment_date` (Date)
- `appointment_time` (Time)
- `reason` (Text)
- `status` (String: pending, confirmed, completed, cancelled)
- `created_at` (DateTime)
- `updated_at` (DateTime)

## Configuration

Edit `.env` file to customize:

```
FLASK_ENV=development          # development or production
FLASK_DEBUG=True               # Enable debug mode
SECRET_KEY=dev-secret-key      # Change in production
DATABASE_URL=sqlite:///...     # Database connection
ADMIN_USERNAME=admin           # Admin username
ADMIN_PASSWORD=admin123        # Admin password (CHANGE IN PRODUCTION!)
```

## Sample Data

The database is automatically seeded with:
- 5 Departments (Cardiology, Neurology, Orthopedics, Pediatrics, Dermatology)
- 5 Doctors (one per department)
- 6 Services (emergency, diagnostics, surgery, recovery, preventive, specialty)

## Example Requests

### Create Appointment
```bash
curl -X POST http://localhost:5000/api/appointments \
  -H "Content-Type: application/json" \
  -d '{
    "firstName": "John",
    "lastName": "Doe",
    "email": "john@example.com",
    "phone": "+1-555-1234",
    "department": "Cardiology",
    "doctor": "Dr. Sarah Mitchell",
    "date": "2026-02-15",
    "time": "10:00",
    "reason": "Regular checkup"
  }'
```

### Get Statistics (Admin)
```bash
curl http://localhost:5000/api/stats \
  -H "Authorization: Basic YWRtaW46YWRtaW4xMjM="
```

## Troubleshooting

### Port Already in Use
Change port in `app.py`: `app.run(..., port=5001)`

### ModuleNotFoundError
Install dependencies: `pip install -r requirements.txt`

### CORS Errors
Verify backend CORS is enabled and frontend URL is allowed in `config.py`

### Database Issues
Delete `hospital.db` and restart the application

## Production Deployment

For production:

1. Change admin credentials in `.env`
2. Set `FLASK_ENV=production`
3. Generate new `SECRET_KEY`
4. Use PostgreSQL instead of SQLite
5. Deploy with Gunicorn or uWSGI
6. Enable HTTPS/SSL
7. Configure proper logging and monitoring

## File Structure

```
backend/
├── app.py              # Flask application
├── config.py           # Configuration
├── models.py           # Database models
├── routes.py           # API endpoints
├── requirements.txt    # Dependencies
├── .env               # Environment variables
├── run.bat            # Windows launcher
├── hospital.db        # SQLite database
└── README.md          # This file
```

## Support

- Flask Documentation: https://flask.palletsprojects.com/
- SQLAlchemy: https://docs.sqlalchemy.org/
- Flask-CORS: https://flask-cors.readthedocs.io/
