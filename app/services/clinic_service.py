from app.domain.clinic_domain import Clinic
from app.utils.query_loader import load_queries
from app.core.database import execute, query, query_all

queries = load_queries()


# ================= CREATE CLINIC =================

async def create_clinic(clinic: Clinic):

    await execute(
        queries["clinic"]["create_clinic"],
        [
            clinic.id,
            clinic.clinic_code,
            clinic.clinic_name,
            clinic.clinic_type,
            clinic.registration_number,
            clinic.gst_number,
            clinic.email,
            clinic.mobile,
            clinic.alternate_mobile,
            clinic.address_line1,
            clinic.address_line2,
            clinic.city,
            clinic.state,
            clinic.country,
            clinic.pincode,
            clinic.website,
            clinic.logo_url,
            clinic.is_deleted,
            clinic.status,
        ],
    )

    return {
        "id": clinic.id,
        "clinic_code": clinic.clinic_code,
        "clinic_name": clinic.clinic_name,
    }


# ================= GET CLINIC BY ID =================

async def get_clinic_by_id(clinic_id: str):

    return await query(
        queries["clinic"]["get_by_id"],
        [clinic_id],
    )


# ================= GET CLINIC BY CODE =================

async def get_clinic_by_code(clinic_code: str):

    return await query(
        queries["clinic"]["get_by_code"],
        [clinic_code],
    )


# ================= GET ALL CLINICS =================

async def get_all_clinics():

    return await query_all(
        queries["clinic"]["get_all"]
    )


# ================= UPDATE CLINIC =================

async def update_clinic(
    clinic_id: str,
    clinic: Clinic,
):

    await execute(
        queries["clinic"]["update_clinic"],
        [
            clinic.clinic_code,
            clinic.clinic_name,
            clinic.clinic_type,
            clinic.registration_number,
            clinic.gst_number,
            clinic.email,
            clinic.mobile,
            clinic.alternate_mobile,
            clinic.address_line1,
            clinic.address_line2,
            clinic.city,
            clinic.state,
            clinic.country,
            clinic.pincode,
            clinic.website,
            clinic.logo_url,
            clinic.status,
            clinic_id,
        ],
    )

    return True


# ================= DELETE CLINIC =================

async def delete_clinic(clinic_id: str):

    await execute(
        queries["clinic"]["soft_delete_clinic"],
        [clinic_id],
    )

    return True