import uuid
from datetime import datetime


class ClinicBranch:
    def __init__(
        self,
        clinic_id: str,
        branch_code: str,
        branch_name: str,
        email: str | None = None,
        mobile: str | None = None,
        address_line1: str | None = None,
        address_line2: str | None = None,
        city: str | None = None,
        state: str | None = None,
        country: str | None = None,
        pincode: str | None = None,
        is_main_branch: bool = False,
        is_deleted: bool = False,
        status: str = "ACTIVE",
        id: str | None = None,
        created_at: datetime | None = None,
        updated_at: datetime | None = None,
    ):
        self.id = id or str(uuid.uuid4())

        self.clinic_id = clinic_id

        self.branch_code = branch_code
        self.branch_name = branch_name

        self.email = email
        self.mobile = mobile

        self.address_line1 = address_line1
        self.address_line2 = address_line2

        self.city = city
        self.state = state
        self.country = country
        self.pincode = pincode

        self.is_main_branch = is_main_branch

        self.is_deleted = is_deleted
        self.status = status

        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()