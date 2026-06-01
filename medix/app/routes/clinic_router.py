from fastapi import APIRouter, HTTPException, Form

from app.domain.clinic_domain import Clinic
from app.services import clinic_service

router = APIRouter(
    prefix="/clinics",
    tags=["Clinics"]
)


# ================= CREATE CLINIC =================

@router.post("/", status_code=201)
async def create_clinic(
    clinic_code: str = Form(...),
    clinic_name: str = Form(...),
    clinic_type: str = Form(None),
    registration_number: str = Form(None),
    gst_number: str = Form(None),
    email: str = Form(None),
    mobile: str = Form(None),
    alternate_mobile: str = Form(None),
    address_line1: str = Form(None),
    address_line2: str = Form(None),
    city: str = Form(None),
    state: str = Form(None),
    country: str = Form(None),
    pincode: str = Form(None),
    website: str = Form(None),
    logo_url: str = Form(None),
):

    existing = await clinic_service.get_clinic_by_code(clinic_code)

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Clinic code already exists"
        )

    clinic = Clinic(
        clinic_code=clinic_code,
        clinic_name=clinic_name,
        clinic_type=clinic_type,
        registration_number=registration_number,
        gst_number=gst_number,
        email=email,
        mobile=mobile,
        alternate_mobile=alternate_mobile,
        address_line1=address_line1,
        address_line2=address_line2,
        city=city,
        state=state,
        country=country,
        pincode=pincode,
        website=website,
        logo_url=logo_url,
    )

    return await clinic_service.create_clinic(clinic)


# ================= GET ALL CLINICS =================

@router.get("/")
async def get_all_clinics():

    return await clinic_service.get_all_clinics()


# ================= GET CLINIC =================

@router.get("/{clinic_id}")
async def get_clinic(clinic_id: str):

    clinic = await clinic_service.get_clinic_by_id(clinic_id)

    if not clinic:
        raise HTTPException(
            status_code=404,
            detail="Clinic not found"
        )

    return clinic


# ================= UPDATE CLINIC =================

@router.put("/{clinic_id}")
async def update_clinic(
    clinic_id: str,
    clinic_code: str = Form(...),
    clinic_name: str = Form(...),
    clinic_type: str = Form(None),
    registration_number: str = Form(None),
    gst_number: str = Form(None),
    email: str = Form(None),
    mobile: str = Form(None),
    alternate_mobile: str = Form(None),
    address_line1: str = Form(None),
    address_line2: str = Form(None),
    city: str = Form(None),
    state: str = Form(None),
    country: str = Form(None),
    pincode: str = Form(None),
    website: str = Form(None),
    logo_url: str = Form(None),
    status: str = Form("ACTIVE"),
):

    existing = await clinic_service.get_clinic_by_id(clinic_id)

    if not existing:
        raise HTTPException(
            status_code=404,
            detail="Clinic not found"
        )

    clinic = Clinic(
        clinic_code=clinic_code,
        clinic_name=clinic_name,
        clinic_type=clinic_type,
        registration_number=registration_number,
        gst_number=gst_number,
        email=email,
        mobile=mobile,
        alternate_mobile=alternate_mobile,
        address_line1=address_line1,
        address_line2=address_line2,
        city=city,
        state=state,
        country=country,
        pincode=pincode,
        website=website,
        logo_url=logo_url,
        status=status,
    )

    await clinic_service.update_clinic(
        clinic_id,
        clinic,
    )

    return {
        "message": "Clinic updated successfully"
    }


# ================= DELETE CLINIC =================

@router.delete("/{clinic_id}")
async def delete_clinic(clinic_id: str):

    clinic = await clinic_service.get_clinic_by_id(clinic_id)

    if not clinic:
        raise HTTPException(
            status_code=404,
            detail="Clinic not found"
        )

    await clinic_service.delete_clinic(clinic_id)

    return {
        "message": "Clinic deleted successfully"
    }