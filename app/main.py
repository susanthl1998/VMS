from datetime import datetime, timedelta
from pathlib import Path

from fastapi import Cookie, Depends, FastAPI, Form, HTTPException, Request, Response
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session, joinedload

from app.auth_utils import (
    create_session_token,
    get_user_from_token,
    log_audit,
    require_roles,
    verify_password,
)
from app.database import get_db
from app.models import (
    AuditLog,
    EmergencyLog,
    Gate,
    GatePass,
    OverrideRequest,
    PassStatus,
    ScanDirection,
    ScanEvent,
    User,
    UserRole,
    Visit,
    VisitStatus,
    VisitorType,
    WatchlistEntry,
    Zone,
)
from app.services import (
    approve_visit,
    check_watchlist,
    complete_visitor_registration,
    create_invitation,
    generate_qr_image,
    get_dashboard_stats,
    lift_lockdown,
    scan_pass,
    suspend_all_passes,
)

BASE_DIR = Path(__file__).resolve().parent.parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

app = FastAPI(title="IIM Lucknow VMS", version="1.0.0")
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")


def current_user(session_token: str | None = Cookie(default=None), db: Session = Depends(get_db)) -> User | None:
    return get_user_from_token(db, session_token)


def require_user(user: User | None = Depends(current_user)) -> User:
    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    return user


@app.get("/", response_class=HTMLResponse)
async def landing(request: Request, user: User | None = Depends(current_user)):
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "user": user},
    )


@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request, "error": None})


@app.post("/login")
async def login(
    request: Request,
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(User.email == email).first()
    if not user or not verify_password(password, user.password_hash):
        return templates.TemplateResponse(
            "login.html",
            {"request": request, "error": "Invalid email or password"},
            status_code=401,
        )
    token = create_session_token(user.id, user.role.value)
    redirect = _role_home(user.role)
    resp = RedirectResponse(url=redirect, status_code=303)
    resp.set_cookie("session_token", token, httponly=True, max_age=43200, samesite="lax")
    log_audit(db, "user", "LOGIN", user.id, user.id)
    db.commit()
    return resp


def _role_home(role: UserRole) -> str:
    return {
        UserRole.GUARD: "/guard",
        UserRole.WARDEN: "/warden",
        UserRole.CSO: "/admin",
        UserRole.ADMIN: "/admin",
        UserRole.PLACEMENT: "/host",
        UserRole.HOST: "/host",
    }.get(role, "/host")


@app.get("/logout")
async def logout(response: Response):
    resp = RedirectResponse(url="/", status_code=303)
    resp.delete_cookie("session_token")
    return resp


# ─── HOST ────────────────────────────────────────────────────────────────────

@app.get("/host", response_class=HTMLResponse)
async def host_dashboard(request: Request, user: User = Depends(require_user), db: Session = Depends(get_db)):
    if user.role not in (UserRole.HOST, UserRole.PLACEMENT):
        return RedirectResponse("/login")
    visits = (
        db.query(Visit)
        .options(joinedload(Visit.visitor_type), joinedload(Visit.gate_pass))
        .filter(Visit.host_id == user.id)
        .order_by(Visit.created_at.desc())
        .limit(50)
        .all()
    )
    visitor_types = db.query(VisitorType).all()
    zones = db.query(Zone).all()
    pending = [v for v in visits if v.status == VisitStatus.PENDING_APPROVAL]
    return templates.TemplateResponse(
        "host/dashboard.html",
        {"request": request, "user": user, "visits": visits, "visitor_types": visitor_types, "zones": zones, "pending_count": len(pending)},
    )


@app.post("/host/invite")
async def host_invite(
    request: Request,
    user: User = Depends(require_user),
    db: Session = Depends(get_db),
    visitor_type_id: int = Form(...),
    visitor_name: str = Form(...),
    visitor_phone: str = Form(...),
    purpose: str = Form(...),
    visit_date: str = Form(...),
    start_time: str = Form("09:00"),
    end_time: str = Form("17:00"),
    zone_codes: list[str] = Form(...),
    visitor_email: str = Form(""),
    relation: str = Form(""),
    vehicle_plate: str = Form(""),
    is_overnight: bool = Form(False),
):
    valid_from = datetime.fromisoformat(f"{visit_date}T{start_time}")
    valid_to = datetime.fromisoformat(f"{visit_date}T{end_time}")
    if is_overnight:
        valid_to = valid_from + timedelta(hours=24)
    try:
        visit = create_invitation(
            db, user, visitor_type_id, visitor_name, visitor_phone, purpose,
            valid_from, valid_to, zone_codes,
            visitor_email or None, relation or None, vehicle_plate or None, is_overnight,
        )
    except ValueError as e:
        visitor_types = db.query(VisitorType).all()
        zones = db.query(Zone).all()
        return templates.TemplateResponse(
            "host/dashboard.html",
            {"request": request, "user": user, "visits": [], "visitor_types": visitor_types, "zones": zones, "pending_count": 0, "error": str(e)},
            status_code=400,
        )
    return RedirectResponse(f"/host?created={visit.invite_token}", status_code=303)


@app.post("/host/approve/{visit_id}")
async def host_approve(visit_id: int, decision: str = Form(...), reason: str = Form(""), user: User = Depends(require_user), db: Session = Depends(get_db)):
    visit = db.get(Visit, visit_id)
    if not visit:
        raise HTTPException(404)
    if user.role == UserRole.HOST and visit.host_id != user.id:
        raise HTTPException(403)
    approve_visit(db, visit_id, user, decision, reason or None)
    return RedirectResponse("/host", status_code=303)


# ─── VISITOR REGISTRATION ────────────────────────────────────────────────────

@app.get("/register/{token}", response_class=HTMLResponse)
async def visitor_register_page(token: str, request: Request, db: Session = Depends(get_db)):
    visit = db.query(Visit).options(joinedload(Visit.host), joinedload(Visit.visitor_type)).filter(Visit.invite_token == token).first()
    if not visit:
        raise HTTPException(404, "Invitation not found")
    return templates.TemplateResponse("visitor/register.html", {"request": request, "visit": visit, "error": None})


@app.post("/register/{token}")
async def visitor_register_submit(
    token: str,
    request: Request,
    aadhaar: str = Form(...),
    consent: bool = Form(False),
    db: Session = Depends(get_db),
):
    visit = db.query(Visit).options(joinedload(Visit.host), joinedload(Visit.visitor_type)).filter(Visit.invite_token == token).first()
    if not visit:
        raise HTTPException(404)
    try:
        visit = complete_visitor_registration(db, token, aadhaar, consent)
    except ValueError as e:
        return templates.TemplateResponse(
            "visitor/register.html",
            {"request": request, "visit": visit, "error": str(e)},
            status_code=400,
        )
    return RedirectResponse(f"/pass/{token}", status_code=303)


@app.get("/pass/{token}", response_class=HTMLResponse)
async def visitor_pass(token: str, request: Request, db: Session = Depends(get_db)):
    visit = (
        db.query(Visit)
        .options(joinedload(Visit.host), joinedload(Visit.visitor_type), joinedload(Visit.gate_pass), joinedload(Visit.visitor))
        .filter(Visit.invite_token == token)
        .first()
    )
    if not visit:
        raise HTTPException(404)
    qr_b64 = None
    if visit.gate_pass and visit.gate_pass.qr_payload:
        import base64
        qr_b64 = base64.b64encode(generate_qr_image(visit.gate_pass.qr_payload)).decode()
    return templates.TemplateResponse("visitor/pass.html", {"request": request, "visit": visit, "qr_b64": qr_b64})


# ─── GUARD ───────────────────────────────────────────────────────────────────

@app.get("/guard", response_class=HTMLResponse)
async def guard_app(request: Request, user: User = Depends(require_user), db: Session = Depends(get_db)):
    if user.role not in (UserRole.GUARD, UserRole.CSO, UserRole.ADMIN):
        return RedirectResponse("/login")
    gates = db.query(Gate).filter(Gate.is_active.is_(True)).all()
    today = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
    expected = (
        db.query(Visit)
        .filter(Visit.valid_from >= today, Visit.status.in_([VisitStatus.APPROVED, VisitStatus.ACTIVE]))
        .count()
    )
    recent = (
        db.query(ScanEvent)
        .options(joinedload(ScanEvent.visit), joinedload(ScanEvent.gate))
        .order_by(ScanEvent.created_at.desc())
        .limit(10)
        .all()
    )
    return templates.TemplateResponse(
        "guard/app.html",
        {"request": request, "user": user, "gates": gates, "expected_count": expected, "recent_scans": recent},
    )


@app.post("/api/scan")
async def api_scan(
    user: User = Depends(require_user),
    db: Session = Depends(get_db),
    qr_payload: str = Form(...),
    gate_id: int = Form(...),
    direction: str = Form("ENTRY"),
    offline: bool = Form(False),
):
    if user.role not in (UserRole.GUARD, UserRole.CSO, UserRole.ADMIN):
        raise HTTPException(403)
    result = scan_pass(db, qr_payload, gate_id, user, ScanDirection(direction), offline)
    return JSONResponse(result)


@app.post("/api/guard/emergency")
async def api_emergency(
    user: User = Depends(require_user),
    db: Session = Depends(get_db),
    emergency_type: str = Form(...),
    gate_id: int = Form(None),
    vehicle_number: str = Form(""),
    notes: str = Form(""),
):
    if user.role not in (UserRole.GUARD, UserRole.CSO, UserRole.ADMIN):
        raise HTTPException(403)
    db.add(EmergencyLog(emergency_type=emergency_type, gate_id=gate_id, guard_id=user.id, vehicle_number=vehicle_number or None, notes=notes or None))
    log_audit(db, "emergency", emergency_type, user.id, None, notes)
    db.commit()
    return JSONResponse({"success": True, "message": f"Emergency {emergency_type} logged. Gate cleared."})


@app.get("/api/guard/offline-bundle")
async def offline_bundle(user: User = Depends(require_user), db: Session = Depends(get_db)):
    if user.role not in (UserRole.GUARD, UserRole.CSO, UserRole.ADMIN):
        raise HTTPException(403)
    now = datetime.utcnow()
    visits = (
        db.query(Visit)
        .options(joinedload(Visit.gate_pass))
        .filter(Visit.status == VisitStatus.APPROVED, Visit.valid_to >= now)
        .all()
    )
    bundle = []
    for v in visits:
        if v.gate_pass:
            bundle.append({"visit_id": v.id, "qr_payload": v.gate_pass.qr_payload, "visitor_name": v.visitor_name, "valid_to": v.valid_to.isoformat()})
    watchlist = db.query(WatchlistEntry).filter(WatchlistEntry.is_active.is_(True)).all()
    return JSONResponse({
        "synced_at": now.isoformat(),
        "passes": bundle,
        "watchlist": [{"phone": w.phone, "name": w.name, "severity": w.severity} for w in watchlist],
    })


# ─── WARDEN ──────────────────────────────────────────────────────────────────

@app.get("/warden", response_class=HTMLResponse)
async def warden_dashboard(request: Request, user: User = Depends(require_user), db: Session = Depends(get_db)):
    if user.role not in (UserRole.WARDEN, UserRole.CSO, UserRole.ADMIN):
        return RedirectResponse("/login")
    q = db.query(Visit).options(joinedload(Visit.host), joinedload(Visit.visitor_type)).filter(Visit.status == VisitStatus.PENDING_APPROVAL)
    if user.hostel:
        q = q.join(User, Visit.host_id == User.id).filter(User.hostel == user.hostel)
    pending = q.order_by(Visit.created_at.asc()).all()
    return templates.TemplateResponse("warden/dashboard.html", {"request": request, "user": user, "pending": pending})


@app.post("/warden/approve/{visit_id}")
async def warden_approve(visit_id: int, decision: str = Form(...), reason: str = Form(""), user: User = Depends(require_user), db: Session = Depends(get_db)):
    approve_visit(db, visit_id, user, decision, reason or None)
    return RedirectResponse("/warden", status_code=303)


# ─── ADMIN / CSO ─────────────────────────────────────────────────────────────

@app.get("/admin", response_class=HTMLResponse)
async def admin_dashboard(request: Request, user: User = Depends(require_user), db: Session = Depends(get_db)):
    if user.role not in (UserRole.CSO, UserRole.ADMIN):
        return RedirectResponse("/login")
    stats = get_dashboard_stats(db)
    recent_audits = db.query(AuditLog).order_by(AuditLog.created_at.desc()).limit(20).all()
    watchlist = db.query(WatchlistEntry).filter(WatchlistEntry.is_active.is_(True)).all()
    overrides = db.query(OverrideRequest).filter(OverrideRequest.status == "PENDING").all()
    active_visits = (
        db.query(Visit)
        .options(joinedload(Visit.host), joinedload(Visit.visitor_type), joinedload(Visit.gate_pass))
        .join(GatePass, Visit.id == GatePass.visit_id)
        .filter(GatePass.status == PassStatus.IN_CAMPUS)
        .all()
    )
    gates = db.query(Gate).all()
    return templates.TemplateResponse(
        "admin/dashboard.html",
        {
            "request": request,
            "user": user,
            "stats": stats,
            "audits": recent_audits,
            "watchlist": watchlist,
            "overrides": overrides,
            "active_visits": active_visits,
            "gates": gates,
        },
    )


@app.post("/admin/lockdown")
async def admin_lockdown(user: User = Depends(require_user), db: Session = Depends(get_db)):
    if user.role not in (UserRole.CSO, UserRole.ADMIN):
        raise HTTPException(403)
    count = suspend_all_passes(db, user.id)
    return RedirectResponse(f"/admin?lockdown={count}", status_code=303)


@app.post("/admin/lockdown/lift")
async def admin_lift_lockdown(user: User = Depends(require_user), db: Session = Depends(get_db)):
    if user.role not in (UserRole.CSO, UserRole.ADMIN):
        raise HTTPException(403)
    count = lift_lockdown(db, user.id)
    return RedirectResponse(f"/admin?lifted={count}", status_code=303)


@app.post("/admin/watchlist")
async def add_watchlist(
    user: User = Depends(require_user),
    db: Session = Depends(get_db),
    name: str = Form(""),
    phone: str = Form(""),
    reason: str = Form(...),
    severity: str = Form("BLOCK"),
):
    if user.role not in (UserRole.CSO, UserRole.ADMIN):
        raise HTTPException(403)
    db.add(WatchlistEntry(name=name or None, phone=phone or None, severity=severity, reason=reason))
    log_audit(db, "watchlist", "ADD", user.id, None, reason)
    db.commit()
    return RedirectResponse("/admin", status_code=303)


@app.post("/admin/override/{override_id}")
async def resolve_override(
    override_id: int,
    user: User = Depends(require_user),
    db: Session = Depends(get_db),
    decision: str = Form(...),
    notes: str = Form(""),
):
    if user.role not in (UserRole.CSO, UserRole.ADMIN):
        raise HTTPException(403)
    override = db.get(OverrideRequest, override_id)
    if not override:
        raise HTTPException(404)
    override.status = decision
    override.cso_id = user.id
    override.cso_notes = notes
    override.resolved_at = datetime.utcnow()
    if decision == "APPROVED":
        approve_visit(db, override.visit_id, user, "APPROVED", f"Override: {notes}")
    log_audit(db, "override", decision, user.id, override.id, notes)
    db.commit()
    return RedirectResponse("/admin", status_code=303)


@app.post("/api/guard/override")
async def request_override(
    user: User = Depends(require_user),
    db: Session = Depends(get_db),
    visit_id: int = Form(...),
    reason: str = Form(...),
):
    if user.role not in (UserRole.GUARD, UserRole.CSO, UserRole.ADMIN):
        raise HTTPException(403)
    override = OverrideRequest(visit_id=visit_id, guard_id=user.id, reason=reason)
    db.add(override)
    log_audit(db, "override", "REQUEST", user.id, visit_id, reason)
    db.commit()
    return JSONResponse({"success": True, "message": "Override request sent to CSO"})


@app.get("/api/health")
async def health():
    return {"status": "ok", "app": "IIM Lucknow VMS"}
