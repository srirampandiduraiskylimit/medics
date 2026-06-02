import uuid
from datetime import datetime


class Clinic:
    def __init__(
        self,
        clinic_code: str,
        clinic_name: str,
        clinic_type: str | None = None,
        registration_number: str | None = None,
        gst_number: str | None = None,
        email: str | None = None,
        mobile: str | None = None,
        alternate_mobile: str | None = None,
        address_line1: str | None = None,
        address_line2: str | None = None,
        city: str | None = None,
        state: str | None = None,
        country: str | None = None,
        pincode: str | None = None,
        website: str | None = None,
        logo_url: str | None = None,
        status: str = "ACTIVE",
        is_deleted: bool = False,
        id: str | None = None,
        created_at: datetime | None = None,
        updated_at: datetime | None = None,
    ):
        self.id = id or str(uuid.uuid4())

        self.clinic_code = clinic_code
        self.clinic_name = clinic_name
        self.clinic_type = clinic_type
        self.registration_number = registration_number
        self.gst_number = gst_number

        self.email = email
        self.mobile = mobile
        self.alternate_mobile = alternate_mobile

        self.address_line1 = address_line1
        self.address_line2 = address_line2

        self.city = city
        self.state = state
        self.country = country
        self.pincode = pincode

        self.website = website
        self.logo_url = logo_url

        self.status = status
        self.is_deleted = is_deleted

        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()