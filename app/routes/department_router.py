from fastapi import APIRouter, HTTPException, Form

from app.domain.department_domain import Department
from app.services import department_service

router = APIRouter(
    prefix="/departments",
    tags=["Departments"]
)


# ================= CREATE DEPARTMENT =================

@router.post("/", status_code=201)
async def create_department(
    clinic_id: str = Form(None),
    department_code: str = Form(None),
    department_name: str = Form(...),
    description: str = Form(None),
):

    if department_code:
        existing = await department_service.get_department_by_code(
            department_code
        )

        if existing:
            raise HTTPException(
                status_code=400,
                detail="Department code already exists"
            )

    department = Department(
        clinic_id=clinic_id,
        department_code=department_code,
        department_name=department_name,
        description=description,
    )

    return await department_service.create_department(department)


# ================= GET ALL DEPARTMENTS =================

@router.get("/")
async def get_all_departments():

    return await department_service.get_all_departments()


# ================= GET DEPARTMENT =================

@router.get("/{department_id}")
async def get_department(department_id: str):

    department = await department_service.get_department_by_id(
        department_id
    )

    if not department:
        raise HTTPException(
            status_code=404,
            detail="Department not found"
        )

    return department


# ================= GET DEPARTMENTS BY CLINIC =================

@router.get("/clinic/{clinic_id}")
async def get_departments_by_clinic(clinic_id: str):

    return await department_service.get_departments_by_clinic(
        clinic_id
    )


# ================= UPDATE DEPARTMENT =================

@router.put("/{department_id}")
async def update_department(
    department_id: str,
    clinic_id: str = Form(None),
    department_code: str = Form(None),
    department_name: str = Form(...),
    description: str = Form(None),
    status: str = Form("ACTIVE"),
):

    existing = await department_service.get_department_by_id(
        department_id
    )

    if not existing:
        raise HTTPException(
            status_code=404,
            detail="Department not found"
        )

    department = Department(
        clinic_id=clinic_id,
        department_code=department_code,
        department_name=department_name,
        description=description,
        status=status,
    )

    await department_service.update_department(
        department_id,
        department,
    )

    return {
        "message": "Department updated successfully"
    }


# ================= DELETE DEPARTMENT =================

@router.delete("/{department_id}")
async def delete_department(department_id: str):

    existing = await department_service.get_department_by_id(
        department_id
    )

    if not existing:
        raise HTTPException(
            status_code=404,
            detail="Department not found"
        )

    await department_service.delete_department(department_id)

    return {
        "message": "Department deleted successfully"
    }