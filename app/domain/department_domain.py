import uuid
from datetime import datetime


class Department:
    def __init__(
        self,
        department_name: str,
        clinic_id: str | None = None,
        department_code: str | None = None,
        description: str | None = None,
        is_deleted: bool = False,
        status: str = "ACTIVE",
        id: str | None = None,
        created_at: datetime | None = None,
        updated_at: datetime | None = None,
    ):
        self.id = id or str(uuid.uuid4())

        self.clinic_id = clinic_id

        self.department_code = department_code
        self.department_name = department_name

        self.description = description

        self.is_deleted = is_deleted
        self.status = status

        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()