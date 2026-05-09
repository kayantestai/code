from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from database.database import get_db
from app.crud import (
    create_patient, get_patient, get_patients, update_patient, delete_patient,
    create_doctor, get_doctor, get_doctors, update_doctor, delete_doctor,
    create_appointment, get_appointment, get_appointments, update_appointment_status,
    create_medical_record, get_medical_records_by_patient,
    create_prescription, get_prescriptions_by_patient,
    create_bill, get_bill, get_bills_by_patient, update_bill_status,
    create_staff, get_staff, get_all_staff,
    create_department, get_departments,
    create_lab_test, update_lab_test_result, get_lab_tests_by_patient,
    create_medicine, get_medicines, update_medicine_stock
)
from schemas.schemas import (
    PatientCreate, PatientResponse,
    DoctorCreate, DoctorResponse,
    AppointmentCreate, AppointmentResponse,
    MedicalRecordCreate, MedicalRecordResponse,
    PrescriptionCreate, PrescriptionResponse,
    BillCreate, BillResponse,
    StaffCreate, StaffResponse,
    DepartmentCreate, DepartmentResponse,
    LabTestCreate, LabTestResponse,
    MedicineCreate, MedicineResponse
)

router = APIRouter()

# Patient Routes
@router.post("/patients/", response_model=PatientResponse)
def register_patient(patient: PatientCreate, db: Session = Depends(get_db)):
    return create_patient(db=db, patient=patient)

@router.get("/patients/{patient_id}", response_model=PatientResponse)
def read_patient(patient_id: int, db: Session = Depends(get_db)):
    db_patient = get_patient(db, patient_id)
    if db_patient is None:
        raise HTTPException(status_code=404, detail="Patient not found")
    return db_patient

@router.get("/patients/", response_model=List[PatientResponse])
def read_patients(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_patients(db, skip=skip, limit=limit)

@router.put("/patients/{patient_id}", response_model=PatientResponse)
def modify_patient(patient_id: int, patient_data: dict, db: Session = Depends(get_db)):
    db_patient = update_patient(db, patient_id, patient_data)
    if db_patient is None:
        raise HTTPException(status_code=404, detail="Patient not found")
    return db_patient

@router.delete("/patients/{patient_id}")
def remove_patient(patient_id: int, db: Session = Depends(get_db)):
    success = delete_patient(db, patient_id)
    if not success:
        raise HTTPException(status_code=404, detail="Patient not found")
    return {"message": "Patient deleted successfully"}

# Doctor Routes
@router.post("/doctors/", response_model=DoctorResponse)
def register_doctor(doctor: DoctorCreate, db: Session = Depends(get_db)):
    return create_doctor(db=db, doctor=doctor)

@router.get("/doctors/{doctor_id}", response_model=DoctorResponse)
def read_doctor(doctor_id: int, db: Session = Depends(get_db)):
    db_doctor = get_doctor(db, doctor_id)
    if db_doctor is None:
        raise HTTPException(status_code=404, detail="Doctor not found")
    return db_doctor

@router.get("/doctors/", response_model=List[DoctorResponse])
def read_doctors(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_doctors(db, skip=skip, limit=limit)

# Appointment Routes
@router.post("/appointments/", response_model=AppointmentResponse)
def schedule_appointment(appointment: AppointmentCreate, db: Session = Depends(get_db)):
    return create_appointment(db=db, appointment=appointment)

@router.get("/appointments/{appointment_id}", response_model=AppointmentResponse)
def read_appointment(appointment_id: int, db: Session = Depends(get_db)):
    db_appointment = get_appointment(db, appointment_id)
    if db_appointment is None:
        raise HTTPException(status_code=404, detail="Appointment not found")
    return db_appointment

@router.put("/appointments/{appointment_id}/status", response_model=AppointmentResponse)
def update_appointment(appointment_id: int, status: str, db: Session = Depends(get_db)):
    db_appointment = update_appointment_status(db, appointment_id, status)
    if db_appointment is None:
        raise HTTPException(status_code=404, detail="Appointment not found")
    return db_appointment

# Medical Record Routes
@router.post("/medical-records/", response_model=MedicalRecordResponse)
def add_medical_record(record: MedicalRecordCreate, db: Session = Depends(get_db)):
    return create_medical_record(db=db, medical_record=record)

@router.get("/patients/{patient_id}/medical-records", response_model=List[MedicalRecordResponse])
def get_patient_records(patient_id: int, db: Session = Depends(get_db)):
    return get_medical_records_by_patient(db, patient_id)

# Prescription Routes
@router.post("/prescriptions/", response_model=PrescriptionResponse)
def add_prescription(prescription: PrescriptionCreate, db: Session = Depends(get_db)):
    return create_prescription(db=db, prescription=prescription)

@router.get("/patients/{patient_id}/prescriptions", response_model=List[PrescriptionResponse])
def get_patient_prescriptions(patient_id: int, db: Session = Depends(get_db)):
    return get_prescriptions_by_patient(db, patient_id)

# Billing Routes
@router.post("/bills/", response_model=BillResponse)
def generate_bill(bill: BillCreate, db: Session = Depends(get_db)):
    return create_bill(db=db, bill=bill)

@router.get("/bills/{bill_id}", response_model=BillResponse)
def read_bill(bill_id: int, db: Session = Depends(get_db)):
    db_bill = get_bill(db, bill_id)
    if db_bill is None:
        raise HTTPException(status_code=404, detail="Bill not found")
    return db_bill

@router.put("/bills/{bill_id}/pay", response_model=BillResponse)
def pay_bill(bill_id: int, db: Session = Depends(get_db)):
    db_bill = update_bill_status(db, bill_id, "paid")
    if db_bill is None:
        raise HTTPException(status_code=404, detail="Bill not found")
    return db_bill

# Staff Routes
@router.post("/staff/", response_model=StaffResponse)
def add_staff(staff: StaffCreate, db: Session = Depends(get_db)):
    return create_staff(db=db, staff=staff)

@router.get("/staff/", response_model=List[StaffResponse])
def get_staff_list(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_all_staff(db, skip=skip, limit=limit)

# Department Routes
@router.post("/departments/", response_model=DepartmentResponse)
def add_department(department: DepartmentCreate, db: Session = Depends(get_db)):
    return create_department(db=db, department=department)

@router.get("/departments/", response_model=List[DepartmentResponse])
def get_departments_list(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_departments(db, skip=skip, limit=limit)

# Lab Test Routes
@router.post("/lab-tests/", response_model=LabTestResponse)
def request_lab_test(lab_test: LabTestCreate, db: Session = Depends(get_db)):
    return create_lab_test(db=db, lab_test=lab_test)

@router.put("/lab-tests/{lab_test_id}/result", response_model=LabTestResponse)
def submit_lab_result(lab_test_id: int, result: str, db: Session = Depends(get_db)):
    db_lab_test = update_lab_test_result(db, lab_test_id, result)
    if db_lab_test is None:
        raise HTTPException(status_code=404, detail="Lab test not found")
    return db_lab_test

# Pharmacy/Medicine Routes
@router.post("/medicines/", response_model=MedicineResponse)
def add_medicine(medicine: MedicineCreate, db: Session = Depends(get_db)):
    return create_medicine(db=db, medicine=medicine)

@router.get("/medicines/", response_model=List[MedicineResponse])
def get_medicines_list(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_medicines(db, skip=skip, limit=limit)

@router.put("/medicines/{medicine_id}/stock", response_model=MedicineResponse)
def update_stock(medicine_id: int, quantity: int, db: Session = Depends(get_db)):
    db_medicine = update_medicine_stock(db, medicine_id, quantity)
    if db_medicine is None:
        raise HTTPException(status_code=404, detail="Medicine not found")
    return db_medicine
