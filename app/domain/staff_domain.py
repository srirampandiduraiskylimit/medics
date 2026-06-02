import uuid
from datetime import datetime


class Staff:
    def __init__(
        self,
        clinic_id: str,
        staff_code: str,
        first_name: str,
        last_name: str | None = None,
        branch_id: str | None = None,
        department_id: str | None = None,
        user_id: str | None = None,
        gender: str | None = None,
        dob=None,
        mobile: str | None = None,
        email: str | None = None,
        address_line1: str | None = None,
        address_line2: str | None = None,
        city: str | None = None,
        state: str | None = None,
        country: str | None = None,
        pincode: str | None = None,
        designation: str | None = None,
        joining_date=None,
        status: str = "ACTIVE",
        is_deleted: bool = False,
        id: str | None = None,
        created_at: datetime | None = None,
        updated_at: datetime | None = None,
    ):
        self.id = id or str(uuid.uuid4())

        self.clinic_id = clinic_id
        self.branch_id = branch_id
        self.department_id = department_id
        self.user_id = user_id

        self.staff_code = staff_code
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

        self.designation = designation
        self.joining_date = joining_date

        self.status = status
        self.is_deleted = is_deleted

        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()