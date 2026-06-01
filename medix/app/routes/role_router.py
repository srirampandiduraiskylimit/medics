from fastapi import APIRouter, HTTPException, Form

from app.domain.role_domain import Role
from app.services import role_service

router = APIRouter(
    prefix="/roles",
    tags=["Roles"]
)


# ================= CREATE ROLE =================

@router.post("/", status_code=201)
async def create_role(
    name: str = Form(...),
    description: str = Form(None),
):

    existing = await role_service.get_role_by_name(name)

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Role already exists"
        )

    role = Role(
        name=name,
        description=description,
    )

    return await role_service.create_role(role)


# ================= GET ALL ROLES =================

@router.get("/")
async def get_all_roles():

    return await role_service.get_all_roles()


# ================= GET ROLE =================

@router.get("/{role_id}")
async def get_role(role_id: str):

    role = await role_service.get_role_by_id(role_id)

    if not role:
        raise HTTPException(
            status_code=404,
            detail="Role not found"
        )

    return role


# ================= UPDATE ROLE =================

@router.put("/{role_id}")
async def update_role(
    role_id: str,
    name: str = Form(...),
    description: str = Form(None),
    is_active: bool = Form(True),
):

    role = await role_service.get_role_by_id(role_id)

    if not role:
        raise HTTPException(
            status_code=404,
            detail="Role not found"
        )

    await role_service.update_role(
        role_id,
        name,
        description,
        is_active,
    )

    return {
        "message": "Role updated successfully"
    }


# ================= DELETE ROLE =================

@router.delete("/{role_id}")
async def delete_role(role_id: str):

    role = await role_service.get_role_by_id(role_id)

    if not role:
        raise HTTPException(
            status_code=404,
            detail="Role not found"
        )

    await role_service.delete_role(role_id)

    return {
        "message": "Role deleted successfully"
    }