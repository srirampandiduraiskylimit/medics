import uuid
from datetime import datetime, date


class Patient:
    def __init__(
        self,
        clinic_id: str,
        branch_id: str | None = None,
        patient_no: str | None = None,
        first_name: str | None = None,
        last_name: str | None = None,
        gender: str | None = None,
        dob: date | None = None,
        mobile: str | None = None,
        email: str | None = None,

        address_line1: str | None = None,
        address_line2: str | None = None,
        city: str | None = None,
        state: str | None = None,
        country: str | None = None,
        pincode: str | None = None,

        allergies: str | None = None,
        chronic_disease: str | None = None,

        insurance_provider: str | None = None,
        insurance_number: str | None = None,

        height_cm: float | None = None,
        weight_kg: float | None = None,
        bmi: float | None = None,

        status: str = "ACTIVE",
        is_deleted: bool = False,

        id: str | None = None,
        created_at: datetime | None = None,
        updated_at: datetime | None = None,
    ):
        self.id = id or str(uuid.uuid4())

        self.clinic_id = clinic_id
        self.branch_id = branch_id

        self.patient_no = patient_no
        self.first_name = first_name
        self.last_name = last_name

        self.gender = gender
        self.dob = dob

        self.mobile = mobile
        self.email = email

        self.address_line1 = address_line1
        self.address_line2 = address_line2
        self.city = city
        self.state = state
        self.country = country
        self.pincode = pincode

        self.allergies = allergies
        self.chronic_disease = chronic_disease

        self.insurance_provider = insurance_provider
        self.insurance_number = insurance_number

        self.height_cm = height_cm
        self.weight_kg = weight_kg
        self.bmi = bmi

        self.status = status
        self.is_deleted = is_deleted

        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()