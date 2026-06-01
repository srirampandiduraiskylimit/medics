from app.domain.department_domain import Department
from app.utils.query_loader import load_queries
from app.core.database import execute, query, query_all

queries = load_queries()


# ================= CREATE DEPARTMENT =================

async def create_department(department: Department):

    await execute(
        queries["department"]["create_department"],
        [
            department.id,
            department.clinic_id,
            department.department_code,
            department.department_name,
            department.description,
            department.is_deleted,
            department.status,
        ],
    )

    return {
        "id": department.id,
        "department_code": department.department_code,
        "department_name": department.department_name,
    }


# ================= GET DEPARTMENT BY ID =================

async def get_department_by_id(department_id: str):

    return await query(
        queries["department"]["get_by_id"],
        [department_id],
    )


# ================= GET DEPARTMENT BY CODE =================

async def get_department_by_code(department_code: str):

    return await query(
        queries["department"]["get_by_code"],
        [department_code],
    )


# ================= GET ALL DEPARTMENTS =================

async def get_all_departments():

    return await query_all(
        queries["department"]["get_all"]
    )


# ================= GET DEPARTMENTS BY CLINIC =================

async def get_departments_by_clinic(clinic_id: str):

    return await query_all(
        queries["department"]["get_by_clinic"],
        [clinic_id],
    )


# ================= UPDATE DEPARTMENT =================

async def update_department(
    department_id: str,
    department: Department,
):

    await execute(
        queries["department"]["update_department"],
        [
            department.clinic_id,
            department.department_code,
            department.department_name,
            department.description,
            department.status,
            department_id,
        ],
    )

    return True


# ================= DELETE DEPARTMENT =================

async def delete_department(department_id: str):

    await execute(
        queries["department"]["soft_delete_department"],
        [department_id],
    )

    return True