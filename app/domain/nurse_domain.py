import uuid
from datetime import datetime


class Nurse:
    def __init__(
        self,
        staff_id: str,
        department_id: str | None = None,
        qualification: str | None = None,
        shift_type: str | None = None,
        status: str = "ACTIVE",
        is_deleted: bool = False,
        id: str | None = None,
        created_at: datetime | None = None,
        updated_at: datetime | None = None,
    ):
        self.id = id or str(uuid.uuid4())

        self.staff_id = staff_id
        self.department_id = department_id

        self.qualification = qualification
        self.shift_type = shift_type

        self.status = status
        self.is_deleted = is_deleted

        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()