import io
import json
from datetime import datetime, timezone

import qrcode
from sqlalchemy.orm import Session, joinedload

from app.auth_utils import create_qr_token, generate_invite_token, hash_aadhaar, log_audit
from app.models import (
    Approval,
    GatePass,
    PassStatus,
    ScanDirection,
    ScanEvent,
    User,
    UserRole,
    Visit,
    VisitStatus,
    Visitor,
    VisitorType,
    WatchlistEntry,
)


def check_watchlist(db: Session, name: str | None, phone: str | None, aadhaar_hash: str | None) -> WatchlistEntry | None:
    entries = db.query(WatchlistEntry).filter(WatchlistEntry.is_active.is_(True)).all()
    for entry in entries:
        matches = 0
        if entry.phone and phone and entry.phone == phone:
            matches += 1
        if entry.aadhaar_hash and aadhaar_hash and entry.aadhaar_hash == aadhaar_hash:
            matches += 1
        if entry.name and name and entry.name.lower() in name.lower():
            matches += 1
        if entry.severity == "BLOCK" and matches >= 2:
            return entry
        if entry.severity == "BLOCK" and entry.aadhaar_hash and aadhaar_hash and entry.aadhaar_hash == aadhaar_hash:
            return entry
        if entry.severity == "BLOCK" and entry.phone and phone and entry.phone == phone and matches >= 1:
            return entry
    return None


def create_invitation(
    db: Session,
    host: User,
    visitor_type_id: int,
    visitor_name: str,
    visitor_phone: str,
    purpose: str,
    valid_from: datetime,
    valid_to: datetime,
    zone_codes: list[str],
    visitor_email: str | None = None,
    relation: str | None = None,
    vehicle_plate: str | None = None,
    is_overnight: bool = False,
) -> Visit:
    vtype = db.get(VisitorType, visitor_type_id)
    if not vtype:
        raise ValueError("Invalid visitor type")

    hit = check_watchlist(db, visitor_name, visitor_phone, None)
    if hit:
        raise ValueError("Visitor registration could not be completed")

    status = VisitStatus.DRAFT
    if vtype.auto_approve and not vtype.requires_warden and not is_overnight:
        status = VisitStatus.PENDING_APPROVAL

    if vtype.requires_warden or is_overnight:
        status = VisitStatus.PENDING_APPROVAL
    elif host.role == UserRole.HOST and not vtype.auto_approve:
        status = VisitStatus.PENDING_APPROVAL
    else:
        status = VisitStatus.PENDING_APPROVAL

    visit = Visit(
        host_id=host.id,
        visitor_type_id=visitor_type_id,
        visitor_name=visitor_name,
        visitor_phone=visitor_phone,
        visitor_email=visitor_email,
        purpose=purpose,
        relation=relation,
        valid_from=valid_from,
        valid_to=valid_to,
        zone_codes=",".join(zone_codes),
        invite_token=generate_invite_token(),
        vehicle_plate=vehicle_plate,
        is_overnight=is_overnight,
        status=status,
    )
    db.add(visit)
    db.flush()
    log_audit(db, "visit", "CREATE", host.id, visit.id, f"Invitation for {visitor_name}")
    db.commit()
    db.refresh(visit)
    return visit


def complete_visitor_registration(
    db: Session,
    invite_token: str,
    aadhaar: str,
    consent: bool,
    photo_url: str | None = None,
) -> Visit:
    visit = (
        db.query(Visit)
        .options(joinedload(Visit.visitor_type))
        .filter(Visit.invite_token == invite_token)
        .first()
    )
    if not visit:
        raise ValueError("Invalid invitation link")
    if not consent:
        raise ValueError("Consent is required")

    last4, a_hash = hash_aadhaar(aadhaar)
    hit = check_watchlist(db, visit.visitor_name, visit.visitor_phone, a_hash)
    if hit:
        visit.status = VisitStatus.DENIED
        log_audit(db, "visit", "BLACKLIST_HIT", None, visit.id, hit.reason)
        db.commit()
        raise ValueError("Registration could not be completed")

    visitor = visit.visitor
    if not visitor:
        visitor = Visitor(
            name=visit.visitor_name,
            phone=visit.visitor_phone,
            email=visit.visitor_email,
            aadhaar_last4=last4,
            aadhaar_hash=a_hash,
            photo_url=photo_url,
            consent_at=datetime.now(timezone.utc),
        )
        db.add(visitor)
        db.flush()
        visit.visitor_id = visitor.id
    else:
        visitor.aadhaar_last4 = last4
        visitor.aadhaar_hash = a_hash
        visitor.consent_at = datetime.now(timezone.utc)
        if photo_url:
            visitor.photo_url = photo_url

    vtype = visit.visitor_type
    if visit.status == VisitStatus.DRAFT:
        if vtype.requires_warden or visit.is_overnight:
            visit.status = VisitStatus.PENDING_APPROVAL
        elif vtype.auto_approve:
            _approve_visit_internal(db, visit, visit.host_id, "Auto-approved visitor type")
        else:
            visit.status = VisitStatus.PENDING_APPROVAL

    log_audit(db, "visit", "REGISTER", None, visit.id, visit.visitor_name)
    db.commit()
    db.refresh(visit)
    return visit


def approve_visit(db: Session, visit_id: int, approver: User, decision: str, reason: str | None = None) -> Visit:
    visit = db.get(Visit, visit_id)
    if not visit:
        raise ValueError("Visit not found")
    if visit.status not in (VisitStatus.PENDING_APPROVAL, VisitStatus.DRAFT):
        raise ValueError("Visit is not pending approval")

    db.add(
        Approval(
            visit_id=visit.id,
            approver_id=approver.id,
            decision=decision,
            reason=reason,
        )
    )

    if decision == "APPROVED":
        _approve_visit_internal(db, visit, approver.id, reason)
    else:
        visit.status = VisitStatus.REJECTED
        visit.rejection_reason = reason
        log_audit(db, "visit", "REJECT", approver.id, visit.id, reason)

    db.commit()
    db.refresh(visit)
    return visit


def _approve_visit_internal(db: Session, visit: Visit, approver_id: int, reason: str | None) -> None:
    visit.status = VisitStatus.APPROVED
    if visit.gate_pass:
        db.delete(visit.gate_pass)
        db.flush()

    qr_payload = create_qr_token(visit.id, 0, visit.valid_to)
    pass_row = GatePass(visit_id=visit.id, qr_payload="pending", status=PassStatus.VALID)
    db.add(pass_row)
    db.flush()
    qr_payload = create_qr_token(visit.id, pass_row.id, visit.valid_to)
    pass_row.qr_payload = qr_payload
    log_audit(db, "visit", "APPROVE", approver_id, visit.id, reason)


def generate_qr_image(qr_payload: str) -> bytes:
    img = qrcode.make(qr_payload)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()


def scan_pass(
    db: Session,
    qr_payload: str,
    gate_id: int,
    guard: User,
    direction: ScanDirection,
    offline: bool = False,
) -> dict:
    from app.auth_utils import decode_qr_token

    payload = decode_qr_token(qr_payload)
    if not payload:
        return {"success": False, "result": "INVALID", "message": "Invalid or expired QR code"}

    visit = (
        db.query(Visit)
        .options(joinedload(Visit.gate_pass), joinedload(Visit.visitor), joinedload(Visit.host), joinedload(Visit.visitor_type))
        .filter(Visit.id == payload["visit_id"])
        .first()
    )
    if not visit or not visit.gate_pass or visit.gate_pass.id != payload["pass_id"]:
        return {"success": False, "result": "INVALID", "message": "Pass not found"}

    now = datetime.now()
    if visit.status == VisitStatus.DENIED or visit.status == VisitStatus.REJECTED:
        result = "DENIED"
        _record_scan(db, visit, gate_id, guard, direction, result, offline)
        return {"success": False, "result": result, "message": "Visit denied", "visit": _visit_payload(visit)}

    if visit.gate_pass.status == PassStatus.SUSPENDED:
        result = "SUSPENDED"
        _record_scan(db, visit, gate_id, guard, direction, result, offline)
        return {"success": False, "result": result, "message": "Pass suspended (lockdown)", "visit": _visit_payload(visit)}

    if now < visit.valid_from or now > visit.valid_to:
        result = "EXPIRED"
        _record_scan(db, visit, gate_id, guard, direction, result, offline)
        return {"success": False, "result": result, "message": "Pass expired or not yet valid", "visit": _visit_payload(visit)}

    if direction == ScanDirection.ENTRY:
        if visit.gate_pass.status == PassStatus.IN_CAMPUS:
            result = "ALREADY_INSIDE"
            _record_scan(db, visit, gate_id, guard, direction, result, offline)
            return {"success": False, "result": result, "message": "Visitor already inside campus", "visit": _visit_payload(visit)}

        visit.status = VisitStatus.ACTIVE
        visit.gate_pass.status = PassStatus.IN_CAMPUS
        visit.gate_pass.entry_at = now
        result = "ALLOWED"
        _record_scan(db, visit, gate_id, guard, direction, result, offline)
        log_audit(db, "visit", "ENTRY", guard.id, visit.id, f"Gate {gate_id}")
        db.commit()
        return {"success": True, "result": result, "message": "Entry granted", "visit": _visit_payload(visit)}

    if direction == ScanDirection.EXIT:
        if visit.gate_pass.status != PassStatus.IN_CAMPUS:
            result = "NOT_INSIDE"
            _record_scan(db, visit, gate_id, guard, direction, result, offline)
            return {"success": False, "result": result, "message": "Visitor not marked inside", "visit": _visit_payload(visit)}

        visit.status = VisitStatus.COMPLETED
        visit.gate_pass.status = PassStatus.CLOSED
        visit.gate_pass.exit_at = now
        result = "EXIT_OK"
        _record_scan(db, visit, gate_id, guard, direction, result, offline)
        log_audit(db, "visit", "EXIT", guard.id, visit.id, f"Gate {gate_id}")
        db.commit()
        return {"success": True, "result": result, "message": "Exit recorded", "visit": _visit_payload(visit)}

    return {"success": False, "result": "ERROR", "message": "Unknown direction"}


def _record_scan(db: Session, visit: Visit, gate_id: int, guard: User, direction: ScanDirection, result: str, offline: bool) -> None:
    db.add(
        ScanEvent(
            visit_id=visit.id,
            gate_id=gate_id,
            guard_id=guard.id,
            direction=direction,
            result=result,
            offline=offline,
        )
    )
    db.commit()


def _visit_payload(visit: Visit) -> dict:
    zones = visit.zone_codes.split(",") if visit.zone_codes else []
    return {
        "id": visit.id,
        "visitor_name": visit.visitor_name,
        "visitor_phone": visit.visitor_phone,
        "host_name": visit.host.name if visit.host else "",
        "host_department": visit.host.department if visit.host else "",
        "purpose": visit.purpose,
        "status": visit.status.value,
        "visitor_type": visit.visitor_type.name if visit.visitor_type else "",
        "zones": zones,
        "valid_from": visit.valid_from.isoformat(),
        "valid_to": visit.valid_to.isoformat(),
        "aadhaar_last4": visit.visitor.aadhaar_last4 if visit.visitor else None,
        "vehicle_plate": visit.vehicle_plate,
        "photo_url": visit.visitor.photo_url if visit.visitor else None,
    }


def get_dashboard_stats(db: Session) -> dict:
    now = datetime.utcnow()
    today_start = now.replace(hour=0, minute=0, second=0, microsecond=0)

    from sqlalchemy import func as sqlfunc

    inside = db.query(Visit).join(GatePass).filter(GatePass.status == PassStatus.IN_CAMPUS).count()
    pending = db.query(Visit).filter(Visit.status == VisitStatus.PENDING_APPROVAL).count()
    entries_today = (
        db.query(ScanEvent)
        .filter(ScanEvent.direction == ScanDirection.ENTRY, ScanEvent.created_at >= today_start, ScanEvent.result == "ALLOWED")
        .count()
    )
    exits_today = (
        db.query(ScanEvent)
        .filter(ScanEvent.direction == ScanDirection.EXIT, ScanEvent.created_at >= today_start, ScanEvent.result == "EXIT_OK")
        .count()
    )
    return {
        "inside": inside,
        "pending_approvals": pending,
        "entries_today": entries_today,
        "exits_today": exits_today,
    }


def suspend_all_passes(db: Session, actor_id: int) -> int:
    passes = db.query(GatePass).filter(GatePass.status.in_([PassStatus.VALID, PassStatus.IN_CAMPUS])).all()
    count = 0
    for p in passes:
        p.status = PassStatus.SUSPENDED
        count += 1
    log_audit(db, "system", "LOCKDOWN", actor_id, None, json.dumps({"suspended": count}))
    db.commit()
    return count


def lift_lockdown(db: Session, actor_id: int) -> int:
    passes = db.query(GatePass).filter(GatePass.status == PassStatus.SUSPENDED).all()
    count = 0
    for p in passes:
        if p.entry_at and not p.exit_at:
            p.status = PassStatus.IN_CAMPUS
        else:
            p.status = PassStatus.VALID
        count += 1
    log_audit(db, "system", "LOCKDOWN_LIFT", actor_id, None, json.dumps({"restored": count}))
    db.commit()
    return count
