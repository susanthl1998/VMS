import hashlib
import secrets
from datetime import datetime, timedelta, timezone

from jose import JWTError, jwt
from passlib.context import CryptContext
from sqlalchemy.orm import Session

from app.config import settings
from app.models import AuditLog, User, UserRole

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

ALGORITHM = "HS256"


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)


def hash_aadhaar(aadhaar: str) -> tuple[str, str]:
    digits = "".join(c for c in aadhaar if c.isdigit())
    last4 = digits[-4:] if len(digits) >= 4 else digits
    digest = hashlib.sha256(digits.encode()).hexdigest()
    return last4, digest


def create_session_token(user_id: int, role: str) -> str:
    expire = datetime.now(timezone.utc) + timedelta(hours=settings.session_expire_hours)
    payload = {"sub": str(user_id), "role": role, "exp": int(expire.timestamp()), "type": "session"}
    return jwt.encode(payload, settings.secret_key, algorithm=ALGORITHM)


def decode_session_token(token: str) -> dict | None:
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[ALGORITHM])
        if payload.get("type") != "session":
            return None
        return payload
    except JWTError:
        return None


def create_qr_token(visit_id: int, pass_id: int, valid_to: datetime) -> str:
    if valid_to.tzinfo is None:
        exp_ts = int(valid_to.timestamp())
    else:
        exp_ts = int(valid_to.timestamp())
    payload = {
        "visit_id": visit_id,
        "pass_id": pass_id,
        "exp": exp_ts,
        "type": "gate_pass",
    }
    return jwt.encode(payload, settings.secret_key, algorithm=ALGORITHM)


def decode_qr_token(token: str) -> dict | None:
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[ALGORITHM])
        if payload.get("type") != "gate_pass":
            return None
        return payload
    except JWTError:
        return None


def generate_invite_token() -> str:
    return secrets.token_urlsafe(32)


def get_user_from_token(db: Session, token: str | None) -> User | None:
    if not token:
        return None
    payload = decode_session_token(token)
    if not payload:
        return None
    user = db.get(User, int(payload["sub"]))
    if not user or not user.is_active:
        return None
    return user


def require_roles(user: User | None, roles: list[UserRole]) -> bool:
    if not user:
        return False
    return user.role in roles


def log_audit(
    db: Session,
    entity: str,
    action: str,
    actor_id: int | None = None,
    entity_id: int | None = None,
    details: str | None = None,
) -> None:
    db.add(
        AuditLog(
            entity=entity,
            entity_id=entity_id,
            action=action,
            actor_id=actor_id,
            details=details,
        )
    )
