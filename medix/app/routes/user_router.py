from fastapi import APIRouter, HTTPException, Form

from app.domain.user_domain import User
from app.services import user_service

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


# ================= CREATE USER =================

@router.post("/", status_code=201)
async def create_user(
    full_name: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    contact: str = Form(None),
    auto_verify: bool = True,  
):

    existing = await user_service.get_user_by_email(email)

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    user = User(
        full_name=full_name,
        email=email,
        password=password,
        contact=contact,
        is_verified=auto_verify,
    )

    return await user_service.create_user(user)


# ================= LOGIN =================

@router.post("/login")
async def login(
    email: str = Form(...),
    password: str = Form(...),
):

    result = await user_service.login_user(
        email,
        password
    )

    if not result:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    if "error" in result:
        raise HTTPException(
            status_code=403,
            detail=result["error"]
        )

    return {
        "message": "Login successful",
        "data": result
    }


# ================= GET ALL USERS =================

@router.get("/")
async def get_all_users():
    return await user_service.get_all_users()


# ================= GET USER =================

@router.get("/{user_id}")
async def get_user(user_id: str):

    user = await user_service.get_user_by_id(user_id)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user


# ================= DELETE USER =================

@router.delete("/{user_id}")
async def delete_user(user_id: str):

    deleted = await user_service.delete_user(user_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {
        "message": "User deleted successfully"
    }