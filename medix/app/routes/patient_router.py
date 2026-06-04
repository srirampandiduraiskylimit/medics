from fastapi import APIRouter, HTTPException, Form
from datetime import datetime
from app.domain.patient_domain import Patient
from app.services import patient_service

router = APIRouter(
    prefix="/patients",
    tags=["Patients"]
)


# ================= CREATE =================

@router.post("/", status_code=201)
async def create_patient(
    clinic_id: str = Form(...),
    branch_id: str = Form(None),
    patient_no: str = Form(...),
    first_name: str = Form(...),
    last_name: str = Form(None),
    gender: str = Form(None),
    dob: str = Form(None),
    mobile: str = Form(None),
    email: str = Form(None),
    address_line1: str = Form(None),
    address_line2: str = Form(None),
    city: str = Form(None),
    state: str = Form(None),
    country: str = Form(None),
    pincode: str = Form(None),
    allergies: str = Form(None),
    chronic_disease: str = Form(None),
    insurance_provider: str = Form(None),
    insurance_number: str = Form(None),
    height_cm: float = Form(None),
    weight_kg: float = Form(None),
    bmi: float = Form(None),
):

    # Convert string date to date object
    dob_date = None
    if dob:
        try:
            dob_date = datetime.strptime(dob, "%Y-%m-%d").date()
        except ValueError:
            raise HTTPException(400, "Invalid date format for dob. Use YYYY-MM-DD")

    patient = Patient(
        clinic_id=clinic_id,
        branch_id=branch_id,
        patient_no=patient_no,
        first_name=first_name,
        last_name=last_name,
        gender=gender,
        dob=dob_date,  # Pass date object instead of string
        mobile=mobile,
        email=email,
        address_line1=address_line1,
        address_line2=address_line2,
        city=city,
        state=state,
        country=country,
        pincode=pincode,
        allergies=allergies,
        chronic_disease=chronic_disease,
        insurance_provider=insurance_provider,
        insurance_number=insurance_number,
        height_cm=height_cm,
        weight_kg=weight_kg,
        bmi=bmi,
    )

    return await patient_service.create_patient(patient)


# ================= GET ALL =================

@router.get("/")
async def get_all_patients():

    return await patient_service.get_all_patients()


# ================= GET BY ID =================

@router.get("/{patient_id}")
async def get_patient(patient_id: str):

    patient = await patient_service.get_patient_by_id(patient_id)

    if not patient:
        raise HTTPException(404, "Patient not found")

    return patient


# ================= GET BY CLINIC =================

@router.get("/clinic/{clinic_id}")
async def get_by_clinic(clinic_id: str):

    return await patient_service.get_patients_by_clinic(clinic_id)


# ================= GET BY MOBILE =================

@router.get("/mobile/{mobile}")
async def get_by_mobile(mobile: str):

    return await patient_service.get_patient_by_mobile(mobile)


# ================= UPDATE =================

@router.put("/{patient_id}")
async def update_patient(
    patient_id: str,
    clinic_id: str = Form(...),
    branch_id: str = Form(None),
    patient_no: str = Form(...),
    first_name: str = Form(...),
    last_name: str = Form(None),
    gender: str = Form(None),
    dob: str = Form(None),
    mobile: str = Form(None),
    email: str = Form(None),
    status: str = Form("ACTIVE"),
):

    # Convert string date to date object
    dob_date = None
    if dob:
        try:
            dob_date = datetime.strptime(dob, "%Y-%m-%d").date()
        except ValueError:
            raise HTTPException(400, "Invalid date format for dob. Use YYYY-MM-DD")

    patient = Patient(
        clinic_id=clinic_id,
        branch_id=branch_id,
        patient_no=patient_no,
        first_name=first_name,
        last_name=last_name,
        gender=gender,
        dob=dob_date,  # Pass date object instead of string
        mobile=mobile,
        email=email,
        status=status,
    )

    await patient_service.update_patient(patient_id, patient)

    return {"message": "Patient updated successfully"}


# ================= DELETE =================

@router.delete("/{patient_id}")
async def delete_patient(patient_id: str):

    await patient_service.delete_patient(patient_id)

    return {"message": "Patient deleted successfully"}