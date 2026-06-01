from fastapi import APIRouter, HTTPException, Form

from app.domain.doctor_domain import Doctor
from app.services import doctor_service

router = APIRouter(
    prefix="/doctors",
    tags=["Doctors"]
)


# ================= CREATE DOCTOR =================

@router.post("/", status_code=201)
async def create_doctor(
    staff_id: str = Form(...),
    department_id: str = Form(None),
    doctor_registration_no: str = Form(None),
    qualification: str = Form(None),
    specialization: str = Form(None),
    consultation_fee: float = Form(None),
    experience_years: int = Form(None),
    available_from: str = Form(None),
    available_to: str = Form(None),
    signature_url: str = Form(None),
):

    doctor = Doctor(
        staff_id=staff_id,
        department_id=department_id,
        doctor_registration_no=doctor_registration_no,
        qualification=qualification,
        specialization=specialization,
        consultation_fee=consultation_fee,
        experience_years=experience_years,
        available_from=available_from,
        available_to=available_to,
        signature_url=signature_url,
    )

    return await doctor_service.create_doctor(doctor)


# ================= GET ALL =================

@router.get("/")
async def get_all_doctors():

    return await doctor_service.get_all_doctors()


# ================= GET BY ID =================

@router.get("/{doctor_id}")
async def get_doctor(doctor_id: str):

    doctor = await doctor_service.get_doctor_by_id(doctor_id)

    if not doctor:
        raise HTTPException(404, "Doctor not found")

    return doctor


# ================= GET BY STAFF =================

@router.get("/staff/{staff_id}")
async def get_by_staff(staff_id: str):

    return await doctor_service.get_doctor_by_staff(staff_id)


# ================= GET BY DEPARTMENT =================

@router.get("/department/{department_id}")
async def get_by_department(department_id: str):

    return await doctor_service.get_doctors_by_department(department_id)


# ================= UPDATE =================

@router.put("/{doctor_id}")
async def update_doctor(
    doctor_id: str,
    staff_id: str = Form(...),
    department_id: str = Form(None),
    doctor_registration_no: str = Form(None),
    qualification: str = Form(None),
    specialization: str = Form(None),
    consultation_fee: float = Form(None),
    experience_years: int = Form(None),
    available_from: str = Form(None),
    available_to: str = Form(None),
    signature_url: str = Form(None),
    status: str = Form("ACTIVE"),
):

    doctor = Doctor(
        staff_id=staff_id,
        department_id=department_id,
        doctor_registration_no=doctor_registration_no,
        qualification=qualification,
        specialization=specialization,
        consultation_fee=consultation_fee,
        experience_years=experience_years,
        available_from=available_from,
        available_to=available_to,
        status=status,
    )

    await doctor_service.update_doctor(doctor_id, doctor)

    return {"message": "Doctor updated successfully"}


# ================= DELETE =================

@router.delete("/{doctor_id}")
async def delete_doctor(doctor_id: str):

    await doctor_service.delete_doctor(doctor_id)

    return {"message": "Doctor deleted successfully"}