from app.domain.patient_domain import Patient
from app.utils.query_loader import load_queries
from app.core.database import execute, query, query_all

queries = load_queries()


# ================= CREATE =================

async def create_patient(patient: Patient):

    await execute(
        queries["patient"]["create_patient"],
        [
            patient.id,
            patient.clinic_id,
            patient.branch_id,
            patient.patient_no,
            patient.first_name,
            patient.last_name,
            patient.gender,
            patient.dob,
            patient.mobile,
            patient.email,
            patient.address_line1,
            patient.address_line2,
            patient.city,
            patient.state,
            patient.country,
            patient.pincode,
            patient.allergies,
            patient.chronic_disease,
            patient.insurance_provider,
            patient.insurance_number,
            patient.height_cm,
            patient.weight_kg,
            patient.bmi,
            patient.is_deleted,
            patient.status,
        ],
    )

    return {
        "id": patient.id,
        "patient_no": patient.patient_no,
        "first_name": patient.first_name,
    }


# ================= GET BY ID =================

async def get_patient_by_id(patient_id: str):

    return await query(
        queries["patient"]["get_by_id"],
        [patient_id],
    )


# ================= GET ALL =================

async def get_all_patients():

    return await query_all(
        queries["patient"]["get_all"]
    )


# ================= GET BY CLINIC =================

async def get_patients_by_clinic(clinic_id: str):

    return await query_all(
        queries["patient"]["get_by_clinic"],
        [clinic_id],
    )


# ================= GET BY MOBILE =================

async def get_patient_by_mobile(mobile: str):

    return await query(
        queries["patient"]["get_by_mobile"],
        [mobile],
    )


# ================= UPDATE =================

async def update_patient(patient_id: str, patient: Patient):

    await execute(
        queries["patient"]["update_patient"],
        [
            patient.clinic_id,
            patient.branch_id,
            patient.patient_no,
            patient.first_name,
            patient.last_name,
            patient.gender,
            patient.dob,
            patient.mobile,
            patient.email,
            patient.address_line1,
            patient.address_line2,
            patient.city,
            patient.state,
            patient.country,
            patient.pincode,
            patient.allergies,
            patient.chronic_disease,
            patient.insurance_provider,
            patient.insurance_number,
            patient.height_cm,
            patient.weight_kg,
            patient.bmi,
            patient.status,
            patient_id,
        ],
    )

    return True


# ================= DELETE =================

async def delete_patient(patient_id: str):

    await execute(
        queries["patient"]["soft_delete"],
        [patient_id],
    )

    return True