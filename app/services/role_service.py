from app.domain.role_domain import Role
from app.utils.query_loader import load_queries
from app.core.database import execute, query, query_all

queries = load_queries()


# ================= CREATE ROLE =================

async def create_role(role: Role):

    await execute(
        queries["role"]["create_role"],
        [
            role.id,
            role.name,
            role.description,
            role.is_active,
            role.is_deleted,
        ],
    )

    return {
        "id": role.id,
        "name": role.name,
        "description": role.description,
        "is_active": role.is_active,
    }


# ================= GET ROLE BY NAME =================

async def get_role_by_name(name: str):

    return await query(
        queries["role"]["get_by_name"],
        [name],
    )


# ================= GET ROLE BY ID =================

async def get_role_by_id(role_id: str):

    return await query(
        queries["role"]["get_by_id"],
        [role_id],
    )


# ================= GET ALL ROLES =================

async def get_all_roles():

    return await query_all(
        queries["role"]["get_all"]
    )


# ================= UPDATE ROLE =================

async def update_role(
    role_id: str,
    name: str,
    description: str,
    is_active: bool,
):

    await execute(
        queries["role"]["update_role"],
        [
            name,
            description,
            is_active,
            role_id,
        ],
    )

    return True


# ================= SOFT DELETE ROLE =================

async def delete_role(role_id: str):

    await execute(
        queries["role"]["soft_delete_role"],
        [role_id],
    )

    return True