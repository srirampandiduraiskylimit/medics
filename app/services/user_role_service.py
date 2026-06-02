from app.domain.user_role_domain import UserRole
from app.utils.query_loader import load_queries
from app.core.database import execute, query, query_all

queries = load_queries()


# ================= ASSIGN ROLE =================

async def assign_role(user_role: UserRole):

    existing = await query(
        queries["user_role"]["get_user_role"],
        [
            user_role.user_id,
            user_role.role_id,
        ],
    )

    if existing:
        return {
            "error": "Role already assigned"
        }

    await execute(
        queries["user_role"]["create_user_role"],
        [
            user_role.id,
            user_role.user_id,
            user_role.role_id,
            user_role.assigned_by,
        ],
    )

    return {
        "id": user_role.id,
        "user_id": user_role.user_id,
        "role_id": user_role.role_id,
    }


# ================= GET USER ROLES =================

async def get_user_roles_by_user(user_id: str):

    return await query_all(
        queries["user_role"]["get_by_user"],
        [user_id],
    )


# ================= GET ROLE USERS =================

async def get_users_by_role(role_id: str):

    return await query_all(
        queries["user_role"]["get_by_role"],
        [role_id],
    )


# ================= GET ALL USER ROLES =================

async def get_all_user_roles():

    return await query_all(
        queries["user_role"]["get_all"]
    )


# ================= REMOVE USER ROLE =================

async def remove_user_role(
    user_id: str,
    role_id: str,
):

    existing = await query(
        queries["user_role"]["get_user_role"],
        [
            user_id,
            role_id,
        ],
    )

    if not existing:
        return False

    await execute(
        queries["user_role"]["delete_user_role"],
        [
            user_id,
            role_id,
        ],
    )

    return True