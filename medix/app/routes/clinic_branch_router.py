from fastapi import APIRouter, HTTPException, Form

from app.domain.clinic_branch_domain import ClinicBranch
from app.services import clinic_branch_service

router = APIRouter(
    prefix="/clinic-branches",
    tags=["Clinic Branches"]
)


# ================= CREATE BRANCH =================

@router.post("/", status_code=201)
async def create_branch(
    clinic_id: str = Form(...),
    branch_code: str = Form(...),
    branch_name: str = Form(...),
    email: str = Form(None),
    mobile: str = Form(None),
    address_line1: str = Form(None),
    address_line2: str = Form(None),
    city: str = Form(None),
    state: str = Form(None),
    country: str = Form(None),
    pincode: str = Form(None),
    is_main_branch: bool = Form(False),
):

    existing = await clinic_branch_service.get_branch_by_code(branch_code)

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Branch code already exists"
        )

    branch = ClinicBranch(
        clinic_id=clinic_id,
        branch_code=branch_code,
        branch_name=branch_name,
        email=email,
        mobile=mobile,
        address_line1=address_line1,
        address_line2=address_line2,
        city=city,
        state=state,
        country=country,
        pincode=pincode,
        is_main_branch=is_main_branch,
    )

    return await clinic_branch_service.create_branch(branch)


# ================= GET ALL BRANCHES =================

@router.get("/")
async def get_all_branches():

    return await clinic_branch_service.get_all_branches()


# ================= GET BRANCH =================

@router.get("/{branch_id}")
async def get_branch(branch_id: str):

    branch = await clinic_branch_service.get_branch_by_id(branch_id)

    if not branch:
        raise HTTPException(
            status_code=404,
            detail="Branch not found"
        )

    return branch


# ================= GET BRANCHES BY CLINIC =================

@router.get("/clinic/{clinic_id}")
async def get_branches_by_clinic(clinic_id: str):

    return await clinic_branch_service.get_branches_by_clinic(clinic_id)


# ================= UPDATE BRANCH =================

@router.put("/{branch_id}")
async def update_branch(
    branch_id: str,
    clinic_id: str = Form(...),
    branch_code: str = Form(...),
    branch_name: str = Form(...),
    email: str = Form(None),
    mobile: str = Form(None),
    address_line1: str = Form(None),
    address_line2: str = Form(None),
    city: str = Form(None),
    state: str = Form(None),
    country: str = Form(None),
    pincode: str = Form(None),
    is_main_branch: bool = Form(False),
    status: str = Form("ACTIVE"),
):

    existing = await clinic_branch_service.get_branch_by_id(branch_id)

    if not existing:
        raise HTTPException(
            status_code=404,
            detail="Branch not found"
        )

    branch = ClinicBranch(
        clinic_id=clinic_id,
        branch_code=branch_code,
        branch_name=branch_name,
        email=email,
        mobile=mobile,
        address_line1=address_line1,
        address_line2=address_line2,
        city=city,
        state=state,
        country=country,
        pincode=pincode,
        is_main_branch=is_main_branch,
        status=status,
    )

    await clinic_branch_service.update_branch(
        branch_id,
        branch,
    )

    return {
        "message": "Branch updated successfully"
    }


# ================= DELETE BRANCH =================

@router.delete("/{branch_id}")
async def delete_branch(branch_id: str):

    existing = await clinic_branch_service.get_branch_by_id(branch_id)

    if not existing:
        raise HTTPException(
            status_code=404,
            detail="Branch not found"
        )

    await clinic_branch_service.delete_branch(branch_id)

    return {
        "message": "Branch deleted successfully"
    }