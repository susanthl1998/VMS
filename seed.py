from app.auth_utils import hash_password
from app.database import Base, SessionLocal, engine
from app.models import Gate, User, UserRole, VisitorType, WatchlistEntry, Zone


def seed_database() -> None:
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if db.query(User).first():
            print("Database already seeded.")
            return

        zones = [
            Zone(code="ACADEMIC", name="Academic Block", description="Classrooms, library, admin"),
            Zone(code="HOSTEL", name="Hostel Area", description="Student hostels common areas"),
            Zone(code="FACULTY", name="Faculty Colony", description="Faculty residences"),
            Zone(code="EXEC_ED", name="Executive Education", description="MDP blocks and guest house"),
            Zone(code="SPORTS", name="Sports Complex", description="Sports facilities"),
            Zone(code="SERVICE", name="Service Zone", description="Vendors and loading"),
        ]
        db.add_all(zones)
        db.flush()

        zone_map = {z.code: z.id for z in zones}
        gates = [
            Gate(code="G-01", name="Main Academic Gate", gate_type="MIXED", zone_id=zone_map["ACADEMIC"]),
            Gate(code="G-02", name="North Hostel Gate", gate_type="PEDESTRIAN", zone_id=zone_map["HOSTEL"]),
            Gate(code="G-03", name="South Hostel Gate", gate_type="PEDESTRIAN", zone_id=zone_map["HOSTEL"]),
            Gate(code="G-04", name="Faculty Colony Gate", gate_type="MIXED", zone_id=zone_map["FACULTY"]),
            Gate(code="G-05", name="Executive Education Gate", gate_type="PEDESTRIAN", zone_id=zone_map["EXEC_ED"]),
            Gate(code="G-06", name="Sports Complex Gate", gate_type="MIXED", zone_id=zone_map["SPORTS"]),
            Gate(code="G-07", name="Service Gate", gate_type="VEHICLE", zone_id=zone_map["SERVICE"]),
        ]
        db.add_all(gates)

        visitor_types = [
            VisitorType(code="PARENT_DAY", name="Parent (Day Visit)", requires_warden=False, auto_approve=True, default_duration_hours=8, allowed_zone_codes="HOSTEL,ACADEMIC"),
            VisitorType(code="PARENT_OVERNIGHT", name="Parent (Overnight)", requires_warden=True, auto_approve=False, default_duration_hours=24, allowed_zone_codes="HOSTEL"),
            VisitorType(code="STUDENT_GUEST", name="Student Guest", requires_warden=True, auto_approve=False, default_duration_hours=12, allowed_zone_codes="HOSTEL"),
            VisitorType(code="FACULTY_GUEST", name="Faculty Academic Guest", requires_warden=False, auto_approve=True, default_duration_hours=8, allowed_zone_codes="ACADEMIC"),
            VisitorType(code="RECRUITER", name="Placement Recruiter", requires_warden=False, auto_approve=False, default_duration_hours=10, allowed_zone_codes="ACADEMIC"),
            VisitorType(code="CANDIDATE", name="Interview Candidate", requires_warden=False, auto_approve=False, default_duration_hours=4, allowed_zone_codes="ACADEMIC"),
            VisitorType(code="VENDOR", name="Vendor (One-time)", requires_warden=False, auto_approve=False, default_duration_hours=8, allowed_zone_codes="SERVICE,ACADEMIC"),
            VisitorType(code="DELIVERY", name="Food/Courier Delivery", requires_warden=False, auto_approve=True, default_duration_hours=1, allowed_zone_codes="HOSTEL,ACADEMIC"),
            VisitorType(code="GUEST_SPEAKER", name="Guest Speaker", requires_warden=False, auto_approve=True, default_duration_hours=8, allowed_zone_codes="ACADEMIC"),
            VisitorType(code="ALUMNI", name="Alumni Event Attendee", requires_warden=False, auto_approve=False, default_duration_hours=8, allowed_zone_codes="ACADEMIC,SPORTS"),
        ]
        db.add_all(visitor_types)

        users = [
            User(email="student@iiml.ac.in", password_hash=hash_password("student123"), name="Arjun Verma", role=UserRole.HOST, department="PGP", hostel="Hostel 3", phone="9876500001"),
            User(email="faculty@iiml.ac.in", password_hash=hash_password("faculty123"), name="Dr. Meera Sharma", role=UserRole.HOST, department="Finance", phone="9876500002"),
            User(email="warden@iiml.ac.in", password_hash=hash_password("warden123"), name="Prof. Rajesh Warden", role=UserRole.WARDEN, department="Student Affairs", hostel="Hostel 3", phone="9876500003"),
            User(email="guard@iiml.ac.in", password_hash=hash_password("guard123"), name="Rajesh Kumar", role=UserRole.GUARD, department="Security", phone="9876500004"),
            User(email="cso@iiml.ac.in", password_hash=hash_password("cso123"), name="Anita Singh", role=UserRole.CSO, department="Security", phone="9876500005"),
            User(email="admin@iiml.ac.in", password_hash=hash_password("admin123"), name="System Admin", role=UserRole.ADMIN, department="IT", phone="9876500006"),
            User(email="placement@iiml.ac.in", password_hash=hash_password("placement123"), name="Vikram Placement", role=UserRole.PLACEMENT, department="Placement Cell", phone="9876500007"),
        ]
        db.add_all(users)

        db.add(
            WatchlistEntry(
                name="Blocked Person",
                phone="9999999999",
                severity="BLOCK",
                reason="Sample blacklist entry for demo",
            )
        )

        db.commit()
        print("Database seeded successfully.")
        print("\nDemo accounts (email / password):")
        for u in users:
            pwd = u.email.split("@")[0] + "123"
            print(f"  {u.email} / {pwd} ({u.role.value})")
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
