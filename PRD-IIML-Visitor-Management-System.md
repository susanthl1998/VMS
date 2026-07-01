# Product Requirements Document (PRD)
# IIM Lucknow Visitor Management System (VMS)

**Version:** 1.0  
**Date:** June 28, 2026  
**Author:** Product Management — IIM Lucknow VMS Initiative  
**Status:** Draft for Cross-Functional Review  
**Classification:** Internal — IIM Lucknow Administration

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-06-28 | PM Team | Initial comprehensive PRD |

**Reviewers:** Chief Administrative Officer, Chief Security Officer, IT Director, Dean (Academic), Dean (Student Affairs), Legal & Compliance, Hostel Warden Council, Faculty Senate Representative

---

# 1. Executive Summary

IIM Lucknow operates as a fully residential premier management institute with thousands of daily campus movements across multiple gates, academic blocks, hostels, faculty residences, executive education facilities, sports complexes, guest houses, and operational zones. Current visitor handling relies on fragmented manual registers, phone-based approvals, and inconsistent gate protocols — creating security gaps, poor visitor experience, audit deficiencies, and operational bottlenecks during peak events (admissions, placements, convocation, Manfest, executive batches).

The **IIM Lucknow Visitor Management System (VMS)** is a campus-native, role-aware platform that digitizes the complete visitor lifecycle — from pre-registration and host approval through gate verification, zone-scoped access, movement tracking, emergency response, and archival audit — while minimizing friction for legitimate visitors and maximizing deterrence for unauthorized entry.

**Strategic outcomes:**
- Reduce average gate entry time from ~8 minutes to **<90 seconds** for pre-registered visitors
- Achieve **100% auditable** visitor records with tamper-evident logs
- Enable **real-time occupancy** and emergency lockdown across all gates
- Support **15+ distinct visitor workflows** native to IIML operations
- Maintain **offline resilience** at gates during network/power failures

**Recommended approach:** Phased rollout — MVP (core gate + approval + audit) → V2 (events, parking, integrations) → V3 (analytics, biometrics, ERP sync) → Future (AI fraud detection, predictive traffic).

---

# 2. Problem Statement

## 2.1 Current State Pain Points

| Area | Problem | Impact |
|------|---------|--------|
| **Security** | Paper registers; no real-time watchlist; tailgating undetected | Unauthorized access risk |
| **Experience** | Visitors queue without knowing approval status; repeat data entry | Poor brand perception |
| **Operations** | Phone approvals to faculty unreachable in class; no vendor recurrence | Gate bottlenecks at peak |
| **Compliance** | Incomplete records; no consent trail; manual report generation | Audit failures |
| **Emergency** | No unified occupancy view; gate lockdown is manual | Delayed emergency response |
| **Events** | Convocation/Manfest/admissions handled ad hoc | 3–5× normal gate load unmanaged |

## 2.2 Why Generic VMS Fails at IIML

Generic visitor systems assume corporate lobbies with single reception desks. IIM Lucknow requires:
- **Multi-gate topology** with zone-based access (hostel vs academic vs faculty colony)
- **Student-as-host** workflows with warden oversight
- **Recurring vendor/delivery** patterns at high frequency
- **Event-scale bursts** (500+ simultaneous expected visitors)
- **Residential privacy** (faculty colony, hostel floors)
- **Academic calendar alignment** (exam periods, placement season restrictions)

## 2.3 Problem Statement (Formal)

> IIM Lucknow lacks a unified, auditable, low-friction system to manage diverse visitor types across multiple campus zones, resulting in security vulnerabilities, operational inefficiency, poor visitor experience, and inability to respond effectively to emergencies or compliance audits.

---

# 3. Goals & Non-Goals

## 3.1 Goals

1. **Security:** Verify identity, validate approvals, enforce zone/time restrictions, detect watchlist/blacklist matches
2. **Efficiency:** Pre-registration, QR passes, recurring vendor profiles, batch event check-in
3. **Experience:** Mobile-first visitor journey; WhatsApp/SMS status; campus map and parking guidance
4. **Compliance:** Consent capture, data retention policies, exportable audit reports
5. **Resilience:** Offline gate mode, manual override with audit trail, disaster recovery
6. **Emergency:** Real-time occupancy, one-click lockdown, emergency services fast-track

## 3.2 Non-Goals (MVP)

- Full ERP replacement or student information system
- Automated disciplinary action against students
- Public-facing marketing website
- Visitor social networking features
- Autonomous drone patrol integration

---

# 4. Success Metrics (KPIs)

## 4.1 Primary KPIs

| KPI | Baseline (Est.) | Target (12 mo.) | Measurement |
|-----|-----------------|-----------------|-------------|
| Average entry time (pre-reg) | 8 min | ≤ 90 sec | Gate timestamp delta |
| Average entry time (walk-in) | 15 min | ≤ 5 min | Gate timestamp delta |
| Approval turnaround (median) | 45 min | ≤ 10 min | Request → approval time |
| Unauthorized entry rate | Unknown | < 0.1% | Incidents / total entries |
| Visitor satisfaction (CSAT) | N/A | ≥ 4.2/5 | Post-visit survey |
| System uptime | N/A | 99.5% | Monitoring |
| Gate throughput (peak) | ~15/hr/gate | ≥ 40/hr/gate | Entries per gate hour |
| Audit completeness | ~60% | 100% | Records with full chain |
| False rejection rate | N/A | < 2% | Appeals / total rejections |
| False approval rate | N/A | < 0.5% | Post-audit findings |

## 4.2 Secondary KPIs

- Visitor drop-off (abandoned pre-registrations): < 15%
- Guard productivity: entries per guard shift
- Peak traffic prediction accuracy: ± 10%
- Security incident response time: < 3 min to notify CSO
- Watchlist hit resolution time: < 60 sec
- Offline gate sync success: 100% within 15 min of reconnect
- Event batch check-in: 500 visitors in < 30 min
- Parking utilization accuracy: ± 5%

## 4.3 Leading Indicators (30/60/90 days)

- **30d:** 80% faculty/staff trained; 3 gates live; 50% pre-registration adoption
- **60d:** All gates live; vendor recurrence active; first event module used
- **90d:** Full audit report generated; emergency drill completed; CSAT baseline established

---

# 5. Personas

## P1: Rajesh — Security Guard (Gate Operator)
- **Age:** 42 | **Role:** Main gate security personnel
- **Tech comfort:** Basic smartphone
- **Goals:** Fast verification, clear instructions, handle exceptions without blame
- **Frustrations:** Unreachable hosts, illegible handwriting, no visibility on expected visitors
- **Devices:** Rugged tablet / smartphone (Guard App)

## P2: Dr. Meera Sharma — Faculty Host
- **Age:** 45 | **Role:** Professor, frequent guest lectures and research collaborators
- **Goals:** Invite guests with minimal effort; approve from mobile between classes
- **Frustrations:** Phone calls during lectures; no record of who visited
- **Devices:** Personal smartphone, laptop

## P3: Arjun — PGP Student Host
- **Age:** 24 | **Role:** Hostel resident expecting parents/guests
- **Goals:** Pre-approve parents; avoid parent waiting at gate
- **Frustrations:** Warden approval delays; confusing guest pass rules
- **Devices:** Smartphone

## P4: Priya — Parent Visitor
- **Age:** 50 | **Role:** Visiting student in hostel
- **Goals:** Clear instructions, minimal queue, find hostel easily
- **Frustrations:** Unclear gate location, no Hindi support, repeated ID submission
- **Devices:** Basic smartphone (WhatsApp)

## P5: Vikram — Placement Recruiter
- **Age:** 32 | **Role:** Corporate recruiter during placement season
- **Goals:** Batch entry for interview candidates; parking for company vehicle
- **Frustrations:** Individual registration for 20+ candidates
- **Devices:** Laptop + smartphone

## P6: Suresh — Recurring Vendor (Electrical Maintenance)
- **Age:** 38 | **Role:** Contracted electrician, daily campus access
- **Goals:** Quick repeat entry without re-registration
- **Frustrations:** Daily full registration; expired passes mid-job
- **Devices:** Feature phone

## P7: Admin Anita — Chief Security Officer
- **Age:** 48 | **Role:** Oversees campus security operations
- **Goals:** Real-time dashboard, audit reports, watchlist management, emergency control
- **Frustrations:** No single source of truth; manual incident compilation
- **Devices:** Desktop dashboard, mobile alerts

## P8: Ravi — Executive Education Coordinator
- **Age:** 35 | **Role:** Manages MDP/Executive batch arrivals
- **Goals:** Bulk registration, batch QR codes, hotel/guest house linkage
- **Frustrations:** Spreadsheets for 100+ participants
- **Devices:** Laptop

## P9: Delivery Agent (Zepto/Swiggy)
- **Age:** 22 | **Role:** Food/package delivery
- **Goals:** Fast drop-off at hostel/academic block; minimal interaction
- **Frustrations:** Host unreachable; turned away without clear reason
- **Devices:** Smartphone with delivery app

## P10: Emergency Responder (Ambulance Driver)
- **Age:** 40 | **Role:** Medical emergency entry
- **Goals:** Zero-delay entry; gate auto-open on emergency classification
- **Frustrations:** Bureaucratic gate hold during emergencies
- **Devices:** None (gate-initiated fast track)

---

# 6. Stakeholder Analysis

## 6.1 Complete Stakeholder Map

### 6.1.1 Internal — Resident Community

| Stakeholder | Sub-categories |
|-------------|----------------|
| **Students** | PGP, PGP-ABM, PGP-SM, IPMX, PhD, FPM, exchange students, visiting scholars, intern residents |
| **Faculty** | Full-time, visiting, adjunct, emeritus, guest faculty |
| **Staff** | Administrative, academic support, IT, finance, library, mess, sports, medical center |
| **Residents** | Faculty colony residents, warden staff, hostel caretakers |

### 6.1.2 Internal — Operational

| Stakeholder | Sub-categories |
|-------------|----------------|
| **Security** | Gate guards, patrol staff, CSO office, CCTV operators |
| **Administration** | Registrar, CAO office, estate management, transport desk |
| **Hostel** | Wardens, assistant wardens, mess managers |
| **Events** | Manfest team, convocation committee, admissions team, placement cell |
| **Executive Education** | MDP coordinators, program managers |
| **Medical** | Campus health center staff |
| **Maintenance** | Estate office, civil/electrical/plumbing in-house teams |

### 6.1.3 External — Personal Visitors

| Stakeholder | Sub-categories |
|-------------|----------------|
| **Family** | Parents, siblings, spouses, children of students/faculty |
| **Friends** | Student guests, alumni visiting friends |
| **Personal guests** | Faculty personal visitors, staff personal visitors |

### 6.1.4 External — Academic & Professional

| Stakeholder | Sub-categories |
|-------------|----------------|
| **Recruitment** | Placement recruiters, internship recruiters, interview candidates |
| **Academic visitors** | Guest speakers, research collaborators, exam invigilators, accreditation auditors |
| **Delegates** | Conference attendees, international delegates, exchange program visitors |
| **Media** | Journalists, photographers, videographers, PR agencies |
| **Government** | UGC/AICTE officials, government inspection teams, election officials/observers |
| **Legal** | Legal authorities, police (routine), compliance auditors |

### 6.1.5 External — Commercial & Service

| Stakeholder | Sub-categories |
|-------------|----------------|
| **Vendors** | IT hardware, office supplies, lab equipment, furniture |
| **Contractors** | Construction, renovation, civil works |
| **Maintenance vendors** | Electricians, plumbers, HVAC, elevator, fire system |
| **Facility services** | Housekeeping agencies, laundry, landscaping, pest control |
| **Food supply** | Raw material suppliers, catering vendors |
| **Delivery** | Amazon/Flipkart, Swiggy/Zomato/Zepto, courier (Blue Dart, DTDC), postal |
| **Transport** | Cab drivers (Uber/Ola), auto drivers, institute bus drivers, vehicle owners |
| **Utilities** | ISP technicians, electricity board, water authority |
| **Financial** | Bank representatives, insurance agents |

### 6.1.6 External — Event-Specific

| Stakeholder | Sub-categories |
|-------------|----------------|
| **Admissions** | Prospective students, parents during CAP/interview days |
| **Convocation** | Graduating students' families, chief guest, dignitaries |
| **Manfest/Cultural** | External performers, sponsors, participating college teams |
| **Sports** | Tournament participants, coaches, referees, spectators |
| **Alumni** | Alumni meet attendees, donors, chapter leaders |
| **Club events** | External invitees to student club events |

### 6.1.7 External — Emergency & Special

| Stakeholder | Sub-categories |
|-------------|----------------|
| **Emergency services** | Ambulance, fire department, police (emergency), disaster response |
| **VIP/Dignitaries** | Board members, government ministers, corporate CEOs |
| **Unknown** | Walk-ins without appointment, unauthorized entrants |
| **Restricted** | Blacklisted individuals, former employees (restricted), trespassers |

## 6.2 Stakeholder Attribute Matrix (Representative Categories)

| Stakeholder | Purpose | Frequency | Security Risk | Approval Authority | Documents | Duration | Escort | Parking | Access Zones | Time Restrictions | Exit Validation | Exceptions |
|-------------|---------|-----------|---------------|-------------------|-----------|----------|--------|---------|--------------|-------------------|-----------------|------------|
| **PGP Student (resident)** | Daily life | Daily | Low | Auto (ID card) | Institute ID | Permanent | No | Hostel zone | All authorized | None (curfew rules) | ID scan | Lost ID → manual |
| **Faculty** | Work | Daily | Low | Auto | Institute ID | Permanent | No | Faculty colony | Academic + faculty | None | ID scan | — |
| **Staff** | Work | Daily | Low | Auto | Institute ID | Permanent | No | Staff parking | Role-based | Work hours | ID scan | — |
| **Parent (hostel visit)** | Visit student | Monthly | Low | Student + Warden | Aadhaar/PAN + photo | 2–8 hrs | Optional | Visitor parking | Hostel common areas only | 8am–8pm | QR exit scan | Overnight → warden exception |
| **Parent (admissions)** | CAP/interview | Seasonal burst | Medium | Admissions office | Admit card + ID | Full day | No | Event parking | Academic + admission block | Event dates only | Batch exit | Special event pass |
| **Alumni** | Alumni meet | Annual | Low | Alumni office | Alumni ID + Aadhaar | Full day | No | Designated | Event venues | Event window | QR | Walk-in alumni desk |
| **Recruiter** | Placements | Seasonal | Medium | Placement cell | Company ID + candidate list | Multi-day | No | Recruiter parking | Placement block + designated | Placement season | Daily re-scan | Bulk pre-approval |
| **Interview candidate** | Job interview | Per event | Low | Recruiter + placement | Aadhaar + interview letter | 2–4 hrs | Optional | None | Placement block only | Slot time | QR exit | Late arrival grace 15 min |
| **Guest speaker** | Lecture | Occasional | Low | Faculty + dept | Aadhaar/Passport | Few hours | Optional | Guest parking | Academic block + auditorium | Event slot | QR | VIP → protocol office |
| **Executive ed participant** | MDP program | Batch | Low | Exec ed office | Program ID + Aadhaar | Days–weeks | No | Guest house | Exec ed block + guest house + mess | Program dates | Badge return | Extended stay pre-loaded |
| **Vendor (one-time)** | Service/delivery | Once | Medium | Estate/dept head | GST + company ID + Aadhaar | Hours | Yes (work zone) | Loading zone | Restricted work zone | Business hours | Guard verify | After-hours → CSO |
| **Recurring vendor** | Maintenance | Daily/weekly | Medium | Estate (annual contract) | Contract ref + ID | Hours | Optional | Service vehicle bay | Contract zones | Contract hours | Quick QR | Expired contract block |
| **Food delivery** | Drop food | Multiple/day | Low–Med | Student (OTP) | Platform ID | < 15 min | No | Drop zone | Hostel gate only | 10am–11pm | Auto on scan | No host response → leave at gate |
| **Courier** | Package | Daily | Low | Recipient notification | AWB + ID | < 10 min | No | Brief stop | Gate → mail room | Business hours | Scan out | Unclaimed → mail room |
| **Contractor (construction)** | Construction | Daily (months) | High | Estate + CSO | Contract + worker list + safety | Full shift | Yes | Construction zone | Construction zone only | Shift hours | Headcount match | Worker swap → re-register |
| **Government official** | Inspection | Rare | Medium | Registrar/ Director office | Govt ID letter | Full day | Protocol | VIP | As per letter | Scheduled | Protocol sign-off | Unannounced → verify call |
| **Media** | Coverage | Event-based | Medium | PR office | Press credentials + assignment letter | Event duration | Yes | Media zone | Event area only | Event window | Equipment check | Live broadcast → extra approval |
| **Ambulance** | Medical emergency | Rare | Low (time critical) | Auto (emergency flag) | Vehicle ID | Minutes | No | Emergency lane | Direct to location | 24/7 | Auto | Gate auto-open |
| **Police (emergency)** | Law enforcement | Rare | High | CSO + legal | Official ID | Variable | No | Emergency | As required | 24/7 | CSO log | Pre-notify when possible |
| **Cab driver** | Pickup/drop | Daily | Low | Student/faculty booking | DL + vehicle RC | < 30 min | No | Brief waiting | Gate area only | 24/7 (hostel gates) | Time limit alert | Unidentified cab → host confirm |
| **Student guest** | Social visit | Weekly | Medium | Student + warden | Aadhaar + photo | Overnight max | No | None | Hostel common (not rooms*) | Check-in by 8pm | QR + warden | *Room access policy offline |
| **Exchange student** | Study | Semester | Low | International office | Passport + visa + institute letter | Semester | No | Hostel | Academic + hostel | Semester dates | ID card | Visa expiry alert |
| **Exam invigilator** | Exam duty | Exam periods | Low | Academic office | Appointment letter + Aadhaar | Exam day | No | Visitor | Exam block | Exam schedule | Sign-out | — |
| **Blacklisted visitor** | Denied | N/A | Critical | Auto-deny | Any | N/A | N/A | N/A | None | N/A | Alert CSO | Override requires Director + log |
| **Unknown walk-in** | Unplanned | Occasional | High | Host identification | Aadhaar | Variable | Yes | TBD | TBD until approved | Business hours | Standard | Hold at gate pavilion |
| **Former employee** | Various | Rare | Medium | HR + CSO | Former ID + purpose | Hours | Yes | Visitor | Restricted | Case-by-case | Enhanced log | HR watchlist |
| **Housekeeping agency** | Cleaning | Daily | Medium | Estate (contract) | Agency ID + worker roster | Shift | No | Service | Hostel/academic (contract) | Early morning shifts | Roster count | New worker → add to roster |
| **Intern (corporate)** | Internship | Months | Low | Faculty + company | Company letter + Aadhaar | Months | No | None | Assigned dept | Work hours | ID badge | — |
| **Convocation guest** | Ceremony | Annual burst | Low | Graduate pre-reg | QR invite + Aadhaar | Half day | No | Event parking | Auditorium + designated | Event day | QR | Bulk QR families |
| **Manfest attendee** | Festival | Annual burst | Medium | Event registration | Event pass + ID | Multi-day | No | External parking | Event zones | Festival dates | Wristband/QR | Ticket fraud → watchlist |
| **Sports participant** | Tournament | Occasional | Low | Sports office | Team list + ID | Event days | No | Sports complex | Sports facilities | Event schedule | Team checkout | — |
| **ISP technician** | Network repair | Occasional | Medium | IT helpdesk | Company ID + ticket | Hours | IT escort | Service | Server rooms (escorted) | Scheduled | IT sign-off | Sensitive area dual approval |
| **Auditor (financial)** | Audit | Annual | Medium | Finance office | Audit letter + ID | Days | Finance escort | Visitor | Finance block | Business hours | Daily sign-out | Confidential area rules |
| **Election official** | Election duty | Rare | High | Admin + legal | Election commission order | Full day | Admin | Designated | Polling area | Election date | Official log | Enhanced CCTV |
| **Laundry service** | Pickup/delivery | Weekly | Low | Hostel contract | Agency badge | Brief | No | None | Hostel gate | Morning window | Quick scan | — |
| **Landscaper** | Gardening | Weekly | Low | Estate | Contract badge | Shift | No | Service | Outdoor zones | Daytime | Roster | — |
| **VIP/Dignitary** | Official visit | Rare | High | Director office | Protocol sheet + security clearance | Hours | Protocol team | VIP bay | Pre-defined route | Scheduled | Protocol | Route lockdown |

## 6.3 Stakeholder Power–Interest Grid

```
                    HIGH INTEREST
                         │
    Manage Closely       │       Keep Satisfied
    ─────────────────────┼─────────────────────
    CSO, Registrar,      │       Director Office,
    Gate Guards,         │       Board, Government
    Wardens              │       Dignitaries
                         │
    LOW POWER ───────────┼─────────── HIGH POWER
                         │
    Monitor              │       Keep Informed
    ─────────────────────┼────────────────────
    Delivery agents,     │       Students, Faculty,
    Cab drivers          │       Parents, Recruiters
                         │
                    LOW INTEREST
```

**Primary champions:** CSO, CAO, IT Director  
**Primary beneficiaries:** Guards, faculty hosts, visitors  
**Primary skeptics:** Faculty concerned about privacy; students concerned about guest friction

---

# 7. Visitor Lifecycle & Journey Maps

## 7.1 Master Visitor Lifecycle

```
PLAN → INVITE → REGISTER → APPROVE → [SCHEDULE] → REMIND → ARRIVE → 
VERIFY → ENTRY → NAVIGATE → CHECK-IN → [TRACK] → [EMERGENCY] → 
COMPLETE → EXIT → FEEDBACK → AUDIT → ARCHIVE
```

## 7.2 State Machine — Visit Record

```mermaid
stateDiagram-v2
    [*] --> Draft: Host creates invitation
    Draft --> PendingApproval: Visitor completes registration
    Draft --> Cancelled: Host cancels
    PendingApproval --> Approved: Approver accepts
    PendingApproval --> Rejected: Approver rejects
    PendingApproval --> Expired: TTL exceeded
    Approved --> Active: Gate entry scan
    Approved --> NoShow: Validity window passed without entry
    Approved --> Cancelled: Host/Admin cancels
    Active --> CheckedIn: Destination check-in (optional)
    Active --> Overstay: Time limit exceeded
    CheckedIn --> Active: Movement continues
    Active --> Exited: Gate exit scan
    Overstay --> Exited: Exit after alert
    Overstay --> Escalated: CSO notified
    Exited --> Completed: Visit closed
    Completed --> Archived: Retention period starts
    Rejected --> [*]
    Cancelled --> [*]
    NoShow --> Archived
    Archived --> [*]: Retention expiry / anonymization
    Active --> EmergencyHold: Lockdown triggered
    EmergencyHold --> Active: Lockdown lifted
    Active --> BlacklistHit: Watchlist match
    BlacklistHit --> Denied: Entry blocked
    Denied --> [*]
```

## 7.3 State Machine — Gate Pass (QR/Badge)

```mermaid
stateDiagram-v2
    [*] --> Issued: Approval granted
    Issued --> Valid: Within time/zone window
    Valid --> ScannedEntry: First gate scan
    ScannedEntry --> InCampus: Access granted
    InCampus --> ScannedExit: Exit scan
    ScannedExit --> Closed: Pass consumed
    Valid --> Expired: Time window ended
    Valid --> Revoked: Admin/Host revokes
    Issued --> Suspended: Emergency lockdown
    Suspended --> Valid: Lockdown cleared
    InCampus --> Suspended: Lockdown (hold at location)
    Expired --> [*]
    Revoked --> [*]
    Closed --> [*]
```

## 7.4 State Transitions & Triggers

| From State | To State | Trigger | Actor | System Action |
|------------|----------|---------|-------|---------------|
| — | Draft | Host sends invite link | Host | Generate invite token |
| Draft | PendingApproval | Visitor submits form + docs | Visitor | Notify approver |
| PendingApproval | Approved | Approver taps approve | Approver | Issue QR; SMS visitor |
| PendingApproval | Rejected | Approver rejects + reason | Approver | Notify visitor |
| Approved | Active | Guard scans valid QR | Guard | Log entry; open gate |
| Active | Exited | Exit scan | Guard | Log exit; compute duration |
| Active | Overstay | Cron / gate alert | System | Notify host + guard |
| * | EmergencyHold | CSO lockdown | CSO | Suspend passes; notify all gates |
| * | BlacklistHit | ID/face/watchlist match | System | Block; alert CSO |

## 7.5 Journey Map — Parent Visiting Hostel (Happy Path)

| Stage | Visitor Actions | System Actions | Pain Points Addressed |
|-------|-----------------|----------------|----------------------|
| Plan | Student informs parent of visit date | — | — |
| Invite | — | Student creates guest request in app | No phone tag to warden |
| Register | Parent receives SMS link; uploads Aadhaar | OCR extract; consent capture | No gate form filling |
| Approve | — | Warden auto-routed; push notification | Warden unreachable |
| Remind | Parent gets QR + map + parking info | T-24h and T-2h reminders | Parent gets lost |
| Arrive | Shows QR at main gate | Guard tablet validates in 5 sec | Long queue |
| Entry | — | Badge optional; zone = hostel common | Wrong zone access |
| Navigate | Follows map to hostel | — | — |
| Exit | QR scan at gate | Auto checkout | Manual register sign-out |
| Feedback | 1-question SMS survey | Log CSAT | — |

## 7.6 Journey Map — Emergency Ambulance Entry

| Stage | Actions | SLA |
|-------|---------|-----|
| Trigger | Guard taps Emergency → Medical | < 5 sec |
| Verify | Optional vehicle number; no approval wait | Parallel |
| Entry | Barrier auto-open; all-gate alert | < 10 sec |
| Track | Destination logged (hostel/medical block) | Real-time |
| Exit | Auto on barrier exit or manual close | Logged |
| Audit | CSO post-incident review | < 24 hrs |

---

# 8. Operational Workflows

## 8.1 Workflow Template Legend

Each workflow includes: **Actors | Trigger | Steps | Exceptions | Approvals | Notifications | Failure Handling | Success Metrics**

---

## WF-01: Parent Visiting Hostel Student

**Actors:** Student (host), Parent (visitor), Warden, Gate guard  
**Trigger:** Parent plans overnight/weekend visit  

**Steps:**
1. Student submits guest request: visitor name, relation, Aadhaar, visit date/time, vehicle (optional)
2. System validates student status; routes to warden for visits > 4 hrs or overnight
3. Warden approves with optional conditions (common room only, no overnight)
4. Parent receives SMS/WhatsApp with registration link if not pre-filled
5. Parent completes consent + photo; system issues QR valid for date window
6. Guard scans at hostel gate; validates zone restriction
7. Exit scan or auto-overstay alert at window end

**Exceptions:** Overnight without warden approval → denied; wrong hostel → redirect; Aadhaar mismatch → manual verify  
**Approvals:** Student auto (< 4 hrs daytime); Warden (> 4 hrs / overnight)  
**Notifications:** Student (request status), Parent (QR), Warden (pending queue)  
**Failure Handling:** Warden timeout 4 hrs → escalate to chief warden  
**Success Metrics:** Entry time < 90 sec; warden approval median < 2 hrs  

---

## WF-02: Faculty Inviting Guest Speaker

**Actors:** Faculty, Guest, Department admin (optional), Guard  
**Trigger:** Guest lecture scheduled  

**Steps:**
1. Faculty creates invitation with guest details, event slot, auditorium room
2. Auto-approve for faculty L2+; else route to department chair
3. Guest receives email with QR + parking + campus map
4. Day-of: guard scans; optional badge print with photo
5. Exit scan post-event

**Exceptions:** VIP guest → route to protocol office; media equipment → security checklist  
**Approvals:** Faculty (standard); Protocol (VIP)  
**Notifications:** Faculty (confirmed), Guest (QR), Guard (expected list)  
**Failure Handling:** Guest no-show → auto-close after slot + 2 hrs  
**Success Metrics:** 100% pre-reg for scheduled lectures; zero unauthorized auditorium access  

---

## WF-03: Recurring Vendor (Annual Contract)

**Actors:** Estate office, Vendor, Guard  
**Trigger:** Annual maintenance contract signed  

**Steps:**
1. Estate admin creates vendor profile: company, contract ID, authorized personnel list, zones, validity dates, vehicle registrations
2. Each worker gets recurring pass linked to contract (QR or ID card integration)
3. Daily entry: guard scans → system checks contract validity + worker on roster
4. Exit: quick scan; anomaly if no exit by shift end
5. Monthly: estate reviews access logs vs contract

**Exceptions:** Worker not on roster → deny + estate notification; expired contract → hard block  
**Approvals:** Estate office (onboarding); CSO (zone escalation)  
**Notifications:** Estate (expiry 30/7/1 days); Guard (contract status on scan)  
**Failure Handling:** Offline → cached roster valid 24 hrs  
**Success Metrics:** Entry time < 30 sec for recurring; zero expired-contract entries  

---

## WF-04: Food Delivery (Swiggy/Zomato)

**Actors:** Student (host), Delivery agent, Guard  
**Trigger:** Delivery order placed to campus address  

**Steps:**
1. Student includes VMS gate pass code in delivery instructions (or platform integration)
2. Agent arrives; guard scans platform order ID or student OTP
3. System validates active order + host student registered
4. Agent directed to hostel drop zone; max 15 min dwell
5. Auto exit logged or overstay ping to guard

**Exceptions:** Host unresponsive → leave at gate locker (future) or deny entry; wrong hostel → redirect  
**Approvals:** Auto (valid OTP/order)  
**Notifications:** Student (agent at gate), Guard (expected deliveries count)  
**Failure Handling:** No internet → OTP manual verify via guard call to student  
**Success Metrics:** Delivery gate time < 3 min; student satisfaction on delivery handoff  

---

## WF-05: Courier / Package Delivery

**Actors:** Courier agent, Mail room, Recipient, Guard  
**Trigger:** Package AWB to campus address  

**Steps:**
1. Recipient pre-registers expected courier (optional) or mail room registers daily manifest
2. Agent scans at gate; AWB matched to recipient
3. Agent directed to central mail room OR hostel gate drop
4. Recipient notified; package logged in mail system (future integration)
5. Exit scan

**Exceptions:** Unknown recipient → mail room hold; oversized → vehicle to loading bay  
**Approvals:** Auto with valid AWB + ID  
**Notifications:** Recipient (package at gate/mail room)  
**Failure Handling:** AWB not found → mail room accepts with manual log  
**Success Metrics:** Gate processing < 2 min per package  

---

## WF-06: Placement Interview (Individual)

**Actors:** Recruiter, Candidate, Placement cell, Guard  
**Trigger:** Interview slot scheduled  

**Steps:**
1. Placement cell bulk-uploads interview schedule OR recruiter submits candidate list
2. Candidates receive individual QR linked to slot + company
3. Guard validates: correct date, slot window (±15 min), company match
4. Access zone: placement block + waiting area only
5. Exit scan triggers no-show tracking for recruiter analytics

**Exceptions:** Late > 30 min → placement desk override; dress code issues → offline policy  
**Approvals:** Placement cell (pre-approval batch)  
**Notifications:** Candidate (QR + instructions), Recruiter (checked-in list live)  
**Failure Handling:** Duplicate candidate QR → second scan alert  
**Success Metrics:** 50 candidates processed per hour at placement gate  

---

## WF-07: Recruitment Drive (Bulk)

**Actors:** Placement cell, Recruiter, 20–100 candidates, Guards (multiple)  
**Trigger:** Company recruitment day  

**Steps:**
1. Placement creates event with company profile, gate assignment, parking allocation
2. Bulk QR generation from candidate CSV; company gets master dashboard link
3. Event day: dedicated gate(s); batch scan mode
4. Live dashboard: expected vs arrived vs inside
5. End-of-day: auto-checkout all or manual sweep

**Exceptions:** Walk-in candidate → placement desk fast-track badge  
**Approvals:** Placement cell event owner  
**Notifications:** Recruiter (live count), CSO (crowd threshold alert)  
**Failure Handling:** Gate device failure → manual list with sync later (see WF-25)  
**Success Metrics:** 500 candidates in < 45 min; zero unauthorized academic block access  

---

## WF-08: Executive Education Batch Arrival

**Actors:** Exec ed coordinator, Participants, Guest house, Guard, Mess  
**Trigger:** MDP/program start date  

**Steps:**
1. Coordinator uploads participant roster with program ID, stay duration, meal plan
2. System generates batch passes valid for program dates
3. Welcome desk OR gate: batch check-in mode
4. Zone access: exec ed building + assigned guest house + mess
5. Daily auto-renewal within program; expiry on last day

**Exceptions:** Early arrival → coordinator override; participant dropout → revoke pass  
**Approvals:** Exec ed office  
**Notifications:** Participant (pre-arrival pack), Guest house (room linkage)  
**Failure Handling:** Name mismatch → coordinator desk resolution  
**Success Metrics:** 100 participants checked in < 1 hr  

---

## WF-09: Convocation (Event Scale)

**Actors:** Convocation committee, Graduates, Family guests, Guards (all gates)  
**Trigger:** Convocation day  

**Steps:**
1. Each graduate invites N guests via personalized link (quota enforced)
2. Guests complete minimal reg; linked to graduate roll number
3. QR + PDF pass with parking color code
4. Multi-gate entry with crowd throttling dashboard
5. Auditorium zone active only with convocation pass
6. Post-event mass exit tracking

**Exceptions:** Extra guest → graduate quota exhausted → deny; chief guest → protocol WF-18  
**Approvals:** Auto upon graduate invitation validate  
**Notifications:** Graduate (guest registered), Committee (live occupancy)  
**Failure Handling:** QR screenshot sharing → one-time scan + graduate photo cross-check spot audit  
**Success Metrics:** 3000 guests across gates in 2 hr window; CSAT > 4.0  

---

## WF-10: Manfest / Cultural Festival

**Actors:** Manfest team, External attendees, Performers, Security, Guards  
**Trigger:** Festival dates  

**Steps:**
1. Ticket/registration platform integration OR native event module
2. Attendee pass with wristband/QR anti-passback
3. Separate external parking shuttle workflow
4. Performer backstage zone with escort
5. Alcohol/security policy flags on pass type
6. Daily re-entry allowed with wristband scan

**Exceptions:** Fake ticket → watchlist add; crowd surge → gate throttle  
**Approvals:** Manfest core team (performer/vendor); Public (ticket)  
**Notifications:** Attendees (gate map), CSO (crowd density)  
**Failure Handling:** Ticket system down → manual list + photo  
**Success Metrics:** Entry fraud < 0.5%; peak 2000/hr managed  

---

## WF-11: Medical Emergency (Ambulance)

**Actors:** Guard, CSO, Medical center, Ambulance crew  
**Trigger:** Ambulance at gate OR internal medical emergency call  

**Steps:**
1. Guard selects Emergency → Medical (one tap)
2. Barrier opens; entry logged with vehicle number (optional OCR)
3. All gates notified; route to medical block pre-selected
4. CSO dashboard red alert
5. Exit auto on outbound scan or manual close with reason

**Exceptions:** Unknown vehicle claiming ambulance → visual verify + CSO radio  
**Approvals:** None (immediate)  
**Notifications:** CSO, Medical center, All gate leads  
**Failure Handling:** Barrier fail → manual open + log  
**Success Metrics:** Entry delay < 10 sec; 100% logged  

---

## WF-12: Fire Emergency

**Actors:** Guard, CSO, Fire dept, Estate  
**Trigger:** Fire alarm OR fire vehicle at gate  

**Steps:**
1. CSO or guard triggers fire emergency mode
2. All visitor passes suspended; gates open for egress
3. Incoming fire vehicles fast-tracked
4. Occupancy dashboard switches to evacuation view
5. Re-entry disabled until all-clear

**Exceptions:** Drill vs real → drill flag for audit  
**Approvals:** CSO / Fire chief all-clear to resume  
**Notifications:** Broadcast SMS to all active visitors (exit campus)  
**Failure Handling:** Power loss → mechanical barrier protocol  
**Success Metrics:** Evacuation headcount report in < 5 min  

---

## WF-13: Police Entry (Routine vs Emergency)

**Actors:** Police, CSO, Legal, Guard  
**Trigger:** Police vehicle/personnel at gate  

**Steps:**
1. Guard selects Police Entry workflow
2. Routine: verify official ID, record purpose, CSO notification, escort assigned
3. Emergency: immediate entry + CSO parallel notification
4. Enhanced logging; CCTV bookmark created
5. Exit with CSO sign-off for sensitive visits

**Exceptions:** Unverified credentials → hold + CSO + legal  
**Approvals:** CSO (routine); None (emergency criminal pursuit)  
**Notifications:** CSO, Legal (routine), Director office (high-profile)  
**Failure Handling:** CSO unreachable → deputy chain  
**Success Metrics:** 100% police visits logged with ID reference  

---

## WF-14: Late-Night Visitor

**Actors:** Host, Visitor, Warden/CSO, Guard  
**Trigger:** Visit request with arrival time 10pm–6am  

**Steps:**
1. System enforces late-night policy: restricted visitor categories
2. Route to warden + CSO dual approval for hostel; faculty can host academic guests with CSO notify
3. Shortened validity window; escort may be mandatory
4. Guard extra verification step (voice call to host)
5. Auto overstay alert aggressive (30 min past window)

**Exceptions:** Medical family emergency → CSO override  
**Approvals:** Warden + CSO (hostel); CSO notify (faculty colony)  
**Notifications:** Host (voice confirm prompt), Guard (late-night flag on pass)  
**Failure Handling:** Host doesn't confirm → deny  
**Success Metrics:** Zero unauthorized late-night hostel access  

---

## WF-15: VIP / Dignitary Visit

**Actors:** Director office, Protocol, CSO, VIP, Guard  
**Trigger:** Scheduled VIP visit  

**Steps:**
1. Protocol creates VIP visit plan: route, zones, timing, vehicle convoy
2. Pre-clearance security sweep flag on calendar
3. VIP pass: no public data; code name option
4. Route lockdown: other passes to zone suspended during window
5. Dedicated guard team; real-time position (manual check-ins)
6. Post-visit debrief log

**Exceptions:** Schedule change → protocol push update to all gates instantly  
**Approvals:** Director office + CSO  
**Notifications:** Minimal (security only); no visitor SMS  
**Failure Handling:** VIP early arrival → protocol fast-track  
**Success Metrics:** Zero protocol breaches; route adherence 100%  

---

## WF-16: Media Coverage

**Actors:** PR office, Media crew, CSO, Guard, Event owner  
**Trigger:** Media accreditation request  

**Steps:**
1. PR submits media list with equipment manifest (cameras, drones)
2. CSO approves zones; drone = auto-deny unless special permit
3. Media badge with visible color; escort assigned
4. Equipment check-in/out at gate
5. Time-boxed zone access

**Exceptions:** Live satellite truck → estate power + parking workflow  
**Approvals:** PR + CSO  
**Notifications:** Event owner (media on campus), Guard (escort assignment)  
**Failure Handling:** Unaccredited media → deny + watchlist  
**Success Metrics:** 100% equipment accounted at exit  

---

## WF-17: Construction Contractor (Daily Workers)

**Actors:** Estate, Contractor, Workers, Guard, Escort  
**Trigger:** Construction project active  

**Steps:**
1. Project created: boundary geofence, worker roster cap, shift times
2. Daily: headcount entry scan; exit must match (± declared exceptions)
3. New worker → add to roster with safety induction flag
4. Hard hat / PPE checklist optional on guard app
5. Weekly CSO review of headcount discrepancies

**Exceptions:** Worker swap mid-day → supervisor app update; night work → separate approval  
**Approvals:** Estate (project); CSO (after-hours)  
**Notifications:** Estate (headcount mismatch), Contractor supervisor  
**Failure Handling:** Over-capacity → deny entry to excess workers  
**Success Metrics:** Headcount match rate > 99%  

---

## WF-18: Student Guest Pass (Overnight)

**Actors:** Student, Guest, Warden, Guard  
**Trigger:** Student hosts friend overnight  

**Steps:**
1. Student request: guest details, dates, gender policy compliance attestation
2. Warden approval mandatory
3. Guest registers with photo + Aadhaar
4. Pass restricts to hostel common areas; NOT room access (policy enforced offline by warden)
5. Checkout mandatory by 10am next day

**Exceptions:** Prior violation by student → warden deny; guest previously banned → auto-deny  
**Approvals:** Warden  
**Notifications:** Student, Guest, Night guard (expected guest list)  
**Failure Handling:** Guest no checkout → student penalty workflow (outside VMS)  
**Success Metrics:** 100% warden-approved overnight stays logged  

---

## WF-19: Taxi / Cab Pickup

**Actors:** Student/faculty, Cab driver, Guard  
**Trigger:** Cab called to campus  

**Steps:**
1. Host generates pickup pass with vehicle number (optional), valid 30 min
2. Driver shows pass OR host OTP at gate
3. Guard validates; directs to waiting zone
4. Dwell timer: 15 min free, then alert
5. Exit on departure

**Exceptions:** Wrong vehicle → host re-confirms via app push  
**Approvals:** Host-generated pass (auto)  
**Notifications:** Host (driver arrived), Driver (SMS gate instructions)  
**Failure Handling:** Uber pool unknown driver → OTP required  
**Success Metrics:** Average cab gate time < 5 min  

---

## WF-20: Lost Visitor / No Appointment

**Actors:** Visitor, Guard, Admin pavilion staff  
**Trigger:** Walk-in without QR  

**Steps:**
1. Guard directs to help pavilion tablet/kiosk
2. Visitor enters purpose + host name/department
3. System searches hosts; sends approval request
4. Visitor waits in holding area (tracked as PendingOnCampus edge case — pre-entry)
5. On approval → QR issued on spot; entry logged
6. If denied → exit or re-route

**Exceptions:** Cannot identify host → admin assist; suspicious behavior → CSO  
**Approvals:** Identified host  
**Notifications:** Host (urgent approve request)  
**Failure Handling:** Host timeout → admin callback protocol  
**Success Metrics:** Walk-in resolution < 15 min median  

---

## WF-21: Blacklisted Visitor Attempt

**Actors:** System, Guard, CSO  
**Trigger:** Aadhaar/phone/name matches blacklist  

**Steps:**
1. Registration or gate scan triggers watchlist algorithm
2. Hard stop with generic message to visitor ("Registration could not be completed")
3. Guard discreet alert with CSO escalation
4. CSO decides: confirm deny, override with Director approval, or detain protocol
5. Incident report auto-generated

**Exceptions:** False positive (same name) → CSO manual verify with secondary ID  
**Approvals:** CSO override requires Director co-approval + written reason  
**Notifications:** CSO immediately; Guard (silent alert)  
**Failure Handling:** Offline blacklist → cached list; unknown → proceed with photo + flag  
**Success Metrics:** 100% blacklist hits logged; false positive < 1%  

---

## WF-22: Expired Approval / Pass

**Actors:** Visitor, Guard, Host  
**Trigger:** QR scanned outside validity window  

**Steps:**
1. System shows EXPIRED with reason (time, date, revoked)
2. Guard options: contact host, send renewal request, deny entry
3. Host can quick-extend if within policy (1-click extension + audit)
4. Warden/CSO extension for hostel late cases

**Exceptions:** System clock drift → NTP enforced on devices  
**Approvals:** Host (short extension); Warden (hostel)  
**Notifications:** Host (extension request)  
**Failure Handling:** Host unreachable → deny (default secure)  
**Success Metrics:** Extension requests resolved < 5 min  

---

## WF-23: Duplicate Identity / Pass Sharing

**Actors:** System, Guard, CSO  
**Trigger:** Same QR scanned simultaneously at two gates OR face mismatch  

**Steps:**
1. Anti-passback: second scan within 5 min at different gate → alert
2. Guard holds visitor; CSO notified
3. Photo compare at gate (guard visual or future face match)
4. Revoke pass; host notified
5. Repeat offense → watchlist consideration

**Exceptions:** Legitimate (couple sharing phone) → host confirm  
**Approvals:** CSO for reinstatement  
**Notifications:** Host, CSO  
**Failure Handling:** —  
**Success Metrics:** Pass sharing incidents detected > 95%  

---

## WF-24: Tailgating Detection

**Actors:** Guard, CCTV (future), CSO  
**Trigger:** Single scan multiple persons OR turnstile anomaly  

**Steps:**
1. Guard protocol: one scan one person (training)
2. Future: turnstile / CCTV AI count
3. Incident log if tailgate suspected
4. CSO review CCTV bookmark

**Exceptions:** Parent with minor child → guard manual allow  
**Approvals:** Guard discretion with log  
**Notifications:** CSO (repeat gate tailgate alerts)  
**Failure Handling:** Manual headcount at high security events  
**Success Metrics:** Tailgate incidents reduced 50% YoY  

---

## WF-25: Gate Device Failure / Offline Mode

**Actors:** Guard, IT, CSO  
**Trigger:** Network down / tablet dead / power failure  

**Steps:**
1. Guard switches to offline mode (pre-synced roster + blacklist)
2. Manual paper backup last resort with sequential numbered forms
3. Entries logged locally; timestamp preserved
4. On reconnect: auto-sync with conflict resolution (server wins on duplicate)
5. CSO daily audit of offline periods

**Exceptions:** Extended outage > 4 hrs → CSO may reduce gates to controlled single entry  
**Approvals:** CSO (extended manual mode)  
**Notifications:** IT (device alert), CSO (offline gate)  
**Failure Handling:** Sync conflict → manual review queue  
**Success Metrics:** Zero data loss; sync within 15 min of restore  

---

## WF-26: Vehicle Without Registration / Vehicle Swap

**Actors:** Visitor, Guard, Host  
**Trigger:** Vehicle at gate not matching pre-reg  

**Steps:**
1. Guard logs actual vehicle number via ANPR manual entry
2. Host confirms vehicle change via push notification
3. Parking allocation updated; original vehicle flagged if swap suspicious
4. Exit: ANPR match OR guard visual

**Exceptions:** Rental car → visitor declares at reg  
**Approvals:** Host confirm for mismatch  
**Notifications:** Host (vehicle mismatch)  
**Failure Handling:** Host deny → turn away vehicle  
**Success Metrics:** 100% vehicles logged for parking zone visits  

---

## WF-27: Admissions Day (Parent + Candidate)

**Actors:** Admissions team, Candidates, Parents, Guards  
**Trigger:** CAP/interview day  

**Steps:**
1. Admit card number validates registration
2. Batch pass for candidate + 1–2 parents linked
3. Dedicated admission gate; throttling queue
4. Zone: admission block + designated waiting only
5. Daily refresh for multi-day process

**Exceptions:** Extra family member → admissions desk override token  
**Approvals:** Admissions auto via admit card  
**Notifications:** Admissions dashboard (live queue)  
**Failure Handling:** Admit card not found → help desk  
**Success Metrics:** 200 families/day per gate  

---

## WF-28: Manual Override (Security Exception)

**Actors:** Guard, CSO, Director (L3)  
**Trigger:** Legitimate entry when system denies erroneously  

**Steps:**
1. Guard initiates override with photo, reason, visitor ID
2. CSO real-time approval required (PIN/biometric on guard app)
3. L3 override (Director delegate) for blacklist edge cases only
4. Immutable audit log with before/after state
5. Post-incident review mandatory within 48 hrs

**Exceptions:** Override without CSO → guard disciplinary + system lock  
**Approvals:** CSO (L2); Director delegate (L3)  
**Notifications:** CSO (all overrides), Audit team (weekly digest)  
**Failure Handling:** CSO unavailable → deputy chain pre-configured  
**Success Metrics:** Override rate < 0.5% of entries; 100% reviewed  

---

# 9. Feature List & Roadmap

## 9.1 Core MVP (Phase 1 — Months 1–4)

| ID | Feature | Description |
|----|---------|-------------|
| F-01 | Host invitation portal | Web/mobile for faculty, staff, students to invite visitors |
| F-02 | Visitor self-registration | Mobile web form with photo upload + consent |
| F-03 | Multi-level approval engine | Configurable routing by visitor type, zone, time |
| F-04 | QR gate pass | Time/zone-bound encrypted QR |
| F-05 | Guard tablet app | Scan, verify, manual entry, override request |
| F-06 | Gate entry/exit logging | Immutable timestamped events |
| F-07 | Role-based access control | Admin, CSO, Guard, Host, Approver roles |
| F-08 | Watchlist / blacklist | Block on match; CSO alert |
| F-09 | SMS notifications | Approval status, QR link, reminders |
| F-10 | Email notifications | For corporate/academic visitors |
| F-11 | Basic admin dashboard | Today's visitors, pending approvals, gate status |
| F-12 | Audit log | All state changes with actor + timestamp |
| F-13 | Offline gate mode | Cached approvals + sync |
| F-14 | Manual override workflow | CSO-approved exceptions |
| F-15 | Visitor type taxonomy | 20+ pre-configured IIML visitor categories |
| F-16 | Zone management | Gate-to-zone mapping; pass scoping |
| F-17 | Basic reports | Daily entry/exit, pending approvals, denials |
| F-18 | Emergency fast-track | One-tap ambulance/police/fire entry |
| F-19 | OTP verification | Phone verification for hosts and visitors |
| F-20 | Consent capture | Privacy policy + purpose limitation |

## 9.2 V2 (Phase 2 — Months 5–8)

| ID | Feature | Description |
|----|---------|-------------|
| F-21 | WhatsApp Business API | Approval links, QR delivery, status updates |
| F-22 | Recurring vendor profiles | Contract-linked worker rosters |
| F-23 | Event/batch module | Bulk CSV upload, batch QR, live attendance |
| F-24 | Parking allocation | Slot assignment, vehicle registration, ANPR-ready |
| F-25 | OCR ID extraction | Aadhaar/passport field auto-fill |
| F-26 | Warden dashboard | Hostel-specific guest queue |
| F-27 | Placement cell integration | Interview schedules, recruiter portal |
| F-28 | Executive ed batch passes | Program-duration access |
| F-29 | Delivery workflow | OTP/order ID validation for food/courier |
| F-30 | Campus map (visitor) | Interactive map with destination pin |
| F-31 | Visitor badge printing | Photo badge at gate kiosk |
| F-32 | Overstay alerts | Automated host + guard notifications |
| F-33 | Escalation engine | Timeout-based approver escalation |
| F-34 | CSO live dashboard | Real-time occupancy, gate throughput |
| F-35 | Emergency lockdown | Suspend passes; open gates for egress |
| F-36 | Hindi + English UI | Bilingual visitor and guard interfaces |
| F-37 | Kiosk mode | Self-service walk-in pavilion registration |
| F-38 | Anti-passback | Duplicate scan detection |
| F-39 | Student database sync | Read-only student/faculty directory |
| F-40 | API gateway | REST APIs for integrations |

## 9.3 V3 (Phase 3 — Months 9–14)

| ID | Feature | Description |
|----|---------|-------------|
| F-41 | Analytics platform | Traffic patterns, peak prediction, funnel analysis |
| F-42 | ANPR / vehicle recognition | Camera integration at vehicle gates |
| F-43 | Face match (optional) | Photo at reg vs gate cam — opt-in, consent-gated |
| F-44 | CCTV integration | Bookmark incidents; clip linkage |
| F-45 | Biometric integration | Existing campus biometric for staff merge |
| F-46 | ERP/finance integration | Vendor payment status ↔ access |
| F-47 | Mess integration | Meal eligibility for exec ed passes |
| F-48 | Guest house PMS link | Room assignment ↔ visitor pass |
| F-49 | Advanced watchlist ML | Fraud pattern detection |
| F-50 | Visitor feedback (CSAT) | Post-visit micro-survey |
| F-51 | Digital signature capture | NDA/ safety induction on tablet |
| F-52 | Occupancy heatmap | Live campus zone density |
| F-53 | Mobile app (native) | Host + visitor iOS/Android |
| F-54 | Recruiter self-service portal | Company manages own candidate lists |
| F-55 | Alumni office module | Alumni event registration |
| F-56 | Data retention automation | Anonymize/archive per policy |
| F-57 | GDPR-style privacy portal | Visitor data export/deletion requests |
| F-58 | Custom report builder | Admin-defined exports |
| F-59 | SSO integration | Institute LDAP/SAML for staff/faculty |
| F-60 | Multi-gate queue management | Throttle + expected wait display |

## 9.4 Future Roadmap (Phase 4+)

| ID | Feature | Description |
|----|---------|-------------|
| F-61 | AI document verification | Fake Aadhaar detection |
| F-62 | Predictive traffic AI | Pre-position guards for known peaks |
| F-63 | Turnstile integration | Physical access control hardware |
| F-64 | Drone no-fly zone linkage | Media/event security |
| F-65 | Parent app (longitudinal) | Repeat visit simplified reg |
| F-66 | Blockchain audit trail | Tamper-proof log for legal evidence |
| F-67 | Integration with national DigiLocker | Pull verified ID docs |
| F-68 | Chatbot visitor assistant | WhatsApp AI for FAQs |
| F-69 | Carbon footprint tracker | Vehicle entry sustainability report |
| F-70 | Unified IIM campus network | Shared VMS across IIM locations |

---

# 10. Information Architecture

## 10.1 Entity Relationship Overview

```mermaid
erDiagram
    PERSON ||--o{ VISIT : hosts
    PERSON ||--o{ VISIT : approves
    VISITOR ||--|| VISIT : has
    VISIT ||--|| GATE_PASS : generates
    VISIT ||--o{ VISIT_EVENT : logs
    VISIT }o--|| VISITOR_TYPE : classified
    VISIT }o--|| ZONE : scoped_to
    GATE_PASS ||--o{ SCAN_EVENT : scanned_at
    GATE ||--o{ SCAN_EVENT : occurs_at
    GATE }o--|| ZONE : controls
    VENDOR_CONTRACT ||--o{ VENDOR_WORKER : includes
    VENDOR_WORKER ||--o{ VISIT : recurring
    EVENT ||--o{ VISIT : batch
    WATCHLIST_ENTRY ||--o{ WATCHLIST_HIT : triggers
    VISITOR ||--o{ WATCHLIST_HIT : matched
    USER ||--|| ROLE : has
    USER ||--o{ APPROVAL : performs
    VEHICLE ||--o| VISIT : optional
    PARKING_SLOT ||--o| VISIT : allocated
```

## 10.2 Core Entities

| Entity | Description | Key Attributes |
|--------|-------------|----------------|
| **Person** | Institute member (student, faculty, staff) | person_id, type, dept, hostel, phone, email, status |
| **Visitor** | External person | visitor_id, name, phone, aadhaar_hash, photo_url, consent_ts |
| **Visit** | Single visit instance | visit_id, status, purpose, host_id, approver_id, valid_from, valid_to |
| **GatePass** | Access credential | pass_id, qr_token, status, zone_ids[], vehicle_id |
| **ScanEvent** | Entry/exit record | event_id, gate_id, direction, timestamp, guard_id, offline_flag |
| **Gate** | Physical entry point | gate_id, name, type, zone_id, device_id, offline_status |
| **Zone** | Access area | zone_id, name, parent_zone, restrictions |
| **VisitorType** | Category config | type_id, name, approval_chain, doc_requirements, time_rules |
| **Approval** | Approval decision | approval_id, visit_id, approver_id, decision, reason, ts |
| **VendorContract** | Recurring vendor | contract_id, company, zones, valid_dates, worker_cap |
| **Event** | Batch occasion | event_id, name, type, date_range, gate_assignment |
| **WatchlistEntry** | Block/flag list | entry_id, match_fields, severity, reason |
| **Vehicle** | Registered vehicle | vehicle_id, plate_number, type, owner_visitor_id |
| **ParkingSlot** | Parking inventory | slot_id, zone, status, allocated_visit_id |
| **User** | System user account | user_id, person_id, role_ids, mfa_enabled |
| **AuditLog** | Immutable audit | log_id, entity, action, actor, before, after, ts |
| **Notification** | Message record | notif_id, channel, recipient, status, template |
| **Override** | Manual exception | override_id, visit_id, guard_id, cso_id, reason |

## 10.3 Master Data

- Gates and zone hierarchy
- Visitor type catalog (IIML-specific)
- Approval chain rules matrix
- Institute calendar (holidays, exam periods, placement season)
- Document type requirements per visitor type
- SMS/email templates
- Parking inventory
- Warden-to-hostel mapping
- Department directory
- Emergency contact tree

## 10.4 Transaction Data

- Visit records and state transitions
- Scan events (entry/exit)
- Approvals and rejections
- Notifications sent
- Override requests
- Watchlist hits
- Offline sync batches
- Feedback responses

## 10.5 Audit Data

- All entity mutations (who, what, when, before/after JSON)
- Override justifications with CSO approval
- Blacklist access attempts
- System admin actions
- Data export/deletion requests
- Login/authentication events

## 10.6 Roles & Permissions Matrix

| Permission | Guard | Host | Warden | Approver | Placement | CSO | Admin | Super Admin |
|------------|-------|------|--------|----------|-----------|-----|-------|-------------|
| Scan gate pass | ✓ | — | — | — | — | ✓ | — | ✓ |
| Create invitation | — | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Approve visit | — | ✓* | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| View all visits | — | Own | Hostel | Dept | Placement | ✓ | ✓ | ✓ |
| Manage watchlist | — | — | — | — | — | ✓ | — | ✓ |
| Emergency lockdown | — | — | — | — | — | ✓ | — | ✓ |
| Manual override | ✓** | — | — | — | — | Approve | — | ✓ |
| Reports | Gate | — | Hostel | Dept | ✓ | ✓ | ✓ | ✓ |
| System config | — | — | — | — | — | — | ✓ | ✓ |
| Vendor contracts | — | — | — | — | — | View | ✓ | ✓ |
| Event batch upload | — | — | — | — | ✓ | ✓ | ✓ | ✓ |

*Host approves own guests only  
**Guard initiates; CSO approves

## 10.7 Visit Status Values

`DRAFT | PENDING_APPROVAL | APPROVED | REJECTED | EXPIRED | CANCELLED | ACTIVE | CHECKED_IN | OVERSTAY | EXITED | COMPLETED | NO_SHOW | DENIED | EMERGENCY_HOLD | ARCHIVED`

## 10.8 GatePass Status Values

`ISSUED | VALID | SCANNED_ENTRY | IN_CAMPUS | SCANNED_EXIT | CLOSED | EXPIRED | REVOKED | SUSPENDED`

---

# 11. User Stories

## 11.1 Security Guard

### US-G-01
**As a** security guard  
**I want** to scan a visitor's QR code and instantly see approval status, photo, zone, and validity  
**So that** I can make fast, confident entry decisions without calling hosts  

**Acceptance Criteria:**
- Scan-to-result in < 3 seconds on 4G
- Display: photo, name, host, zones (color-coded), valid times, visitor type
- Green/amber/red status with explicit action (Allow / Deny / Escalate)
- Audio + haptic feedback on scan result
- Works offline with last-synced data (< 24 hrs)

**Edge Cases:** Expired pass shows extension option; blacklist shows silent CSO alert; damaged QR → manual ID lookup

---

### US-G-02
**As a** security guard  
**I want** to log an emergency medical entry in one tap  
**So that** ambulances are never delayed at the gate  

**Acceptance Criteria:**
- Emergency button accessible from any screen without login refresh
- Barrier open command sent within 2 seconds
- CSO + all gates notified automatically
- Entry logged with timestamp even in offline mode

**Edge Cases:** False alarm → cancel with reason; double emergency tap → confirmation dialog

---

### US-G-03
**As a** security guard  
**I want** to request a CSO-approved override when the system incorrectly denies a legitimate visitor  
**So that** I can resolve edge cases without breaking protocol  

**Acceptance Criteria:**
- Override form: photo capture, reason dropdown + free text, visitor ID
- CSO push notification with 5-min SLA alert
- Pass activates only after CSO PIN approval
- Immutable audit entry

**Edge Cases:** CSO timeout → deputy chain; offline → deny by default (no override)

---

## 11.2 Faculty Host

### US-F-01
**As a** faculty member  
**I want** to invite a guest speaker via email/phone and have them receive a gate pass automatically  
**So that** I don't spend time coordinating with security during my lecture  

**Acceptance Criteria:**
- Invite in < 60 seconds: name, email, phone, date, time, location
- Guest receives SMS + email with QR within 1 min of my submission
- I receive notification when guest enters/exits campus
- Calendar integration optional (ICS download)

**Edge Cases:** Guest email bounce → SMS fallback; duplicate invite same day → merge visits

---

### US-F-02
**As a** faculty member  
**I want** to approve or reject visitor requests from my phone between classes  
**So that** visitors aren't kept waiting at the gate  

**Acceptance Criteria:**
- Push notification with one-tap approve/reject
- Reject requires reason (dropdown)
- Approve generates pass immediately
- Pending queue visible in app

**Edge Cases:** Delegate approval to department admin; auto-approve for whitelisted repeat collaborators (V2)

---

## 11.3 Student Host

### US-S-01
**As a** PGP student  
**I want** to pre-register my parents' visit and get warden approval before they travel  
**So that** my parents aren't stuck at the gate when they arrive  

**Acceptance Criteria:**
- Form: visitor details, relationship, arrival date/time, vehicle optional
- Routes to warden if overnight or > 4 hrs
- Share QR via WhatsApp to parent
- Shows approval status timeline

**Edge Cases:** Warden rejection → reason shown; parent name mismatch with Aadhaar → flag for guard verify

---

### US-S-02
**As a** hostel student  
**I want** to register an overnight guest with warden oversight  
**So that** I comply with hostel policy without paper forms  

**Acceptance Criteria:**
- Gender policy attestation checkbox
- Warden approval mandatory before pass issued
- Pass shows common-area-only restriction
- Auto-reminder to guest for checkout time

**Edge Cases:** Student with prior violation → warden manual review; guest on informal blacklist → deny with CSO notify

---

## 11.4 Parent Visitor

### US-V-01
**As a** parent visiting my child  
**I want** to complete registration on my phone in Hindi and receive a clear QR pass with gate directions  
**So that** I arrive confidently without depending on my child at the gate  

**Acceptance Criteria:**
- Hindi/English toggle on all screens
- Registration completable in < 5 min with Aadhaar photo upload
- QR pass shows: gate name, map link, parking instructions, valid times
- SMS reminder 2 hours before validity window

**Edge Cases:** No smartphone → student completes on behalf; poor connectivity → SMS-only QR link

---

## 11.5 Placement Recruiter

### US-R-01
**As a** placement recruiter  
**I want** to upload a CSV of interview candidates and generate passes for a recruitment day  
**So that** 50+ candidates don't queue individually at the gate  

**Acceptance Criteria:**
- CSV template: name, email, phone, slot time
- Bulk QR generation with company branding optional
- Live dashboard: expected vs arrived
- Export check-in report post-event

**Edge Cases:** Walk-in candidate → recruiter adds via mobile; slot overrun → grace period configurable

---

## 11.6 Recurring Vendor

### US-VD-01
**As an** estate office administrator  
**I want** to register annual contract vendors with authorized worker rosters  
**So that** maintenance workers enter quickly without daily re-registration  

**Acceptance Criteria:**
- Contract: company, dates, zones, max workers, authorized vehicle plates
- Add/remove workers from roster with instant effect
- Expiry alerts at 30/7/1 days
- Guard scan shows contract status badge

**Edge Cases:** Worker removed mid-day → next scan denies; contract renewal gap → grace period configurable (0 days default)

---

## 11.7 Delivery Agent

### US-D-01
**As a** Swiggy delivery agent  
**I want** to verify my delivery at the gate using an order OTP quickly  
**So that** I can complete more deliveries without long waits  

**Acceptance Criteria:**
- OTP or order ID entry on guard tablet (< 30 sec)
- Valid order shows hostel/building drop zone
- Invalid order → deny with clear message
- 15-min dwell timer starts on entry

**Edge Cases:** Customer unreachable → guard protocol message; wrong campus address → redirect

---

## 11.8 CSO (Chief Security Officer)

### US-CSO-01
**As the** CSO  
**I want** a real-time dashboard of campus occupancy by zone and gate throughput  
**So that** I can respond to crowding and security incidents proactively  

**Acceptance Criteria:**
- Live count: visitors inside by zone, by type
- Gate throughput chart (entries/hr)
- Alert thresholds configurable (crowd, overstay spike, blacklist hit)
- One-click emergency lockdown with confirmation

**Edge Cases:** Dashboard lag < 30 sec; lockdown reversible with audit

---

### US-CSO-02
**As the** CSO  
**I want** to manage watchlists and review all override requests  
**So that** security policy is enforced with full accountability  

**Acceptance Criteria:**
- Add/edit watchlist with match rules (phone, aadhaar hash, name fuzzy)
- Override queue with approve/reject and mandatory reason
- Weekly audit report auto-generated
- Blacklist hit instant mobile alert

**Edge Cases:** False positive resolution workflow; expired watchlist auto-archive

---

## 11.9 Warden

### US-W-01
**As a** hostel warden  
**I want** a queue of pending guest requests for my hostel with student history  
**So that** I can approve responsibly based on policy  

**Acceptance Criteria:**
- Filter by date, urgency, overnight flag
- Student violation flags visible (from student affairs integration future)
- Bulk approve for parents' weekend (same family pattern)
- Deny with reason notified to student + visitor

**Edge Cases:** Same guest multiple weekends → streamlined re-approval; emergency parent visit → fast-track button

---

## 11.10 Executive Education Coordinator

### US-EE-01
**As an** executive education coordinator  
**I want** to upload a program roster and auto-issue multi-day passes  
**So that** 80 MDP participants check in smoothly on day one  

**Acceptance Criteria:**
- Roster CSV with program ID, stay dates, meal plan flag
- Batch QR email to participants
- Guest house room linkage field
- Program-scoped zone access auto-configured

**Edge Cases:** Dropout mid-program → revoke pass; extended stay → coordinator extension

---

## 11.11 System Administrator

### US-A-01
**As a** system administrator  
**I want** to configure visitor types, approval chains, and gate-zone mappings without code changes  
**So that** policy changes reflect immediately across campus  

**Acceptance Criteria:**
- Admin UI for visitor type CRUD
- Approval chain builder: role, timeout, escalation
- Gate-zone drag-drop mapping
- Changes effective within 5 min; audit logged

**Edge Cases:** Invalid chain (no approver) → validation error; rollback to previous config version

---

## 11.12 Walk-in Visitor

### US-WI-01
**As a** walk-in visitor without prior registration  
**I want** to register at a kiosk with help from security staff  
**So that** I can still meet my host without being turned away immediately  

**Acceptance Criteria:**
- Kiosk: purpose, host search by name/dept, ID upload
- Approval request sent to host; visitor waits in holding area
- Estimated wait time displayed
- QR issued on approval without re-queue at gate

**Edge Cases:** Host not found → admin assist; suspicious profile → CSO flag

---

## 11.13 Emergency Services

### US-EM-01
**As an** ambulance driver (via guard)  
**I want** immediate gate entry without paperwork  
**So that** medical emergencies aren't delayed  

**Acceptance Criteria:**
- Guard emergency flow completes in < 10 seconds
- No visitor registration required
- Vehicle number optional capture
- Medical block notified automatically

**Edge Cases:** Multiple simultaneous emergencies → all logged separately

---

## 11.14 Alumni Office

### US-AL-01
**As an** alumni relations officer  
**I want** to manage alumni event registrations with batch passes  
**So that** reunion attendees enter without individual faculty sponsorship  

**Acceptance Criteria:**
- Event module with alumni ID verification
- Walk-in alumni desk mode at gate
- Zone restricted to event venues + food court
- Attendance report for engagement metrics

**Edge Cases:** Non-alumni companion → companion pass linked to alumni sponsor

---

# 12. Wireframe Descriptions

## 12.1 Public Landing Page (vms.iiml.ac.in)

**Purpose:** Entry point for visitors, hosts, and staff.

**Layout:**
- Header: IIM Lucknow logo, language toggle (EN/HI), login button
- Hero: "Welcome to IIM Lucknow" + three CTAs: "I'm a Visitor", "I'm expecting someone", "Staff Login"
- Section: How it works (3 steps: Register → Approve → Scan)
- Section: Gate locations map thumbnail
- Section: FAQs (documents needed, timings, parking)
- Footer: Privacy policy, contact security desk, emergency number

**Mobile:** Stacked CTAs; sticky "Register Visit" button

---

## 12.2 Visitor Self-Registration (Mobile Web)

**Screens:**
1. **Invite validation:** Token from SMS → shows host name, visit purpose (read-only)
2. **Personal details:** Name, phone (OTP verified), email optional
3. **ID upload:** Aadhaar front/back or passport; OCR auto-fill with edit
4. **Photo capture:** Selfie with liveness hint (face in oval)
5. **Consent:** Checkbox with expandable privacy policy; purpose limitation statement
6. **Vehicle (optional):** Plate number, type
7. **Confirmation:** Summary + submit → pending/approved status page
8. **Pass view:** QR code large, valid times, gate name, "Add to Wallet" + map link

**Error states:** OCR fail → manual entry; photo blur → retake prompt

---

## 12.3 Host Portal — Invite Visitor

**Layout:** Sidebar nav (My Invites, Pending, Approved, History)

**Main panel:**
- Quick invite form: visitor name, phone, email, visitor type dropdown, date/time picker, zone selector (pre-filtered by host type), purpose text
- Advanced: vehicle, escort required, recurring (V2)
- Submit → success toast + share link buttons (WhatsApp, copy link)

**Pending queue:** Cards with visitor name, time, status badge, approve/reject for delegated requests

---

## 12.4 Host Mobile — Approval Notification

**Layout:** Full-screen card
- Visitor photo + name
- Purpose, date/time, zone
- Host message from visitor (if any)
- Three buttons: Approve (green), Reject (red), Call Visitor
- Reject expands reason picker

---

## 12.5 Guard App — Home

**Device:** Rugged tablet, landscape preferred

**Layout:**
- Top bar: Gate name, online/offline indicator, shift guard name, emergency button (red, always visible)
- Main: Large QR scanner viewport (60% screen)
- Below scanner: Manual entry search (phone, pass ID, name)
- Right panel: Today's expected visitors count; last 5 scans with status
- Bottom nav: Scan | Expected | Walk-in | Emergency | Settings

**Scan result modal:**
- Full-screen green/red; photo, name, host, zones, valid until
- Actions: Allow Entry | Deny | Request Override | Print Badge

---

## 12.6 Guard App — Emergency Screen

**Layout:**
- Four large buttons: Medical | Fire | Police | Drill
- Confirm dialog with countdown cancel
- Active emergency banner across all screens until cleared
- Log of today's emergency activations

---

## 12.7 Guard App — Walk-in Registration

**Layout:**
- Tablet kiosk mode OR guard-assisted
- Host search with autocomplete (name, dept, phone)
- Visitor ID capture
- "Send approval request" → shows waiting timer
- Approved → display QR for guard to scan (same device flow)

---

## 12.8 Warden Dashboard

**Layout:**
- Hostel selector (if multi-hostel warden)
- Tabs: Pending | Approved Today | Overstay Alerts | Guest History
- Pending table: student name, visitor name, date, overnight flag, quick approve/deny
- Student detail drawer: past guest history, flags

---

## 12.9 CSO Security Dashboard

**Layout:**
- Full-screen NOC-style dark theme
- Top KPIs: Visitors inside | Entries today | Exits today | Pending approvals | Active emergencies
- Map: Campus zones heatmap (occupancy color scale)
- Gate panels: each gate with throughput sparkline + status
- Alert feed: blacklist hits, overrides, overstays, offline gates
- Emergency lockdown button (protected by MFA)

---

## 12.10 Admin Dashboard

**Layout:**
- Left nav: Dashboard, Visitor Types, Gates & Zones, Users & Roles, Vendors, Events, Reports, Settings, Audit Log
- Main dashboard widgets: system health, user count, sync status, storage
- Config screens use form wizards with preview of approval chain

---

## 12.11 Placement Cell — Event Manager

**Layout:**
- Create event wizard: company, date, gate assignment, CSV upload
- Live event screen: progress bar (arrived/expected), candidate list with check-in status
- Export buttons: PDF summary, CSV log

---

## 12.12 Reports Module

**Layout:**
- Report catalog: Daily gate log, Approval SLA, Denial reasons, Vendor access, Event attendance, CSO incident, Audit export
- Filters: date range, gate, zone, visitor type, host dept
- Preview table + Export (PDF, CSV, scheduled email)

---

## 12.13 Analytics Dashboard (V3)

**Layout:**
- Time range selector
- Charts: entries by hour/day, visitor type mix, approval funnel, gate comparison, CSAT trend
- Predicted peak overlay (V3 ML)
- Drill-down to individual visit records (permission-gated)

---

## 12.14 Emergency Lockdown Screen (CSO)

**Layout:**
- Red full-screen confirmation: "Activate campus lockdown?"
- Options: Suspend all passes | Open all gates for egress | Notify all active visitors
- Active lockdown status with timer + lift button (MFA required)

---

## 12.15 Visitor Pass (QR Screen)

**Layout:**
- IIM Lucknow header + pass ID
- QR code (center, 50% width)
- Visitor photo + name
- Valid: date/time range
- Gate: name + map pin link
- Host: name + dept
- Zones: badge list
- Footer: "Show this at gate" + emergency contact

---

# 13. Non-Functional Requirements

## 13.1 Performance

| Requirement | Target |
|-------------|--------|
| QR scan-to-result | < 3 sec (p95) |
| API response time | < 500 ms (p95) for read; < 1s for write |
| Dashboard load | < 5 sec on 10 Mbps |
| Bulk QR generation (500) | < 2 min |
| Concurrent gate scans | 50/sec system-wide without degradation |
| Offline sync batch | 1000 records in < 30 sec on reconnect |

## 13.2 Availability & Reliability

| Requirement | Target |
|-------------|--------|
| System uptime | 99.5% (excl. planned maintenance) |
| Planned maintenance window | Sunday 2–4 AM IST max |
| RPO (Recovery Point Objective) | ≤ 15 min |
| RTO (Recovery Time Objective) | ≤ 4 hrs |
| Gate offline tolerance | Full entry/exit for 24 hrs cached |

## 13.3 Scalability

- Support 10,000 visits/day (convocation peak)
- Horizontal scaling for API and notification workers
- Database partitioning by visit date for archival
- CDN for static assets and QR validation edge cache (future)

## 13.4 Security

| Requirement | Implementation |
|-------------|----------------|
| Encryption in transit | TLS 1.3 everywhere |
| Encryption at rest | AES-256 for PII fields; Aadhaar stored as hash + last-4 only |
| Authentication | MFA for CSO, Admin; SSO for staff (V3) |
| Authorization | RBAC + attribute-based zone checks |
| QR security | Signed JWT, single-use option for high-security events |
| Session management | 30-min idle timeout (admin); 12-hr shift session (guard) |
| Penetration testing | Annual third-party pentest |
| OWASP | Top 10 mitigations mandatory |
| Secrets management | Vault/KMS; no secrets in code |
| Rate limiting | OTP, login, registration endpoints |

## 13.5 Privacy & Compliance

- **DPDP Act 2023 (India) alignment:** Consent, purpose limitation, data minimization
- Aadhaar handling: never store full number in plain text; use UIDAI-compliant tokenization where applicable
- Retention: visit records 3 years; PII anonymized after retention unless legal hold
- Visitor rights: data export and deletion request portal (V3)
- Institute privacy policy linked at every consent point
- Role-based PII visibility (guard sees photo; not full Aadhaar)

## 13.6 Accessibility

- WCAG 2.1 AA for visitor web and kiosk
- Hindi screen reader compatibility
- High contrast mode for guard app (outdoor sunlight)
- Minimum touch target 48dp on guard tablet

## 13.7 Localization

- MVP: English; V2: Hindi full translation
- Date/time: IST; 12/24 hr configurable
- SMS templates in Hindi and English based on visitor preference

## 13.8 Offline Capability

- Guard app: SQLite local store; sync queue with conflict resolution
- Pre-sync: next 24 hrs expected visitors + full blacklist + recurring vendors
- Offline entries tagged; CSO dashboard shows offline gate indicator
- Manual paper backup protocol documented for > 4 hr outage

## 13.9 Auditability

- Append-only audit log (WORM storage or hash chain)
- No hard delete of visit records; soft delete + anonymization only
- All overrides, lockdowns, config changes logged with actor identity
- Exportable audit package for legal/compliance requests

## 13.10 Maintainability

- Modular microservices or well-bounded monolith modules
- 80% unit test coverage on business logic
- API versioning (/v1/)
- Feature flags for phased rollout
- Documentation: OpenAPI spec, runbooks, guard SOPs

## 13.11 Monitoring & Logging

- APM on all API endpoints
- Alerting: uptime, error rate, sync failures, offline gates > 30 min
- Structured JSON logs with correlation IDs
- Security SIEM integration for auth failures, blacklist hits, override spikes

## 13.12 Disaster Recovery

- Primary DC on-campus; warm standby off-campus (city DR site)
- Daily encrypted backups; weekly restore drill
- DNS failover for visitor-facing registration
- Gate offline mode as last-resort business continuity

---

# 14. Devil's Advocate Analysis & System Hardening

## 14.1 Round 1 — Why This PRD Would Fail

### Weaknesses Identified

| Category | Failure Mode |
|----------|--------------|
| **Operational** | Guards revert to manual during convocation crush; system abandoned |
| **Adoption** | Faculty don't install app; approvals bottleneck worse than phone |
| **Technical** | Campus network fails; offline sync conflicts lose data |
| **Security** | QR screenshots shared; tailgating undetected; fake Aadhaar |
| **Privacy** | Student guest data leaked; faculty colony visitors exposed |
| **UX** | Hindi-poor parents abandon registration; 40% drop-off |
| **Compliance** | Aadhaar storage violates UIDAI; DPDP consent insufficient |
| **Scalability** | Convocation 5000 simultaneous scans crash API |
| **Fraud** | Recruiter bulk CSV with fake candidates for campus access |
| **Abuse** | Student creates fake guest passes for unauthorized persons |
| **Edge cases** | Power failure at all gates simultaneously |
| **Stakeholder gap** | Mess workers, bus drivers, temporary exam staff under-specified |
| **Process** | Warden approval SLA undefined on weekends |
| **Integration** | Student database stale; wrong hostel routing |

### Round 1 Redesign Responses

1. **Convocation mode:** Pre-sync all passes 72 hrs prior; dedicated read-replica; gate throttle with expected wait SMS; screenshot-resistant rotating QR (15-min refresh)
2. **Faculty adoption:** WhatsApp approval links (no app install); email one-click approve; SMS fallback
3. **Offline-first guard app:** Mandatory drill monthly; paper backup only after 4 hr; conflict resolution server-wins with review queue
4. **Anti-fraud:** Aadhaar hash match uniqueness; anti-passback; spot face check protocol for events; recruiter CSV domain verification
5. **Privacy:** Field-level encryption; warden sees hostel only; faculty colony visits CSO-notify only (not public log)
6. **UX:** Hindi default for visitor SMS links based on phone locale; phone support helpline on failed registration
7. **Compliance:** Store Aadhaar hash only; OCR discard raw image after extraction; consent version tracking
8. **Scalability:** Event mode horizontal pod autoscaling; CDN edge QR validation
9. **Weekend SLA:** Warden on-call rotation with 2-hr SLA; auto-escalate to chief warden

---

## 14.2 Round 2 — Why the Redesign Still Fails

### Second-Round Critique

| Category | Remaining Failure Mode |
|----------|------------------------|
| **Rotating QR** | Elderly visitors confused when QR expires mid-queue |
| **WhatsApp approval** | Faculty forward messages; unauthorized approval |
| **Server-wins sync** | Legitimate offline entries deleted → guard blamed |
| **Face check spot audit** | Guards skip; no enforcement |
| **Hash-only Aadhaar** | Cannot verify against physical card at gate |
| **Event autoscale** | Cold start latency first 10 min of convocation |
| **Delivery OTP** | Students share OTP with non-delivery persons |
| **Lockdown** | Visitors trapped in zones without egress path guidance |
| **Watchlist false positives** | Common names block legitimate visitors; PR crisis |
| **Vendor roster** | Contractor adds unauthorized worker via bribe to estate clerk |
| **Guest pass abuse** | Student QR passes to friend after own exit (anti-passback bypass via different gate) |
| **VIP protocol** | Over-engineered; protocol office won't use system |
| **Analytics** | CSO overwhelmed by alerts; alert fatigue → ignored blacklist hits |

### Round 2 Redesign (Final Hardened Design)

1. **QR strategy:** Static QR for standard visits; rotating QR ONLY for high-security events with UI countdown + guard override for expired-in-queue
2. **WhatsApp security:** Approver OTP confirmation for hostel overnight and blacklist-adjacent cases; approval links single-use with approver session binding
3. **Offline sync:** Merge strategy with duplicate review UI for CSO (never silent delete); guard sees "Pending Sync Confirmation" badge
4. **Face check enforcement:** Random 5% audit mandate with guard performance metric; CSO remote video verify option (V3)
5. **Gate ID verify:** Guard visual Aadhaar last-4 match against registration; OCR last-4 on pass display
6. **Convocation warm-up:** Synthetic load test T-7 days; pre-warmed containers T-1 day; staggered guest arrival slots in invitation
7. **Delivery:** Geo-fence delivery pass to gate zone; student must meet at gate (no hostel drop OTP without host geofence ping future)
8. **Lockdown egress:** Auto SMS with nearest exit gate map; guard protocol switches to egress-only mode
9. **Watchlist matching:** Require 2-of-3 (name + phone + aadhaar hash) for hard deny; single-field match = soft flag only
10. **Vendor integrity:** Estate clerk dual-approval for roster changes > 2 workers; photo on file for each worker
11. **Anti-passback:** Cross-gate sync within 60 sec; grace for legitimate re-entry with host re-confirm
12. **VIP module:** White-glove onboarding for protocol office with printable run sheet mirroring their existing process
13. **Alert tiering:** P1 (blacklist, emergency) push call; P2 (overstay) in-app; P3 (analytics) daily digest only

---

# 15. Prioritization Frameworks

## 15.1 MoSCoW Summary

### Must Have (MVP)
- QR registration, approval, gate scan, audit log, blacklist, offline mode, emergency entry, SMS, RBAC, visitor types, zone access, guard app, host portal, CSO basic dashboard, consent, OTP

### Should Have (V2)
- WhatsApp, recurring vendors, events/batch, parking, OCR, warden dashboard, placement module, delivery workflow, Hindi UI, kiosks, anti-passback, lockdown, escalation engine

### Could Have (V3)
- Analytics, ANPR, face match, CCTV, ERP sync, native apps, CSAT, privacy portal, custom reports, SSO

### Won't Have (This Program)
- Blockchain audit, drone integration, multi-IIM federation (Future)

## 15.2 RICE Scoring (Top Features)

| Feature | Reach | Impact | Confidence | Effort | RICE |
|---------|-------|--------|------------|--------|------|
| QR gate pass + scan | 10000 | 3 | 0.9 | 5 | 5400 |
| Multi-level approval | 8000 | 3 | 0.85 | 8 | 2550 |
| Offline gate mode | 5000 | 3 | 0.8 | 13 | 923 |
| Emergency fast-track | 5000 | 3 | 0.95 | 3 | 4750 |
| Event batch module | 3000 | 2 | 0.85 | 8 | 638 |
| WhatsApp notifications | 8000 | 2 | 0.9 | 5 | 2880 |
| Recurring vendors | 2000 | 2 | 0.9 | 5 | 720 |
| Blacklist/watchlist | 10000 | 3 | 0.85 | 5 | 5100 |
| CSO live dashboard | 500 | 3 | 0.8 | 8 | 150 |
| OCR ID extraction | 6000 | 1 | 0.7 | 8 | 525 |

## 15.3 Impact vs Effort Matrix

```
HIGH IMPACT │ Offline mode      │ QR + Approval
            │ Event batch (V2)  │ Emergency entry
            │                   │ Blacklist
────────────┼───────────────────┼────────────────
LOW IMPACT  │ Blockchain (F)    │ Hindi UI
            │ Carbon tracker (F)  │ OTP verify
            │                   │
            └ LOW EFFORT ──────── HIGH EFFORT ──┘
```

## 15.4 Risk Matrix

| Risk | Likelihood | Impact | Mitigation | Owner |
|------|------------|--------|------------|-------|
| Low faculty adoption | High | High | WhatsApp approve; training | CAO |
| Network outage at gates | Medium | High | Offline-first architecture | IT |
| Convocation overload | Medium | Critical | Event mode + staggered slots | CSO |
| Aadhaar compliance issue | Medium | Critical | Hash-only storage; legal review | Legal |
| Guard resistance | Medium | High | Co-design; SOP; override clarity | CSO |
| QR fraud | Medium | Medium | Anti-passback; rotating QR events | Product |
| Data breach | Low | Critical | Encryption; pentest; minimal PII | IT Security |
| Vendor roster corruption | Low | High | Dual approval for roster changes | Estate |

## 15.5 Dependencies

```mermaid
graph TD
    A[Student DB API] --> B[Host Portal]
    C[LDAP/SSO] --> B
    D[SMS Gateway] --> E[Visitor Registration]
    F[WhatsApp BSP] --> E
    B --> G[Approval Engine]
    G --> H[QR Generation]
    H --> I[Guard App]
    J[Offline Sync] --> I
    K[Gate Hardware API] --> I
    L[Blacklist Service] --> G
    L --> I
    M[Event Module V2] --> H
    N[ANPR Cameras V3] --> I
    O[CCTV VMS V3] --> P[CSO Dashboard]
```

## 15.6 Release Roadmap

| Phase | Timeline | Gates | Features | Success Gate |
|-------|----------|-------|----------|--------------|
| **P0 — Pilot** | Month 1–2 | 1 gate + main academic | F-01 to F-10, F-14, F-18 | 100 visits/week; guard NPS > 3.5 |
| **P1 — MVP** | Month 3–4 | All main gates | Full MVP feature set | 80% pre-reg adoption for faculty guests |
| **P2 — V2** | Month 5–8 | + hostel gates | Events, vendors, WhatsApp, Hindi | Convocation OR placement season success |
| **P3 — V3** | Month 9–14 | All zones | Analytics, ANPR, integrations | CSAT > 4.2; audit pass |
| **P4 — Future** | Month 15+ | — | AI, DigiLocker, federation | Strategic review |

---

# 16. Risk Assessment (Consolidated)

| ID | Risk | Category | Severity | Mitigation | Residual |
|----|------|----------|----------|------------|----------|
| R-01 | System abandoned during peak events | Operational | Critical | Event mode; convocation drill | Medium |
| R-02 | PII breach | Legal/Reputational | Critical | Encryption; hash storage; access controls | Low |
| R-03 | Unauthorized hostel access | Security | High | Zone scoping; warden approval; anti-passback | Medium |
| R-04 | Single point of network failure | Technical | High | Offline-first; DR site | Low |
| R-05 | Faculty non-compliance | Adoption | High | WhatsApp; escalation; mandate from Dean | Medium |
| R-06 | Fake identity registration | Fraud | High | OCR + last-4 verify; uniqueness checks | Medium |
| R-07 | Emergency entry abuse | Security | Medium | Audit; CSO review all emergency logs | Low |
| R-08 | Alert fatigue | Operational | Medium | Tiered alerting (P1/P2/P3) | Low |
| R-09 | Integration delay (student DB) | Technical | Medium | CSV fallback for pilot | Medium |
| R-10 | UIDAI non-compliance | Legal | Critical | Legal sign-off before MVP launch | Low |

---

# 17. Security Considerations (Detailed)

## 17.1 Threat Model Summary

| Threat | Actor | Vector | Control |
|--------|-------|--------|---------|
| Unauthorized entry | External | Fake QR, tailgate | Signed QR, guard training, anti-passback |
| Pass sharing | Visitor | Screenshot | Event rotating QR; photo verify |
| Host collusion | Student | Fake guest | Warden approval; Aadhaar uniqueness |
| Privilege abuse | Guard | Unauthorized override | CSO PIN; audit; review |
| Data exfiltration | Insider | Admin export | RBAC; export logging; DLP |
| DDoS | External | API flood | Rate limit; WAF; CDN |
| MITM | External | Network | TLS 1.3; cert pinning (native app) |
| Roster bribery | Vendor | Fake workers | Dual approval; photo roster |

## 17.2 Data Classification

| Class | Examples | Handling |
|-------|----------|----------|
| **Critical** | Aadhaar hash, blacklist reasons | Encrypted; restricted access; no export |
| **Confidential** | Visitor photo, phone, visit purpose | Encrypted; role-based; retention policy |
| **Internal** | Gate throughput, anonymized analytics | Staff access |
| **Public** | Gate locations, visitor FAQs | Open |

## 17.3 Security Testing Requirements

- SAST/DAST in CI pipeline
- Annual penetration test
- Pre-convocation load + security test
- Guard social engineering awareness training
- Incident response playbook with 1-hr CSO notification SLA

---

# 18. Analytics & Reporting

## 18.1 Standard Reports

1. **Daily Gate Log** — All entries/exits by gate with visitor type
2. **Approval SLA Report** — Median/p95 approval time by approver role
3. **Denial Analysis** — Reasons, trends, gate distribution
4. **Overstay Report** — Visitors exceeding validity; host breakdown
5. **Vendor Access Report** — Contract vs actual entries
6. **Event Attendance** — Expected vs actual for batch events
7. **Security Incident Report** — Blacklist hits, overrides, emergencies
8. **Audit Export** — Compliance package with immutable log chain

## 18.2 Analytics Dashboards (V3)

- **Operations:** Peak hours, gate balancing, approval funnel drop-off
- **Security:** Incident heatmap, repeat offenders, override trends
- **Experience:** CSAT by visitor type, registration abandonment funnel
- **Predictive:** Forecast peak days from academic calendar + historical data

## 18.3 Data Warehouse Schema (V3)

- Fact tables: `fact_scan_events`, `fact_approvals`, `fact_notifications`
- Dimension tables: `dim_visitor_type`, `dim_gate`, `dim_zone`, `dim_date`, `dim_host_dept`
- Refresh: near-real-time for CSO; daily batch for analytics

---

# 19. Engineering Considerations

## 19.1 Recommended Architecture

```
┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│ Visitor Web │  │  Host App   │  │  Guard App  │
│  (PWA)      │  │  (PWA/V3)   │  │  (Android)  │
└──────┬──────┘  └──────┬──────┘  └──────┬──────┘
       │                │                │
       └────────────────┼────────────────┘
                        │
              ┌─────────▼─────────┐
              │   API Gateway     │
              │   (Rate Limit)    │
              └─────────┬─────────┘
                        │
     ┌──────────────────┼──────────────────┐
     │                  │                  │
┌────▼────┐      ┌──────▼──────┐    ┌─────▼─────┐
│ Visit   │      │ Approval    │    │ Notification│
│ Service │      │ Service     │    │ Service     │
└────┬────┘      └──────┬──────┘    └─────┬─────┘
     │                  │                  │
     └──────────────────┼──────────────────┘
                        │
              ┌─────────▼─────────┐
              │ PostgreSQL (PII)  │
              │ Redis (cache)     │
              │ S3 (photos/docs)  │
              │ Audit Log (WORM)  │
              └───────────────────┘
```

## 19.2 Technology Recommendations (Illustrative)

| Layer | Recommendation | Rationale |
|-------|----------------|-----------|
| Backend | Node.js/NestJS or Java/Spring Boot | Enterprise maintainability |
| Database | PostgreSQL 15+ | ACID, JSON, mature |
| Cache | Redis | Session, offline sync queue |
| Mobile (Guard) | Android native (Kotlin) | Rugged device compatibility |
| Visitor/Host | React PWA | No app store friction |
| QR | Signed JWT in QR (ECDSA) | Offline validation possible |
| SMS | MSG91 / AWS SNS | India delivery rates |
| WhatsApp | Meta Business API via BSP | Approval links |
| Hosting | On-prem primary + cloud DR | Data residency preference |
| CI/CD | GitHub Actions + ArgoCD | Auditable deployments |

## 19.3 API Design Principles

- RESTful `/v1/` endpoints
- Idempotent scan submission (`Idempotency-Key`)
- Webhook support for placement/ERP integrations (V3)
- OpenAPI 3.0 documentation auto-generated

## 19.4 Key Integrations

| System | Direction | Priority | Data |
|--------|-----------|----------|------|
| Student Information System | Read | MVP (CSV fallback) | Student ID, hostel, status |
| LDAP/Active Directory | Read | V3 | Faculty/staff auth |
| SMS Gateway | Write | MVP | OTP, notifications |
| WhatsApp BSP | Write | V2 | Rich approval messages |
| Gate barrier controller | Write | MVP | Open command (GPIO/API) |
| ANPR cameras | Read | V3 | Plate number |
| CCTV VMS | Read | V3 | Incident bookmark |
| ERP (vendor payments) | Read | V3 | Contract validity |
| Guest house PMS | Read | V3 | Room assignment |

## 19.5 QA Strategy

- Unit tests: approval rules, zone validation, QR signing
- Integration tests: end-to-end visit lifecycle
- Load test: 10K concurrent QR validations
- UAT: 2-week pilot with guards + wardens
- Chaos test: network partition at gate
- Accessibility test: WCAG audit on visitor PWA

---

# 20. Open Questions

| # | Question | Owner | Decision By |
|---|----------|-------|-------------|
| OQ-01 | Full Aadhaar storage vs hash-only — legal final ruling? | Legal | Pre-MVP |
| OQ-02 | Student-as-host age/policy — all PGP or upper years only? | Dean SA | Pre-MVP |
| OQ-03 | Faculty colony visitor visibility — CSO-only log? | Director | Pre-MVP |
| OQ-04 | Gate hardware vendor for barrier integration? | Estate + IT | Pilot |
| OQ-05 | Convocation guest quota per graduate? | Convocation committee | V2 |
| OQ-06 | Food delivery: gate-only drop vs hostel entry? | Warden council | V2 |
| OQ-07 | Face recognition opt-in scope — events only or all? | CSO + Legal | V3 |
| OQ-08 | Data residency — on-prem only or hybrid cloud DR? | IT Director | Pre-MVP |
| OQ-09 | Integration with existing campus ID card system? | IT | V2 |
| OQ-10 | Blacklist shared with other institutions? | CSO | Future |
| OQ-11 | Mess worker and bus driver pass — separate module or staff ID? | CAO | V2 |
| OQ-12 | Placement season 24/7 gate hours — temporary rule override? | Placement cell | Seasonal |

---

# 21. Future Roadmap (Strategic)

## Year 1
- MVP → V2 → first convocation/placement on platform
- All gates digitized; offline resilience proven

## Year 2
- V3 analytics; ANPR at vehicle gates; ERP integration
- Native mobile apps; privacy portal

## Year 3
- AI fraud detection; DigiLocker integration
- Predictive staffing for gates
- Evaluate federation with IIM network campuses

## Year 4+
- Unified identity platform (visitor + staff + student)
- Smart campus integration (IoT occupancy sensors)
- Zero-trust zone access with hardware turnstiles

---

# 22. Appendix

## Appendix A: Glossary

| Term | Definition |
|------|------------|
| **VMS** | Visitor Management System |
| **Gate Pass** | Time-bound QR credential for campus entry |
| **Zone** | Defined campus area with access restrictions |
| **Anti-passback** | Control preventing re-use or simultaneous use of pass |
| **Watchlist** | Flag list for enhanced scrutiny (not always block) |
| **Blacklist** | Hard deny list |
| **CSO** | Chief Security Officer |
| **MDP** | Management Development Program (Executive Education) |
| **ANPR** | Automatic Number Plate Recognition |

## Appendix B: IIM Lucknow Gate Inventory (Illustrative — To Be Validated)

| Gate ID | Name | Type | Zones Controlled |
|---------|------|------|------------------|
| G-01 | Main Academic Gate | Vehicle + Pedestrian | Academic block, admin |
| G-02 | North Hostel Gate | Pedestrian primary | Hostels 1–4 |
| G-03 | South Hostel Gate | Pedestrian | Hostels 5–8 |
| G-04 | Faculty Colony Gate | Vehicle + Pedestrian | Faculty residences |
| G-05 | Executive Education Gate | Pedestrian | MDP block, guest house |
| G-06 | Sports Complex Gate | Pedestrian + Vehicle | Sports facilities |
| G-07 | Service Gate | Vehicle | Loading, vendors, construction |
| G-08 | Emergency Gate | All | Unrestricted emergency ingress |

## Appendix C: Visitor Type Catalog (MVP Seed Data)

1. Parent (day visit)  
2. Parent (overnight)  
3. Student guest (day)  
4. Student guest (overnight)  
5. Faculty academic guest  
6. Faculty personal guest  
7. Placement recruiter  
8. Interview candidate  
9. Guest speaker  
10. Executive ed participant  
11. Vendor (one-time)  
12. Vendor (recurring)  
13. Contractor/construction  
14. Food delivery  
15. Courier/package  
16. Cab/auto pickup  
17. Alumni event attendee  
18. Admissions visitor  
19. Convocation guest  
20. Manfest/event attendee  
21. Government official  
22. Media/press  
23. Emergency services  
24. VIP/dignitary  
25. Walk-in (unscheduled)  
26. Auditor  
27. Sports event participant  
28. Exchange/international delegate  
29. Intern (corporate)  
30. Former employee (restricted)  

## Appendix D: Notification Templates (Samples)

**SMS — Approval granted (EN):**  
"Your visit to IIM Lucknow on {date} is approved. Gate pass: {link}. Gate: {gate_name}. Valid: {time_range}."

**SMS — Approval granted (HI):**  
"आपकी IIM Lucknow यात्रा {date} को स्वीकृत है। गेट पास: {link}. गेट: {gate_name}. समय: {time_range}."

**SMS — Pending warden approval:**  
"Guest request for {visitor_name} pending warden approval. Track: {link}"

## Appendix E: Approval Chain Configuration (Sample)

| Visitor Type | Chain | Timeout | Escalation |
|--------------|-------|---------|------------|
| Faculty guest | Faculty host (auto) | — | — |
| Parent day visit | Student → auto | 2 hrs | Warden |
| Parent overnight | Student → Warden | 4 hrs | Chief warden |
| Vendor one-time | Dept head → Estate | 8 hrs | CSO |
| VIP | Protocol → Director office → CSO | 24 hrs | — |
| Walk-in | Host → Dept admin | 30 min | CSO pavilion |

## Appendix F: Compliance Checklist (Pre-Launch)

- [ ] Legal review of Aadhaar handling
- [ ] DPDP consent language approved
- [ ] Privacy policy published
- [ ] Penetration test completed
- [ ] Guard SOPs documented and trained
- [ ] Offline drill completed successfully
- [ ] Emergency lockdown drill completed
- [ ] Data retention jobs configured
- [ ] CSO override audit process live
- [ ] Incident response playbook approved

## Appendix G: Workflow Diagram — End-to-End Visit

```mermaid
flowchart TD
    A[Host creates invite] --> B[Visitor registers online]
    B --> C{Approval required?}
    C -->|No| D[Auto-approve]
    C -->|Yes| E[Approver notified]
    E --> F{Decision}
    F -->|Approve| D
    F -->|Reject| G[Visitor notified]
    D --> H[QR pass issued]
    H --> I[Visitor arrives at gate]
    I --> J{Guard scans QR}
    J -->|Valid| K[Entry logged]
    J -->|Invalid| L[Deny / Override / Extend]
    K --> M[Visitor on campus]
    M --> N{Exit scan}
    N --> O[Visit completed]
    O --> P[Feedback optional]
    P --> Q[Archive per retention policy]
```

---

# Document Sign-Off

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Product Owner | | | |
| Chief Security Officer | | | |
| IT Director | | | |
| Chief Administrative Officer | | | |
| Legal & Compliance | | | |
| Dean (Student Affairs) | | | |

---

*End of PRD — IIM Lucknow Visitor Management System v1.0*
