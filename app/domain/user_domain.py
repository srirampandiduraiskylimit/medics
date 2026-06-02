import uuid
from datetime import datetime


class User:
    def __init__(
        self,
        full_name: str,
        email: str,
        password: str,
        contact: str | None = None,
        bearer_token: str | None = None,
        is_verified: bool = False,
        google_id: str | None = None,
        is_active: bool = True,
        id: str | None = None,
        created_at: datetime | None = None,
        updated_at: datetime | None = None,
    ):
        self.id = id or str(uuid.uuid4())

        self.full_name = full_name
        self.email = email
        self.password = password
        self.contact = contact

        self.bearer_token = bearer_token
        self.is_verified = is_verified
        self.google_id = google_id
        self.is_active = is_active

        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()