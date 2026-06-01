from app.domain.doctor_domain import Doctor
from app.utils.query_loader import load_queries
from app.core.database import execute, query, query_all

queries = load_queries()


# ================= CREATE DOCTOR =================

async def create_doctor(doctor: Doctor):

    await execute(
        queries["doctor"]["create_doctor"],
        [
            doctor.id,
            doctor.staff_id,
            doctor.department_id,
            doctor.doctor_registration_no,
            doctor.qualification,
            doctor.specialization,
            doctor.consultation_fee,
            doctor.experience_years,
            doctor.available_from,
            doctor.available_to,
            doctor.signature_url,
            doctor.is_deleted,
            doctor.status,
        ],
    )

    return {
        "id": doctor.id,
        "staff_id": doctor.staff_id,
        "specialization": doctor.specialization,
    }


# ================= GET BY ID =================

async def get_doctor_by_id(doctor_id: str):

    return await query(
        queries["doctor"]["get_by_id"],
        [doctor_id],
    )


# ================= GET BY STAFF =================

async def get_doctor_by_staff(staff_id: str):

    return await query(
        queries["doctor"]["get_by_staff"],
        [staff_id],
    )


# ================= GET ALL =================

async def get_all_doctors():

    return await query_all(
        queries["doctor"]["get_all"]
    )


# ================= GET BY DEPARTMENT =================

async def get_doctors_by_department(department_id: str):

    return await query_all(
        queries["doctor"]["get_by_department"],
        [department_id],
    )


# ================= UPDATE =================

async def update_doctor(doctor_id: str, doctor: Doctor):

    await execute(
        queries["doctor"]["update_doctor"],
        [
            doctor.staff_id,
            doctor.department_id,
            doctor.doctor_registration_no,
            doctor.qualification,
            doctor.specialization,
            doctor.consultation_fee,
            doctor.experience_years,
            doctor.available_from,
            doctor.available_to,
            doctor.signature_url,
            doctor.status,
            doctor_id,
        ],
    )

    return True


# ================= DELETE =================

async def delete_doctor(doctor_id: str):

    await execute(
        queries["doctor"]["soft_delete"],
        [doctor_id],
    )

    return True