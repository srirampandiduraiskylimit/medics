from app.domain.staff_domain import Staff
from app.utils.query_loader import load_queries
from app.core.database import execute, query, query_all

queries = load_queries()


# ================= CREATE STAFF =================

async def create_staff(staff: Staff):

    await execute(
        queries["staff"]["create_staff"],
        [
            staff.id,
            staff.clinic_id,
            staff.branch_id,
            staff.department_id,
            staff.user_id,
            staff.staff_code,
            staff.first_name,
            staff.last_name,
            staff.gender,
            staff.dob,
            staff.mobile,
            staff.email,
            staff.address_line1,
            staff.address_line2,
            staff.city,
            staff.state,
            staff.country,
            staff.pincode,
            staff.designation,
            staff.joining_date,
            staff.is_deleted,
            staff.status,
        ],
    )

    return {
        "id": staff.id,
        "staff_code": staff.staff_code,
        "first_name": staff.first_name,
    }


# ================= GET BY ID =================

async def get_staff_by_id(staff_id: str):

    return await query(
        queries["staff"]["get_by_id"],
        [staff_id],
    )


# ================= GET BY CODE =================

async def get_staff_by_code(staff_code: str):

    return await query(
        queries["staff"]["get_by_code"],
        [staff_code],
    )


# ================= GET ALL =================

async def get_all_staff():

    return await query_all(
        queries["staff"]["get_all"]
    )


# ================= GET BY CLINIC =================

async def get_staff_by_clinic(clinic_id: str):

    return await query_all(
        queries["staff"]["get_by_clinic"],
        [clinic_id],
    )


# ================= UPDATE =================

async def update_staff(staff_id: str, staff: Staff):

    await execute(
        queries["staff"]["update_staff"],
        [
            staff.clinic_id,
            staff.branch_id,
            staff.department_id,
            staff.user_id,
            staff.staff_code,
            staff.first_name,
            staff.last_name,
            staff.gender,
            staff.dob,
            staff.mobile,
            staff.email,
            staff.address_line1,
            staff.address_line2,
            staff.city,
            staff.state,
            staff.country,
            staff.pincode,
            staff.designation,
            staff.joining_date,
            staff.status,
            staff_id,
        ],
    )

    return True


# ================= DELETE =================

async def delete_staff(staff_id: str):

    await execute(
        queries["staff"]["soft_delete"],
        [staff_id],
    )

    return True