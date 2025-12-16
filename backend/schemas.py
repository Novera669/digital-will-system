from pydantic import BaseModel
from typing import Optional

# ---------- USERS ----------
class UserBase(BaseModel):
    name: str
    email: Optional[str] = None
    role: Optional[str] = "owner"  # default role

class UserCreate(UserBase):
    pass

class User(UserBase):
    id: int

    class Config:
        orm_mode = True  # or from_attributes = True for Pydantic v2

# ---------- ASSETS ----------
class AssetBase(BaseModel):
    title: str
    description: Optional[str] = None

class AssetCreate(AssetBase):
    owner_id: int
    beneficiary_id: Optional[int] = None  # optional beneficiary

class Asset(AssetBase):
    id: int
    owner_id: int
    beneficiary_id: Optional[int] = None

    class Config:
        orm_mode = True  # or from_attributes = True for Pydantic v2
