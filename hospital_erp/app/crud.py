from sqlalchemy.orm import Session
from typing import List, Optional

from models.models import Patient, Doctor, Appointment, MedicalRecord, Prescription, Bill, Staff, Department, LabTest, Medicine
from schemas.schemas import PatientCreate, DoctorCreate, AppointmentCreate, MedicalRecordCreate, PrescriptionCreate, BillCreate, StaffCreate, DepartmentCreate, LabTestCreate, MedicineCreate

# Patient CRUD
def create_patient(db: Session, patient: PatientCreate) -> Patient:
    db_patient = Patient(**patient.model_dump())
    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)
    return db_patient

def get_patient(db: Session, patient_id: int) -> Optional[Patient]:
    return db.query(Patient).filter(Patient.id == patient_id).first()

def get_patients(db: Session, skip: int = 0, limit: int = 100) -> List[Patient]:
    return db.query(Patient).offset(skip).limit(limit).all()

def update_patient(db: Session, patient_id: int, patient_data: dict) -> Optional[Patient]:
    db_patient = get_patient(db, patient_id)
    if db_patient:
        for key, value in patient_data.items():
            setattr(db_patient, key, value)
        db.commit()
        db.refresh(db_patient)
    return db_patient

def delete_patient(db: Session, patient_id: int) -> bool:
    db_patient = get_patient(db, patient_id)
    if db_patient:
        db.delete(db_patient)
        db.commit()
        return True
    return False

# Doctor CRUD
def create_doctor(db: Session, doctor: DoctorCreate) -> Doctor:
    db_doctor = Doctor(**doctor.model_dump())
    db.add(db_doctor)
    db.commit()
    db.refresh(db_doctor)
    return db_doctor

def get_doctor(db: Session, doctor_id: int) -> Optional[Doctor]:
    return db.query(Doctor).filter(Doctor.id == doctor_id).first()

def get_doctors(db: Session, skip: int = 0, limit: int = 100) -> List[Doctor]:
    return db.query(Doctor).offset(skip).limit(limit).all()

def update_doctor(db: Session, doctor_id: int, doctor_data: dict) -> Optional[Doctor]:
    db_doctor = get_doctor(db, doctor_id)
    if db_doctor:
        for key, value in doctor_data.items():
            setattr(db_doctor, key, value)
        db.commit()
        db.refresh(db_doctor)
    return db_doctor

def delete_doctor(db: Session, doctor_id: int) -> bool:
    db_doctor = get_doctor(db, doctor_id)
    if db_doctor:
        db.delete(db_doctor)
        db.commit()
        return True
    return False

# Appointment CRUD
def create_appointment(db: Session, appointment: AppointmentCreate) -> Appointment:
    db_appointment = Appointment(**appointment.model_dump())
    db.add(db_appointment)
    db.commit()
    db.refresh(db_appointment)
    return db_appointment

def get_appointment(db: Session, appointment_id: int) -> Optional[Appointment]:
    return db.query(Appointment).filter(Appointment.id == appointment_id).first()

def get_appointments(db: Session, skip: int = 0, limit: int = 100) -> List[Appointment]:
    return db.query(Appointment).offset(skip).limit(limit).all()

def update_appointment_status(db: Session, appointment_id: int, status: str) -> Optional[Appointment]:
    db_appointment = get_appointment(db, appointment_id)
    if db_appointment:
        db_appointment.status = status
        db.commit()
        db.refresh(db_appointment)
    return db_appointment

def delete_appointment(db: Session, appointment_id: int) -> bool:
    db_appointment = get_appointment(db, appointment_id)
    if db_appointment:
        db.delete(db_appointment)
        db.commit()
        return True
    return False

# Medical Record CRUD
def create_medical_record(db: Session, medical_record: MedicalRecordCreate) -> MedicalRecord:
    db_medical_record = MedicalRecord(**medical_record.model_dump())
    db.add(db_medical_record)
    db.commit()
    db.refresh(db_medical_record)
    return db_medical_record

def get_medical_records_by_patient(db: Session, patient_id: int) -> List[MedicalRecord]:
    return db.query(MedicalRecord).filter(MedicalRecord.patient_id == patient_id).all()

# Prescription CRUD
def create_prescription(db: Session, prescription: PrescriptionCreate) -> Prescription:
    db_prescription = Prescription(**prescription.model_dump())
    db.add(db_prescription)
    db.commit()
    db.refresh(db_prescription)
    return db_prescription

def get_prescriptions_by_patient(db: Session, patient_id: int) -> List[Prescription]:
    return db.query(Prescription).filter(Prescription.patient_id == patient_id).all()

# Bill CRUD
def create_bill(db: Session, bill: BillCreate) -> Bill:
    db_bill = Bill(**bill.model_dump())
    db.add(db_bill)
    db.commit()
    db.refresh(db_bill)
    return db_bill

def get_bill(db: Session, bill_id: int) -> Optional[Bill]:
    return db.query(Bill).filter(Bill.id == bill_id).first()

def get_bills_by_patient(db: Session, patient_id: int) -> List[Bill]:
    return db.query(Bill).filter(Bill.patient_id == patient_id).all()

def update_bill_status(db: Session, bill_id: int, status: str) -> Optional[Bill]:
    db_bill = get_bill(db, bill_id)
    if db_bill:
        db_bill.status = status
        db.commit()
        db.refresh(db_bill)
    return db_bill

# Staff CRUD
def create_staff(db: Session, staff: StaffCreate) -> Staff:
    db_staff = Staff(**staff.model_dump())
    db.add(db_staff)
    db.commit()
    db.refresh(db_staff)
    return db_staff

def get_staff(db: Session, staff_id: int) -> Optional[Staff]:
    return db.query(Staff).filter(Staff.id == staff_id).first()

def get_all_staff(db: Session, skip: int = 0, limit: int = 100) -> List[Staff]:
    return db.query(Staff).offset(skip).limit(limit).all()

# Department CRUD
def create_department(db: Session, department: DepartmentCreate) -> Department:
    db_department = Department(**department.model_dump())
    db.add(db_department)
    db.commit()
    db.refresh(db_department)
    return db_department

def get_departments(db: Session, skip: int = 0, limit: int = 100) -> List[Department]:
    return db.query(Department).offset(skip).limit(limit).all()

# Lab Test CRUD
def create_lab_test(db: Session, lab_test: LabTestCreate) -> LabTest:
    db_lab_test = LabTest(**lab_test.model_dump())
    db.add(db_lab_test)
    db.commit()
    db.refresh(db_lab_test)
    return db_lab_test

def update_lab_test_result(db: Session, lab_test_id: int, result: str) -> Optional[LabTest]:
    db_lab_test = db.query(LabTest).filter(LabTest.id == lab_test_id).first()
    if db_lab_test:
        db_lab_test.result = result
        db_lab_test.status = "completed"
        db.commit()
        db.refresh(db_lab_test)
    return db_lab_test

def get_lab_tests_by_patient(db: Session, patient_id: int) -> List[LabTest]:
    return db.query(LabTest).filter(LabTest.patient_id == patient_id).all()

# Medicine/Pharmacy CRUD
def create_medicine(db: Session, medicine: MedicineCreate) -> Medicine:
    db_medicine = Medicine(**medicine.model_dump())
    db.add(db_medicine)
    db.commit()
    db.refresh(db_medicine)
    return db_medicine

def get_medicines(db: Session, skip: int = 0, limit: int = 100) -> List[Medicine]:
    return db.query(Medicine).offset(skip).limit(limit).all()

def update_medicine_stock(db: Session, medicine_id: int, quantity: int) -> Optional[Medicine]:
    db_medicine = db.query(Medicine).filter(Medicine.id == medicine_id).first()
    if db_medicine:
        db_medicine.stock_quantity = quantity
        db.commit()
        db.refresh(db_medicine)
    return db_medicine
