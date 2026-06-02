import hashlib
import secrets

from app.domain.user_domain import User
from app.utils.query_loader import load_queries
from app.core.database import execute, query, query_all

queries = load_queries()


# ================= HASH PASSWORD =================

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


# ================= CREATE USER =================

async def create_user(user: User):

    await execute(
        queries["user"]["create_user"],
        [
            user.id,
            user.full_name,
            user.email,
            user.contact,
            hash_password(user.password),
            user.bearer_token,
            user.is_verified,
            user.google_id,
            user.is_active,
        ],
    )

    return {
        "id": user.id,
        "full_name": user.full_name,
        "email": user.email,
        "contact": user.contact,
        "is_verified": user.is_verified,
        "is_active": user.is_active,
    }


# ================= GET USER BY EMAIL =================

async def get_user_by_email(email: str):

    return await query(
        queries["user"]["get_by_email"],
        [email],
    )


# ================= GET USER BY ID =================

async def get_user_by_id(user_id: str):

    return await query(
        queries["user"]["get_by_id"],
        [user_id],
    )


# ================= GET ALL USERS =================

async def get_all_users():

    return await query_all(
        queries["user"]["get_all"]
    )


# ================= DELETE USER =================

async def delete_user(user_id: str):

    result = await execute(
        queries["user"]["delete_user"],
        [user_id],
    )

    return result is not None


# ================= VERIFY USER =================

async def verify_user(email: str):

    return await execute(
        queries["user"]["verify_user"],
        [email],
    )


# ================= LOGIN USER =================

async def login_user(email: str, password: str):

    user = await get_user_by_email(email)

    if not user:
        return None

    hashed_password = hash_password(password)

    if hashed_password != user["password_hash"]:
        return None

    if not user["is_verified"]:
        return {
            "error": "Email not verified"
        }

    if not user["is_active"]:
        return {
            "error": "User inactive"
        }

    # Generate Bearer Token
    bearer_token = secrets.token_hex(32)

    await execute(
        queries["user"]["update_token"],
        [
            bearer_token,
            user["id"],
        ],
    )

    return {
        "id": user["id"],
        "full_name": user["full_name"],
        "email": user["email"],
        "bearer_token": bearer_token,
    }