
from pydantic import BaseModel, ConfigDict, Field
from typing import Literal


class GoogleLoginRequest(BaseModel):

    model_config = ConfigDict(extra="forbid")
    credential: str = Field(min_length=1, max_length=16384)


class UserResponse(BaseModel):

    id: int
    email: str
    full_name: str
    profile_picture: str | None
    is_active: bool
    approval_status: Literal["pending", "approved", "rejected"]

    model_config = ConfigDict(from_attributes=True)


class TokenResponse(BaseModel):

    access_token: str
    token_type: str = "bearer"
    user: UserResponse
