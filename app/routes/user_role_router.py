from fastapi import APIRouter, HTTPException, Form

from app.domain.user_role_domain import UserRole
from app.services import user_role_service

router = APIRouter(
    prefix="/user-roles",
    tags=["User Roles"]
)


# ================= ASSIGN ROLE =================

@router.post("/", status_code=201)
async def assign_role(
    user_id: str = Form(...),
    role_id: str = Form(...),
    assigned_by: str = Form(None),
):

    user_role = UserRole(
        user_id=user_id,
        role_id=role_id,
        assigned_by=assigned_by,
    )

    result = await user_role_service.assign_role(user_role)

    if "error" in result:
        raise HTTPException(
            status_code=400,
            detail=result["error"]
        )

    return {
        "message": "Role assigned successfully",
        "data": result,
    }


# ================= GET USER ROLES =================

@router.get("/user/{user_id}")
async def get_user_roles(user_id: str):

    return await user_role_service.get_user_roles_by_user(user_id)


# ================= GET ROLE USERS =================

@router.get("/role/{role_id}")
async def get_role_users(role_id: str):

    return await user_role_service.get_users_by_role(role_id)


# ================= GET ALL USER ROLES =================

@router.get("/")
async def get_all_user_roles():

    return await user_role_service.get_all_user_roles()


# ================= REMOVE USER ROLE =================

@router.delete("/")
async def remove_user_role(
    user_id: str,
    role_id: str,
):

    deleted = await user_role_service.remove_user_role(
        user_id,
        role_id,
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="User role not found"
        )

    return {
        "message": "User role removed successfully"
    }