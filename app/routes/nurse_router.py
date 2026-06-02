from fastapi import APIRouter, HTTPException, Form

from app.domain.nurse_domain import Nurse
from app.services import nurse_service

router = APIRouter(
    prefix="/nurses",
    tags=["Nurses"]
)


# ================= CREATE =================

@router.post("/", status_code=201)
async def create_nurse(
    staff_id: str = Form(...),
    department_id: str = Form(None),
    qualification: str = Form(None),
    shift_type: str = Form(None),
):

    nurse = Nurse(
        staff_id=staff_id,
        department_id=department_id,
        qualification=qualification,
        shift_type=shift_type,
    )

    return await nurse_service.create_nurse(nurse)


# ================= GET ALL =================

@router.get("/")
async def get_all_nurses():

    return await nurse_service.get_all_nurses()


# ================= GET BY ID =================

@router.get("/{nurse_id}")
async def get_nurse(nurse_id: str):

    nurse = await nurse_service.get_nurse_by_id(nurse_id)

    if not nurse:
        raise HTTPException(404, "Nurse not found")

    return nurse


# ================= GET BY STAFF =================

@router.get("/staff/{staff_id}")
async def get_by_staff(staff_id: str):

    return await nurse_service.get_nurse_by_staff(staff_id)


# ================= GET BY DEPARTMENT =================

@router.get("/department/{department_id}")
async def get_by_department(department_id: str):

    return await nurse_service.get_nurses_by_department(department_id)


# ================= UPDATE =================

@router.put("/{nurse_id}")
async def update_nurse(
    nurse_id: str,
    staff_id: str = Form(...),
    department_id: str = Form(None),
    qualification: str = Form(None),
    shift_type: str = Form(None),
    status: str = Form("ACTIVE"),
):

    nurse = Nurse(
        staff_id=staff_id,
        department_id=department_id,
        qualification=qualification,
        shift_type=shift_type,
        status=status,
    )

    await nurse_service.update_nurse(nurse_id, nurse)

    return {"message": "Nurse updated successfully"}


# ================= DELETE =================

@router.delete("/{nurse_id}")
async def delete_nurse(nurse_id: str):

    await nurse_service.delete_nurse(nurse_id)

    return {"message": "Nurse deleted successfully"}