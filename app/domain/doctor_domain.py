import uuid
from datetime import datetime, time


class Doctor:
    def __init__(
        self,
        staff_id: str,
        department_id: str | None = None,
        doctor_registration_no: str | None = None,
        qualification: str | None = None,
        specialization: str | None = None,
        consultation_fee: float | None = None,
        experience_years: int | None = None,
        available_from: time | None = None,
        available_to: time | None = None,
        signature_url: str | None = None,
        status: str = "ACTIVE",
        is_deleted: bool = False,
        id: str | None = None,
        created_at: datetime | None = None,
        updated_at: datetime | None = None,
    ):
        self.id = id or str(uuid.uuid4())

        self.staff_id = staff_id
        self.department_id = department_id

        self.doctor_registration_no = doctor_registration_no
        self.qualification = qualification
        self.specialization = specialization

        self.consultation_fee = consultation_fee
        self.experience_years = experience_years

        self.available_from = available_from
        self.available_to = available_to

        self.signature_url = signature_url

        self.status = status
        self.is_deleted = is_deleted

        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()