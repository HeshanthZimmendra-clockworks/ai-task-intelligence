from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class AdminLoginRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    email: str = Field(min_length=3, max_length=255)
    password: str = Field(min_length=1, max_length=1024)


class AdminResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    email: str


class AdminTokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    admin: AdminResponse


class AccessRequestResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    email: str
    full_name: str
    is_active: bool
    approval_status: Literal["pending", "approved", "rejected"]
    created_at: datetime
    reviewed_at: datetime | None
    reviewed_by: int | None


class AccessRequestPage(BaseModel):
    items: list[AccessRequestResponse]
    total: int
    page: int
    page_size: int


class AccessDecision(BaseModel):
    model_config = ConfigDict(extra="forbid")
    approval_status: Literal["approved", "rejected"]
