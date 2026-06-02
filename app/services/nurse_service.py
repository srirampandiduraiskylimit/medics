from app.domain.nurse_domain import Nurse
from app.utils.query_loader import load_queries
from app.core.database import execute, query, query_all

queries = load_queries()


# ================= CREATE NURSE =================

async def create_nurse(nurse: Nurse):

    await execute(
        queries["nurse"]["create_nurse"],
        [
            nurse.id,
            nurse.staff_id,
            nurse.department_id,
            nurse.qualification,
            nurse.shift_type,
            nurse.is_deleted,
            nurse.status,
        ],
    )

    return {
        "id": nurse.id,
        "staff_id": nurse.staff_id,
        "shift_type": nurse.shift_type,
    }


# ================= GET BY ID =================

async def get_nurse_by_id(nurse_id: str):

    return await query(
        queries["nurse"]["get_by_id"],
        [nurse_id],
    )


# ================= GET BY STAFF =================

async def get_nurse_by_staff(staff_id: str):

    return await query(
        queries["nurse"]["get_by_staff"],
        [staff_id],
    )


# ================= GET ALL =================

async def get_all_nurses():

    return await query_all(
        queries["nurse"]["get_all"]
    )


# ================= GET BY DEPARTMENT =================

async def get_nurses_by_department(department_id: str):

    return await query_all(
        queries["nurse"]["get_by_department"],
        [department_id],
    )


# ================= UPDATE =================

async def update_nurse(nurse_id: str, nurse: Nurse):

    await execute(
        queries["nurse"]["update_nurse"],
        [
            nurse.staff_id,
            nurse.department_id,
            nurse.qualification,
            nurse.shift_type,
            nurse.status,
            nurse_id,
        ],
    )

    return True


# ================= DELETE =================

async def delete_nurse(nurse_id: str):

    await execute(
        queries["nurse"]["soft_delete"],
        [nurse_id],
    )

    return True