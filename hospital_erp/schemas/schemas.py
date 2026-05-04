from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

# Patient Schemas
class PatientBase(BaseModel):
    first_name: str
    last_name: str
    date_of_birth: datetime
    gender: str
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    address: Optional[str] = None
    blood_group: Optional[str] = None
    emergency_contact: Optional[str] = None

class PatientCreate(PatientBase):
    pass

class PatientResponse(PatientBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Doctor Schemas
class DoctorBase(BaseModel):
    first_name: str
    last_name: str
    specialization: str
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    license_number: str
    consultation_fee: Optional[float] = None
    is_available: bool = True

class DoctorCreate(DoctorBase):
    pass

class DoctorResponse(DoctorBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Appointment Schemas
class AppointmentBase(BaseModel):
    patient_id: int
    doctor_id: int
    appointment_date: datetime
    notes: Optional[str] = None

class AppointmentCreate(AppointmentBase):
    pass

class AppointmentResponse(AppointmentBase):
    id: int
    status: str
    created_at: datetime
    patient: Optional[PatientResponse] = None
    doctor: Optional[DoctorResponse] = None
    
    class Config:
        from_attributes = True

# Medical Record Schemas
class MedicalRecordBase(BaseModel):
    patient_id: int
    doctor_id: Optional[int] = None
    diagnosis: Optional[str] = None
    symptoms: Optional[str] = None
    treatment: Optional[str] = None

class MedicalRecordCreate(MedicalRecordBase):
    pass

class MedicalRecordResponse(MedicalRecordBase):
    id: int
    visit_date: datetime
    created_at: datetime
    
    class Config:
        from_attributes = True

# Prescription Schemas
class PrescriptionBase(BaseModel):
    patient_id: int
    doctor_id: int
    medication_name: str
    dosage: Optional[str] = None
    frequency: Optional[str] = None
    duration_days: Optional[int] = None
    instructions: Optional[str] = None

class PrescriptionCreate(PrescriptionBase):
    pass

class PrescriptionResponse(PrescriptionBase):
    id: int
    prescribed_date: datetime
    
    class Config:
        from_attributes = True

# Bill Schemas
class BillBase(BaseModel):
    patient_id: int
    amount: float
    description: Optional[str] = None
    payment_method: Optional[str] = None

class BillCreate(BillBase):
    pass

class BillResponse(BillBase):
    id: int
    status: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# Staff Schemas
class StaffBase(BaseModel):
    first_name: str
    last_name: str
    role: str
    department: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    hire_date: Optional[datetime] = None
    is_active: bool = True

class StaffCreate(StaffBase):
    pass

class StaffResponse(StaffBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Department Schemas
class DepartmentBase(BaseModel):
    name: str
    description: Optional[str] = None
    head_doctor_id: Optional[int] = None

class DepartmentCreate(DepartmentBase):
    pass

class DepartmentResponse(DepartmentBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Lab Test Schemas
class LabTestBase(BaseModel):
    patient_id: int
    test_name: str
    test_type: Optional[str] = None
    result: Optional[str] = None
    requested_by: Optional[int] = None

class LabTestCreate(LabTestBase):
    pass

class LabTestResponse(LabTestBase):
    id: int
    status: str
    test_date: Optional[datetime] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

# Medicine Schemas
class MedicineBase(BaseModel):
    name: str
    generic_name: Optional[str] = None
    category: Optional[str] = None
    stock_quantity: int = 0
    unit_price: Optional[float] = None
    expiry_date: Optional[datetime] = None
    manufacturer: Optional[str] = None

class MedicineCreate(MedicineBase):
    pass

class MedicineResponse(MedicineBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True
