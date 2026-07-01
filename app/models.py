import enum
from datetime import datetime

from sqlalchemy import (
    Boolean,
    DateTime,
    Enum,
    ForeignKey,
    Integer,
    String,
    Text,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class UserRole(str, enum.Enum):
    HOST = "HOST"
    GUARD = "GUARD"
    WARDEN = "WARDEN"
    CSO = "CSO"
    ADMIN = "ADMIN"
    PLACEMENT = "PLACEMENT"


class VisitStatus(str, enum.Enum):
    DRAFT = "DRAFT"
    PENDING_APPROVAL = "PENDING_APPROVAL"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    EXPIRED = "EXPIRED"
    CANCELLED = "CANCELLED"
    ACTIVE = "ACTIVE"
    EXITED = "EXITED"
    COMPLETED = "COMPLETED"
    NO_SHOW = "NO_SHOW"
    DENIED = "DENIED"


class PassStatus(str, enum.Enum):
    ISSUED = "ISSUED"
    VALID = "VALID"
    IN_CAMPUS = "IN_CAMPUS"
    CLOSED = "CLOSED"
    EXPIRED = "EXPIRED"
    REVOKED = "REVOKED"
    SUSPENDED = "SUSPENDED"


class ScanDirection(str, enum.Enum):
    ENTRY = "ENTRY"
    EXIT = "EXIT"


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    name: Mapped[str] = mapped_column(String(255))
    role: Mapped[UserRole] = mapped_column(Enum(UserRole))
    department: Mapped[str | None] = mapped_column(String(255), nullable=True)
    hostel: Mapped[str | None] = mapped_column(String(100), nullable=True)
    phone: Mapped[str | None] = mapped_column(String(20), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    hosted_visits: Mapped[list["Visit"]] = relationship(back_populates="host", foreign_keys="Visit.host_id")


class Zone(Base):
    __tablename__ = "zones"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    code: Mapped[str] = mapped_column(String(50), unique=True)
    name: Mapped[str] = mapped_column(String(255))
    description: Mapped[str | None] = mapped_column(Text, nullable=True)


class Gate(Base):
    __tablename__ = "gates"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    code: Mapped[str] = mapped_column(String(50), unique=True)
    name: Mapped[str] = mapped_column(String(255))
    gate_type: Mapped[str] = mapped_column(String(50), default="PEDESTRIAN")
    zone_id: Mapped[int] = mapped_column(ForeignKey("zones.id"))
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    zone: Mapped["Zone"] = relationship()


class VisitorType(Base):
    __tablename__ = "visitor_types"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    code: Mapped[str] = mapped_column(String(50), unique=True)
    name: Mapped[str] = mapped_column(String(255))
    requires_warden: Mapped[bool] = mapped_column(Boolean, default=False)
    auto_approve: Mapped[bool] = mapped_column(Boolean, default=False)
    default_duration_hours: Mapped[int] = mapped_column(Integer, default=4)
    allowed_zone_codes: Mapped[str] = mapped_column(Text, default="")


class Visitor(Base):
    __tablename__ = "visitors"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(255))
    phone: Mapped[str] = mapped_column(String(20), index=True)
    email: Mapped[str | None] = mapped_column(String(255), nullable=True)
    aadhaar_last4: Mapped[str | None] = mapped_column(String(4), nullable=True)
    aadhaar_hash: Mapped[str | None] = mapped_column(String(64), nullable=True, index=True)
    photo_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    consent_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    visits: Mapped[list["Visit"]] = relationship(back_populates="visitor")


class Visit(Base):
    __tablename__ = "visits"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    visitor_id: Mapped[int | None] = mapped_column(ForeignKey("visitors.id"), nullable=True)
    host_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    visitor_type_id: Mapped[int] = mapped_column(ForeignKey("visitor_types.id"))
    purpose: Mapped[str] = mapped_column(Text)
    status: Mapped[VisitStatus] = mapped_column(Enum(VisitStatus), default=VisitStatus.DRAFT)
    visitor_name: Mapped[str] = mapped_column(String(255))
    visitor_phone: Mapped[str] = mapped_column(String(20))
    visitor_email: Mapped[str | None] = mapped_column(String(255), nullable=True)
    relation: Mapped[str | None] = mapped_column(String(100), nullable=True)
    valid_from: Mapped[datetime] = mapped_column(DateTime)
    valid_to: Mapped[datetime] = mapped_column(DateTime)
    zone_codes: Mapped[str] = mapped_column(Text)
    invite_token: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    vehicle_plate: Mapped[str | None] = mapped_column(String(20), nullable=True)
    is_overnight: Mapped[bool] = mapped_column(Boolean, default=False)
    rejection_reason: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), onupdate=func.now())

    visitor: Mapped["Visitor | None"] = relationship(back_populates="visits")
    host: Mapped["User"] = relationship(back_populates="hosted_visits", foreign_keys=[host_id])
    visitor_type: Mapped["VisitorType"] = relationship()
    gate_pass: Mapped["GatePass | None"] = relationship(back_populates="visit", uselist=False)
    approvals: Mapped[list["Approval"]] = relationship(back_populates="visit")
    scan_events: Mapped[list["ScanEvent"]] = relationship(back_populates="visit")


class GatePass(Base):
    __tablename__ = "gate_passes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    visit_id: Mapped[int] = mapped_column(ForeignKey("visits.id"), unique=True)
    qr_payload: Mapped[str] = mapped_column(Text)
    status: Mapped[PassStatus] = mapped_column(Enum(PassStatus), default=PassStatus.ISSUED)
    issued_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    entry_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    exit_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    visit: Mapped["Visit"] = relationship(back_populates="gate_pass")


class Approval(Base):
    __tablename__ = "approvals"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    visit_id: Mapped[int] = mapped_column(ForeignKey("visits.id"))
    approver_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    decision: Mapped[str] = mapped_column(String(20))
    reason: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    visit: Mapped["Visit"] = relationship(back_populates="approvals")
    approver: Mapped["User"] = relationship()


class ScanEvent(Base):
    __tablename__ = "scan_events"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    visit_id: Mapped[int] = mapped_column(ForeignKey("visits.id"))
    gate_id: Mapped[int] = mapped_column(ForeignKey("gates.id"))
    guard_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    direction: Mapped[ScanDirection] = mapped_column(Enum(ScanDirection))
    result: Mapped[str] = mapped_column(String(20))
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    offline: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    visit: Mapped["Visit"] = relationship(back_populates="scan_events")
    gate: Mapped["Gate"] = relationship()
    guard: Mapped["User"] = relationship()


class WatchlistEntry(Base):
    __tablename__ = "watchlist_entries"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    phone: Mapped[str | None] = mapped_column(String(20), nullable=True, index=True)
    aadhaar_hash: Mapped[str | None] = mapped_column(String(64), nullable=True, index=True)
    severity: Mapped[str] = mapped_column(String(20), default="BLOCK")
    reason: Mapped[str] = mapped_column(Text)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    entity: Mapped[str] = mapped_column(String(50))
    entity_id: Mapped[int | None] = mapped_column(Integer, nullable=True)
    action: Mapped[str] = mapped_column(String(50))
    actor_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"), nullable=True)
    details: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())


class EmergencyLog(Base):
    __tablename__ = "emergency_logs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    emergency_type: Mapped[str] = mapped_column(String(50))
    gate_id: Mapped[int | None] = mapped_column(ForeignKey("gates.id"), nullable=True)
    guard_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    vehicle_number: Mapped[str | None] = mapped_column(String(20), nullable=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    gate: Mapped["Gate | None"] = relationship()
    guard: Mapped["User"] = relationship()


class OverrideRequest(Base):
    __tablename__ = "override_requests"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    visit_id: Mapped[int] = mapped_column(ForeignKey("visits.id"))
    guard_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    reason: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(20), default="PENDING")
    cso_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"), nullable=True)
    cso_notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    resolved_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    visit: Mapped["Visit"] = relationship()
    guard: Mapped["User"] = relationship(foreign_keys=[guard_id])
    cso: Mapped["User | None"] = relationship(foreign_keys=[cso_id])
