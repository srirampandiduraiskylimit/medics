from fastapi import APIRouter, HTTPException, Form

from app.domain.staff_domain import Staff
from app.services import staff_service

router = APIRouter(
    prefix="/staff",
    tags=["Staff"]
)


# ================= CREATE =================

@router.post("/", status_code=201)
async def create_staff(
    clinic_id: str = Form(...),
    staff_code: str = Form(...),
    first_name: str = Form(...),
    branch_id: str = Form(None),
    department_id: str = Form(None),
    user_id: str = Form(None),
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
    designation: str = Form(None),
    joining_date: str = Form(None),
):

    existing = await staff_service.get_staff_by_code(staff_code)

    if existing:
        raise HTTPException(400, "Staff code already exists")

    staff = Staff(
        clinic_id=clinic_id,
        staff_code=staff_code,
        first_name=first_name,
        branch_id=branch_id,
        department_id=department_id,
        user_id=user_id,
        last_name=last_name,
        gender=gender,
        dob=dob,
        mobile=mobile,
        email=email,
        address_line1=address_line1,
        address_line2=address_line2,
        city=city,
        state=state,
        country=country,
        pincode=pincode,
        designation=designation,
        joining_date=joining_date,
    )

    return await staff_service.create_staff(staff)


# ================= GET ALL =================

@router.get("/")
async def get_all_staff():

    return await staff_service.get_all_staff()


# ================= GET BY ID =================

@router.get("/{staff_id}")
async def get_staff(staff_id: str):

    staff = await staff_service.get_staff_by_id(staff_id)

    if not staff:
        raise HTTPException(404, "Staff not found")

    return staff


# ================= GET BY CLINIC =================

@router.get("/clinic/{clinic_id}")
async def get_by_clinic(clinic_id: str):

    return await staff_service.get_staff_by_clinic(clinic_id)


# ================= UPDATE =================

@router.put("/{staff_id}")
async def update_staff(
    staff_id: str,
    clinic_id: str = Form(...),
    staff_code: str = Form(...),
    first_name: str = Form(...),
    branch_id: str = Form(None),
    department_id: str = Form(None),
    user_id: str = Form(None),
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
    designation: str = Form(None),
    joining_date: str = Form(None),
    status: str = Form("ACTIVE"),
):

    existing = await staff_service.get_staff_by_id(staff_id)

    if not existing:
        raise HTTPException(404, "Staff not found")

    staff = Staff(
        clinic_id=clinic_id,
        staff_code=staff_code,
        first_name=first_name,
        branch_id=branch_id,
        department_id=department_id,
        user_id=user_id,
        last_name=last_name,
        gender=gender,
        dob=dob,
        mobile=mobile,
        email=email,
        address_line1=address_line1,
        address_line2=address_line2,
        city=city,
        state=state,
        country=country,
        pincode=pincode,
        designation=designation,
        joining_date=joining_date,
        status=status,
    )

    await staff_service.update_staff(staff_id, staff)

    return {"message": "Staff updated successfully"}


# ================= DELETE =================

@router.delete("/{staff_id}")
async def delete_staff(staff_id: str):

    existing = await staff_service.get_staff_by_id(staff_id)

    if not existing:
        raise HTTPException(404, "Staff not found")

    await staff_service.delete_staff(staff_id)

    return {"message": "Staff deleted successfully"}