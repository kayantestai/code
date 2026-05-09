# Hospital ERP/HIS System

A comprehensive Hospital Information System (HIS) and Enterprise Resource Planning (ERP) solution built with FastAPI.

## Features

### Core Modules
- **Patient Management**: Register, view, update, and manage patient records
- **Doctor Management**: Manage doctor profiles, specializations, and availability
- **Appointment Scheduling**: Book, view, and manage patient appointments
- **Electronic Health Records (EHR)**: Maintain medical records, diagnoses, and treatments
- **Prescription Management**: Create and track medication prescriptions
- **Billing System**: Generate bills, track payments, and manage financial records
- **Staff Management**: Manage hospital staff across departments
- **Department Management**: Organize hospital departments
- **Laboratory Management**: Request and track lab tests with results
- **Pharmacy/Inventory**: Manage medicine stock and inventory

## Tech Stack

- **Backend**: FastAPI (Python)
- **Database**: SQLite (easily switchable to PostgreSQL/MySQL)
- **ORM**: SQLAlchemy
- **Validation**: Pydantic
- **API Documentation**: Swagger UI / ReDoc

## Project Structure

```
hospital_erp/
├── app/
│   ├── crud.py          # Database operations
│   └── __init__.py
├── database/
│   ├── database.py      # Database configuration
│   └── __init__.py
├── models/
│   ├── models.py        # SQLAlchemy models
│   └── __init__.py
├── routers/
│   ├── routes.py        # API endpoints
│   └── __init__.py
├── schemas/
│   ├── schemas.py       # Pydantic schemas
│   └── __init__.py
├── main.py              # Application entry point
└── requirements.txt     # Dependencies
```

## Installation

1. **Clone or navigate to the project directory**:
   ```bash
   cd hospital_erp
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

## API Endpoints

### Patient Management
- `POST /api/v1/patients/` - Register a new patient
- `GET /api/v1/patients/` - List all patients
- `GET /api/v1/patients/{patient_id}` - Get patient details
- `PUT /api/v1/patients/{patient_id}` - Update patient information
- `DELETE /api/v1/patients/{patient_id}` - Delete patient

### Doctor Management
- `POST /api/v1/doctors/` - Add a new doctor
- `GET /api/v1/doctors/` - List all doctors
- `GET /api/v1/doctors/{doctor_id}` - Get doctor details

### Appointments
- `POST /api/v1/appointments/` - Schedule an appointment
- `GET /api/v1/appointments/{appointment_id}` - Get appointment details
- `PUT /api/v1/appointments/{appointment_id}/status` - Update appointment status

### Medical Records
- `POST /api/v1/medical-records/` - Create medical record
- `GET /api/v1/patients/{patient_id}/medical-records` - Get patient's medical records

### Prescriptions
- `POST /api/v1/prescriptions/` - Create prescription
- `GET /api/v1/patients/{patient_id}/prescriptions` - Get patient's prescriptions

### Billing
- `POST /api/v1/bills/` - Generate bill
- `GET /api/v1/bills/{bill_id}` - Get bill details
- `PUT /api/v1/bills/{bill_id}/pay` - Mark bill as paid

### Staff Management
- `POST /api/v1/staff/` - Add staff member
- `GET /api/v1/staff/` - List all staff

### Departments
- `POST /api/v1/departments/` - Create department
- `GET /api/v1/departments/` - List all departments

### Laboratory
- `POST /api/v1/lab-tests/` - Request lab test
- `PUT /api/v1/lab-tests/{lab_test_id}/result` - Submit lab result

### Pharmacy
- `POST /api/v1/medicines/` - Add medicine to inventory
- `GET /api/v1/medicines/` - List all medicines
- `PUT /api/v1/medicines/{medicine_id}/stock` - Update stock quantity

## API Documentation

Once the server is running, access:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Example Usage

### Register a Patient
```bash
curl -X POST "http://localhost:8000/api/v1/patients/" \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "John",
    "last_name": "Doe",
    "date_of_birth": "1990-01-15T00:00:00",
    "gender": "Male",
    "phone": "+1234567890",
    "email": "john.doe@example.com",
    "blood_group": "O+"
  }'
```

### Schedule an Appointment
```bash
curl -X POST "http://localhost:8000/api/v1/appointments/" \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": 1,
    "doctor_id": 1,
    "appointment_date": "2024-01-20T10:00:00",
    "notes": "Regular checkup"
  }'
```

## Database

By default, the system uses SQLite (`hospital.db`). To use PostgreSQL or MySQL:

1. Install the appropriate driver:
   ```bash
   pip install psycopg2-binary  # For PostgreSQL
   pip install pymysql          # For MySQL
   ```

2. Update `database/database.py`:
   ```python
   SQLALCHEMY_DATABASE_URL = "postgresql://user:password@localhost/dbname"
   # or
   SQLALCHEMY_DATABASE_URL = "mysql+pymysql://user:password@localhost/dbname"
   ```

## License

MIT License

## Support

For issues or questions, please refer to the API documentation at `/docs` endpoint.
