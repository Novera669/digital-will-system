from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

# ---------- USER ----------
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True)
    role = Column(String, default="owner")  # role: owner or beneficiary

    # Relationships
    assets_owned = relationship(
        "Asset",
        back_populates="owner",
        cascade="all, delete",
        passive_deletes=True,
        foreign_keys='Asset.owner_id'
    )
    assets_beneficiary = relationship(
        "Asset",
        back_populates="beneficiary",
        cascade="all, delete",
        passive_deletes=True,
        foreign_keys='Asset.beneficiary_id'
    )

# ---------- ASSET ----------
class Asset(Base):
    __tablename__ = "assets"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    owner_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    beneficiary_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)

    # Relationships
    owner = relationship("User", back_populates="assets_owned", foreign_keys=[owner_id])
    beneficiary = relationship("User", back_populates="assets_beneficiary", foreign_keys=[beneficiary_id])
