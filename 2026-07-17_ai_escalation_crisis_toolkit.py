#!/usr/bin/env python3
"""
AI AGENCY ESCALATION & CRISIS MANAGEMENT TOOLKIT
=================================================
Zero-dependency Python CLI tool for managing client escalations,
crisis communications, and relationship repair in AI/automation agencies.

Generate: escalation frameworks, crisis comms templates, service recovery
playbooks, damage assessment reports, and relationship repair roadmaps.

R.E.S.O.L.V.E. Framework: Recognize, Evaluate, Strategize, Operationalize,
Lead, Verify, Evolve.

Usage:
  python3 2026-07-17_ai_escalation_crisis_toolkit.py
  python3 2026-07-17_ai_escalation_crisis_toolkit.py --mode batch
  python3 2026-07-17_ai_escalation_crisis_toolkit.py --mode single --scenario "missed_sla" --industry "saas"
"""

import json
import os
import csv
import hashlib
from datetime import datetime, timedelta

# ──────────────────────────────────────────────────────────────
# CONFIGURATION
# ──────────────────────────────────────────────────────────────

CRISIS_LEVELS = ["minor", "moderate", "serious", "critical", "catastrophic"]
ESCALATION_PATHS = ["tier1_support", "tier2_manager", "tier3_director", "tier4_executive", "tier5_ceo"]

SCENARIOS = {
    "missed_sla": {"name": "Missed SLA/Deliverable", "severity_range": (1, 8), "common_causes": ["understaffing", "scope creep", "technical debt", "poor estimation"]},
    "data_breach": {"name": "Data Security Incident", "severity_range": (7, 10), "common_causes": ["weak access controls", "phishing attack", "misconfigured permissions", "third-party vulnerability"]},
    "quality_failure": {"name": "Quality/Accuracy Failure", "severity_range": (4, 8), "common_causes": ["insufficient QA", "rushing delivery", "miscommunication", "tool error"]},
    "communication_breakdown": {"name": "Communication Breakdown", "severity_range": (2, 6), "common_causes": ["stakeholder mismatch", "frequency gap", "channel confusion", "tone mismatch"]},
    "scope_dispute": {"name": "Scope/Billing Dispute", "severity_range": (3, 7), "common_causes": ["vague SOW", "scope creep", "change order gaps", "pricing misalignment"]},
    "personnel_conflict": {"name": "Personnel/Team Conflict", "severity_range": (2, 5), "common_causes": ["personality clash", "skill mismatch", "cultural difference", "burnout"]},
    "ai_hallucination": {"name": "AI Output Hallucination/Liability", "severity_range": (5, 9), "common_causes": ["model limitations", "insufficient guardrails", "human review bypass", "edge case input"]},
    "compliance_violation": {"name": "Regulatory/Compliance Violation", "severity_range": (6, 10), "common_causes": ["outdated compliance knowledge", "jurisdiction error", "data handling breach", "record-keeping failure"]},
    "vendor_failure": {"name": "Third-Party Vendor Failure", "severity_range": (4, 8), "common_causes": ["vendor downtime", "API deprecation", "vendor contract breach", "integration failure"]},
    "reputation_threat": {"name": "Client Reputation Threat", "severity_range": (6, 10), "common_causes": ["public complaint", "social media exposure", "negative review", "industry gossip"]},
    "budget_overrun": {"name": "Budget/ROI Disappointment", "severity_range": (3, 6), "common_causes": ["unrealistic expectations", "poor tracking", "scope expansion", "inefficiency"]},
    "leadership_change": {"name": "Client Leadership/Stakeholder Change", "severity_range": (2, 7), "common_causes": ["new CMO/CXO", "reorganization", "acquisition", "internal politics"]}
}

INDUSTRIES = [
    "saas", "ecommerce", "healthcare", "finance", "real_estate",
    "education", "legal", "manufacturing", "nonprofit", "media",
    "professional_services", "hospitality", "energy", "telecom", "government"
]

SERVICE_LINES = [
    "ai_automation", "chatbot_development", "data_analytics", "content_generation",
    "process_automation", "customer_service_ai", "marketing_automation",
    "software_development", "consulting", "managed_services", "training",
    "integration_services", "ai_strategy", "quality_assurance", "compliance_audit"
]

RESOLUTION_STRATEGIES = {
    "apology": "Acknowledge the issue sincerely, take responsibility, and outline corrective action without blame-shifting.",
    "compensation": "Offer proportional compensation — service credit, discount on next engagement, or additional deliverables at no cost.",
    "expedited_fix": "Assign dedicated resources to resolve the issue on an accelerated timeline, with daily status updates.",
    "executive_sponsor": "Assign a senior leader as the client's direct point of contact for the duration of the escalation.",
    "process_overhaul": "Conduct a joint root-cause analysis and co-design new processes to prevent recurrence.",
    "scope_revision": "Revisit and adjust scope/billing terms with transparent documentation and mutual agreement.",
    "third_party_mediation": "Engage an independent mediator or industry expert to facilitate resolution.",
    "guarantee_renewal": "Issue a service guarantee or performance bond tied to measurable outcomes for a defined period.",
    "knowledge_transfer": "Provide comprehensive documentation, training, and knowledge transfer to rebuild trust.",
    "relationship_reset": "Schedule an in-person (or high-production virtual) relationship reset session with key stakeholders."
}

INDUSTRY_BENCHMARKS = {
    "saas": {"avg_response_time_hrs": 4, "avg_resolution_time_days": 3, "acceptable_churn_impact_pct": 2},
    "healthcare": {"avg_response_time_hrs": 1, "avg_resolution_time_days": 2, "acceptable_churn_impact_pct": 1},
    "finance": {"avg_response_time_hrs": 2, "avg_resolution_time_days": 3, "acceptable_churn_impact_pct": 1},
    "legal": {"avg_response_time_hrs": 2, "avg_resolution_time_days": 4, "acceptable_churn_impact_pct": 1},
    "ecommerce": {"avg_response_time_hrs": 6, "avg_resolution_time_days": 5, "acceptable_churn_impact_pct": 3},
    "real_estate": {"avg_response_time_hrs": 8, "avg_resolution_time_days": 5, "acceptable_churn_impact_pct": 3}
}

# ──────────────────────────────────────────────────────────────
# GENERATION LOGIC
# ──────────────────────────────────────────────────────────────

def generate_incident_id():
    ts = datetime.utcnow().strftime("%Y%m%d%H%M%S")
    h = hashlib.md5(ts.encode()).hexdigest()[:4].upper()
    return f"INC-{ts}-{h}"

def assess_severity(scenario, duration_days, financial_impact, client_tenure_months,
                     public_exposure, relationship_health):
    base = SCENARIOS[scenario]["severity_range"]
    score = sum(base) // len(base)
    score += min(3, max(0, duration_days // 7))
    score += min(3, max(0, financial_impact // 25000))
    score += 1 if public_exposure else 0
    score -= 1 if client_tenure_months > 24 else 0
    score -= 1 if relationship_health > 7 else (1 if relationship_health > 4 else 0)
    return max(1, min(10, score))

def get_crisis_level(severity):
    if severity <= 2: return "minor"
    if severity <= 4: return "moderate"
    if severity <= 6: return "serious"
    if severity <= 8: return "critical"
    return "catastrophic"

def get_escalation_path(severity):
    if severity <= 2: return ["tier1_support"]
    if severity <= 4: return ["tier1_support", "tier2_manager"]
    if severity <= 6: return ["tier2_manager", "tier3_director"]
    if severity <= 8: return ["tier3_director", "tier4_executive"]
    return ["tier4_executive", "tier5_ceo"]

def get_response_time_target(severity, industry):
    base = INDUSTRY_BENCHMARKS.get(industry, INDUSTRY_BENCHMARKS["saas"])["avg_response_time_hrs"]
    if severity >= 8: return max(0.5, base * 0.25)
    if severity >= 6: return max(1, base * 0.5)
    if severity >= 4: return max(2, base * 0.75)
    return base

def get_recommended_strategies(scenario, severity, relationship_health, public_exposure):
    recs = []
    if severity >= 7:
        recs.append(("executive_sponsor", RESOLUTION_STRATEGIES["executive_sponsor"]))
        recs.append(("apology", RESOLUTION_STRATEGIES["apology"]))
    if severity >= 5:
        recs.append(("expedited_fix", RESOLUTION_STRATEGIES["expedited_fix"]))
        recs.append(("process_overhaul", RESOLUTION_STRATEGIES["process_overhaul"]))

    if "dispute" in scenario or "overrun" in scenario:
        recs.append(("compensation", RESOLUTION_STRATEGIES["compensation"]))
        recs.append(("scope_revision", RESOLUTION_STRATEGIES["scope_revision"]))
    if scenario == "communication_breakdown":
        recs.append(("relationship_reset", RESOLUTION_STRATEGIES["relationship_reset"]))
        recs.append(("executive_sponsor", RESOLUTION_STRATEGIES["executive_sponsor"]))
    if scenario in ("ai_hallucination", "quality_failure"):
        recs.append(("process_overhaul", RESOLUTION_STRATEGIES["process_overhaul"]))
        recs.append(("guarantee_renewal", RESOLUTION_STRATEGIES["guarantee_renewal"]))
    if public_exposure or scenario == "reputation_threat":
        recs.append(("third_party_mediation", RESOLUTION_STRATEGIES["third_party_mediation"]))
        recs.append(("apology", RESOLUTION_STRATEGIES["apology"]))
    if scenario in ("data_breach", "compliance_violation"):
        recs.append(("knowledge_transfer", RESOLUTION_STRATEGIES["knowledge_transfer"]))
        recs.append(("third_party_mediation", RESOLUTION_STRATEGIES["third_party_mediation"]))

    if relationship_health >= 7:
        recs.append(("relationship_reset", RESOLUTION_STRATEGIES["relationship_reset"]))

    seen = set()
    unique_recs = []
    for k, v in recs:
        if k not in seen:
            seen.add(k)
            unique_recs.append((k, v))
    return unique_recs[:5]

def build_timeline(crisis_level, severity):
    now = datetime.utcnow()
    timeline = []
    if severity <= 4:
        timeline.append((now, "Incident acknowledged; initial triage complete"))
        timeline.append((now + timedelta(hours=4), "Investigation completed; resolution path defined"))
        timeline.append((now + timedelta(hours=24), "Issue resolved; client notified"))
        timeline.append((now + timedelta(days=3), "Post-mortem completed; client feedback collected"))
    elif severity <= 6:
        timeline.append((now, "Incident acknowledged; escalation to Tier 2 Manager"))
        timeline.append((now + timedelta(hours=2), "Client notified of escalation; point person assigned"))
        timeline.append((now + timedelta(hours=12), "Root cause investigation completed"))
        timeline.append((now + timedelta(days=2), "Resolution implemented; client approval received"))
        timeline.append((now + timedelta(days=7), "Client satisfaction survey; post-mortem review"))
    elif severity <= 8:
        timeline.append((now, "Incident acknowledged; Tier 3 Director activated"))
        timeline.append((now + timedelta(hours=1), "Executive sponsor assigned; client VP/CEO notified"))
        timeline.append((now + timedelta(hours=6), "War room established; cross-functional team assembled"))
        timeline.append((now + timedelta(hours=24), "Root cause identified; resolution plan presented to client"))
        timeline.append((now + timedelta(days=4), "Resolution fully implemented; verification period begins"))
        timeline.append((now + timedelta(days=14), "Formal post-mortem; service guarantee review"))
    else:
        timeline.append((now, "CRISIS ACTIVATED: CEO-level incident declared"))
        timeline.append((now + timedelta(minutes=30), "CEO and client executive notified via direct channel"))
        timeline.append((now + timedelta(hours=1), "Legal/compliance notified; crisis team mobilized"))
        timeline.append((now + timedelta(hours=4), "Client-facing crisis comms delivered; media monitoring activated"))
        timeline.append((now + timedelta(hours=12), "Interim containment strategy deployed"))
        timeline.append((now + timedelta(days=2), "Comprehensive resolution plan presented to client board"))
        timeline.append((now + timedelta(days=7), "Resolution milestones tracked; daily client updates"))
        timeline.append((now + timedelta(days=30), "Full resolution; relationship audit and renewal decision"))

    return timeline

def generate_communication_templates(scenario, crisis_level, industry, client_name="[Client Name]"):
    templates = {}
    severity_name = crisis_level.upper()

    templates["initial_acknowledgment"] = f"""**SUBJECT:** Urgent: {SCENARIOS[scenario]['name']} – Immediate Attention Required

**TO:** {client_name} Stakeholders
**FROM:** [Your Agency Name] Escalation Team
**PRIORITY:** {severity_name}

Dear {client_name} Team,

We are writing to acknowledge that we have identified the issue regarding {SCENARIOS[scenario]['name'].lower()} that was reported on our end. We take this matter with the utmost seriousness.

**What We Know:**
[Brief, factual description of the incident – what happened, when, and initial impact assessment]

**Immediate Actions Taken:**
1. Incident logged as {generate_incident_id()}
2. Our {get_escalation_path_from_severity_tag(severity_name)} team has been mobilized
3. Initial investigation is underway

**Next Steps:**
- We will provide a comprehensive update within [timeframe]
- A dedicated point of contact has been assigned: [Name, Title, Direct Contact]
- Daily status reports will commence immediately

We understand the gravity of this situation and are fully committed to resolving it promptly and thoroughly.

Sincerely,
[Escalation Manager Name]
[Title]
[Direct Line]
"""

    templates["status_update"] = f"""**SUBJECT:** Status Update: {generate_incident_id()} – {SCENARIOS[scenario]['name']}

**INCIDENT:** {generate_incident_id()}
**STATUS:** In Progress | Priority: {severity_name}
**LAST UPDATED:** {datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')}

**Current Status:**
[Summary of progress made since last update]

**Investigation Findings:**
- Root cause: [Determined or suspected cause]
- Impact scope: [Affected systems, users, or deliverables]
- Timeline certainty: [High/Medium/Low]

**Resolution Actions:**
- [Action 1] – [Status/Completion %]
- [Action 2] – [Status/Completion %]
- [Action 3] – [Status/Completion %]

**Estimated Resolution:** [Date/Time]

**Questions or concerns?** Reply directly to this email or contact your dedicated escalation manager.

---

*This is an automated status update from the {client_name} Escalation Management System.*
"""

    if crisis_level in ("critical", "catastrophic"):
        templates["executive_brief"] = f"""**CONFIDENTIAL – EXECUTIVE BRIEFING**
**INCIDENT:** {generate_incident_id()} | {SCENARIOS[scenario]['name']}
**SEVERITY:** {severity_name}
**DATE:** {datetime.utcnow().strftime('%Y-%m-%d')}

**1. EXECUTIVE SUMMARY**
[Two-paragraph summary of the incident, its business impact, and current status for C-suite consumption]

**2. BUSINESS IMPACT ASSESSMENT**
- Revenue at risk: $[Amount]
- Client accounts affected: [Count]
- Brand/reputation risk: [Low/Medium/High]
- Legal/compliance exposure: [Yes/No] – [Details]

**3. CROSS-FUNCTIONAL RESPONSE TEAM**
| Role | Name | Department | Contact |
|------|------|------------|---------|
| Incident Commander | | Operations | |
| Technical Lead | | Engineering | |
| Client Liaison | | Account Mgmt | |
| Legal Counsel | | Legal | |
| Communications Lead | | PR/Marketing | |

**4. RESOLUTION MILESTONES**
| Milestone | Target Date | Owner | Status |
|-----------|------------|-------|--------|
| Containment | | | ▢ |
| Investigation | | | ▢ |
| Resolution | | | ▢ |
| Verification | | | ▢ |
| Post-Mortem | | | ▢ |

**5. RECOMMENDATION**
[Clear recommendation for client-facing approach and internal response]

**APPROVED BY:**
CEO Signature: _________________ | Date: _____________
"""

    templates["client_apology"] = f"""**SUBJECT:** Our Commitment to Making This Right

Dear {client_name} Team,

I am writing to you personally to apologize for the recent incident involving our services. We fell short of the standard we set for ourselves — and more importantly, the standard you deserve.

**What Went Wrong:**
[Honest, factual explanation without excuses]

**Why It Happened:**
[Root cause transparency]

**How We're Fixing It:**
[Specific, actionable steps already taken and planned]

**How We'll Prevent It From Happening Again:**
[Process improvements, system changes, team training]

We have already:
1. [Immediate corrective action taken]
2. [System/process change implemented]
3. [Additional safeguard deployed]

As a tangible commitment to rebuilding your trust, we are [offering specific compensation or guarantee].

I would like to schedule a call at your earliest convenience to discuss this further and hear any concerns directly.

With sincere regret,
[Your Name]
[Title]
[Contact Information]
"""

    return templates

def get_escalation_path_from_severity_tag(tag):
    mapping = {"MINOR": "Tier 1 Support", "MODERATE": "Tier 2 Management", 
               "SERIOUS": "Tier 3 Director", "CRITICAL": "Tier 4 Executive", "CATASTROPHIC": "CEO/Board"}
    return mapping.get(tag, "Tier 1 Support")

def generate_repair_roadmap(scenario, crisis_level, severity, relationship_health):
    roadmap = []
    days_0_7 = []
    days_7_30 = []
    days_30_90 = []

    # Phase 1: Immediate (Days 0-7)
    if severity >= 5:
        days_0_7.append("Conduct root cause analysis with documented findings shared to client")
        days_0_7.append("Implement interim workaround or containment measure")
        days_0_7.append("Schedule daily check-in calls with client stakeholders")
    days_0_7.append("Send formal incident report with timeline and impact assessment")
    days_0_7.append("Issue service credit or compensation as committed")
    days_0_7.append("Conduct internal post-incident review (no-blame)")
    if severity >= 7:
        days_0_7.append("Engage third-party auditor or mediator if applicable")
        days_0_7.append("Draft and execute corrective action plan with client sign-off")

    # Phase 2: Recovery (Days 7-30)
    days_7_30.append("Implement permanent fix or process change")
    days_7_30.append("Schedule relationship health check meeting")
    days_7_30.append("Provide client with written guarantee for key performance indicators")
    if relationship_health < 5:
        days_7_30.append("Organize relationship reset session (in-person if possible)")
    days_7_30.append("Update SOW/contract to reflect new processes and guarantees")
    days_7_30.append("Conduct mid-phase satisfaction pulse check")
    if scenario in ("data_breach", "compliance_violation"):
        days_7_30.append("Complete compliance audit and submit findings to client")

    # Phase 3: Restoration (Days 30-90)
    days_30_90.append("Conduct 30-day relationship health reassessment")
    days_30_90.append("Present post-mortem findings and improvement metrics")
    days_30_90.append("Develop joint success plan for next quarter")
    days_30_90.append("Review and update escalation protocols based on learnings")
    if relationship_health >= 6:
        days_30_90.append("Explore strategic expansion opportunities (rebuilt trust)")
    else:
        days_30_90.append("Develop transition plan with minimal disruption")
    days_30_90.append("Formalize new SLA terms with enhanced safeguards")
    days_30_90.append("Celebrate milestones — share wins and rebuild momentum")

    return {"days_0_7": days_0_7, "days_7_30": days_7_30, "days_30_90": days_30_90}

def generate_escalation_report(data):
    incident_id = data["incident_id"]
    scenario = data["scenario"]
    industry = data["industry"]
    service_line = data.get("service_line", "ai_automation")
    severity = data["severity"]
    crisis_level = get_crisis_level(severity)
    client_name = data.get("client_name", "[Client Name]")
    relationship_health = data.get("relationship_health", 5)
    public_exposure = data.get("public_exposure", False)
    financial_impact = data.get("financial_impact", 0)

    escalation_path = get_escalation_path(severity)
    strategies = get_recommended_strategies(scenario, severity, relationship_health, public_exposure)
    timeline = build_timeline(crisis_level, severity)
    comms = generate_communication_templates(scenario, crisis_level, industry, client_name)
    repair_roadmap = generate_repair_roadmap(scenario, crisis_level, severity, relationship_health)
    response_target = get_response_time_target(severity, industry)
    benchmarks = INDUSTRY_BENCHMARKS.get(industry, INDUSTRY_BENCHMARKS["saas"])

    return {
        "incident_id": incident_id,
        "generated": datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC"),
        "scenario": SCENARIOS[scenario]["name"],
        "scenario_key": scenario,
        "industry": industry.replace("_", " ").title(),
        "service_line": service_line.replace("_", " ").title(),
        "client_name": client_name,
        "severity_score": severity,
        "crisis_level": crisis_level,
        "crisis_level_emoji": get_crisis_emoji(crisis_level),
        "escalation_path": escalation_path,
        "response_time_target": f"{response_target} hours",
        "industry_benchmarks": benchmarks,
        "recommended_strategies": strategies,
        "resolution_timeline": timeline,
        "communication_templates": comms,
        "repair_roadmap": repair_roadmap,
        "root_cause_categories": SCENARIOS[scenario]["common_causes"],
        "lessons_learned_prompts": [
            f"What systemic weakness allowed this {SCENARIOS[scenario]['name'].lower()} to occur?",
            "What early warning signs were missed and how can we detect them earlier?",
            "How effective was our initial response timeframe? What could have been faster?",
            "What communication gaps existed between our team and the client during this incident?",
            "What process or technology changes would prevent recurrence?",
            "How can we incorporate this learning into our onboarding and training?",
            "Should this incident change our SLA or contract terms going forward?",
            "What did the client value most in our response — speed, transparency, or compensation?"
        ],
        "prevention_checklist": [
            f"Implement early warning system for {SCENARIOS[scenario]['common_causes'][0]}",
            f"Update monitoring dashboards to flag {SCENARIOS[scenario]['name'].lower()} indicators",
            f"Create runbook for {SCENARIOS[scenario]['name'].lower()} response",
            f"Train team on {crisis_level}-level escalation procedures",
            f"Review and update relevant sections of client SOW/contracts",
            "Add escalation contact sheet to every client's onboarding packet",
            "Test communication channels for crisis scenarios quarterly",
            "Document this incident as a case study for team training"
        ]
    }

def get_crisis_emoji(level):
    return {"minor": "🔶", "moderate": "🟠", "serious": "🔴", "critical": "🚨", "catastrophic": "⚠️⚠️"}.get(level, "🔶")

def format_markdown_report(report):
    md = f"""# {report['crisis_level_emoji']}  Escalation & Crisis Management Report

**Incident ID:** {report['incident_id']}
**Generated:** {report['generated']}
**Client:** {report['client_name']}
**Scenario:** {report['scenario']}
**Industry:** {report['industry']} | **Service Line:** {report['service_line']}

---

## 1. SEVERITY ASSESSMENT

| Metric | Value |
|--------|-------|
| **Severity Score** | {report['severity_score']}/10 |
| **Crisis Level** | {report['crisis_level_emoji']} {report['crisis_level'].upper()} |
| **Response Target** | {report['response_time_target']} |
| **Escalation Path** | {' → '.join([p.replace('_', ' ').title() for p in report['escalation_path']])} |

### Industry Benchmarks
| Benchmark | Value |
|-----------|-------|
| Avg Response Time | {report['industry_benchmarks']['avg_response_time_hrs']} hrs |
| Avg Resolution Time | {report['industry_benchmarks']['avg_resolution_time_days']} days |
| Acceptable Churn Impact | {report['industry_benchmarks']['acceptable_churn_impact_pct']}% |

---

## 2. RECOMMENDED RESOLUTION STRATEGIES

| # | Strategy | Action |
|---|----------|--------|
"""
    for i, (name, desc) in enumerate(report['recommended_strategies'], 1):
        md += f"| {i} | **{name.replace('_', ' ').title()}** | {desc} |\n"

    md += f"""
---

## 3. RESOLUTION TIMELINE

| Time | Action |
|------|--------|
"""
    for ts, action in report['resolution_timeline']:
        md += f"| {ts.strftime('%b %d, %Y %H:%M UTC') if hasattr(ts, 'strftime') else ts} | {action} |\n"

    md += """
---

## 4. REPAIR ROADMAP

### Phase 1: Immediate (Days 0-7)
"""
    for item in report['repair_roadmap']['days_0_7']:
        md += f"- [ ] {item}\n"

    md += """\n### Phase 2: Recovery (Days 7-30)\n"""
    for item in report['repair_roadmap']['days_7_30']:
        md += f"- [ ] {item}\n"

    md += """\n### Phase 3: Restoration (Days 30-90)\n"""
    for item in report['repair_roadmap']['days_30_90']:
        md += f"- [ ] {item}\n"

    md += f"""
---

## 5. COMMUNICATION TEMPLATES

### A. Initial Acknowledgment
```
{report['communication_templates']['initial_acknowledgment']}
```

### B. Status Update
```
{report['communication_templates']['status_update']}
```
"""

    if "executive_brief" in report['communication_templates']:
        md += f"""### C. Executive Briefing (Confidential)
```
{report['communication_templates']['executive_brief']}
```
"""

    md += f"""### D. Client Apology Letter
```
{report['communication_templates']['client_apology']}
```

---

## 6. ROOT CAUSE ANALYSIS

**Common Causes for {report['scenario']}:**
"""
    for cause in report['root_cause_categories']:
        md += f"- {cause.replace('_', ' ').title()}\n"

    md += """
---

## 7. LESSONS LEARNED PROMPTS

"""
    for prompt in report['lessons_learned_prompts']:
        md += f"- {prompt}\n"

    md += """
---

## 8. PREVENTION CHECKLIST
"""
    for item in report['prevention_checklist']:
        md += f"- [ ] {item}\n"

    md += """
---

*Generated by AI Agency Escalation & Crisis Management Toolkit*
*E.S.C.A.L.A.T.E. Framework: Evaluate, Strategize, Communicate, Act, Lead, Analyze, Track, Evolve*
"""
    return md

def format_html_report(report):
    strategies_rows = ""
    for i, (name, desc) in enumerate(report['recommended_strategies'], 1):
        strategies_rows += f"<tr><td>{i}</td><td><strong>{name.replace('_', ' ').title()}</strong></td><td>{desc}</td></tr>\n"

    timeline_rows = ""
    for ts, action in report['resolution_timeline']:
        time_str = ts.strftime('%b %d, %Y %H:%M UTC') if hasattr(ts, 'strftime') else str(ts)
        timeline_rows += f"<tr><td>{time_str}</td><td>{action}</td></tr>\n"

    phase1 = "".join(f"<li><input type='checkbox'> {item}</li>" for item in report['repair_roadmap']['days_0_7'])
    phase2 = "".join(f"<li><input type='checkbox'> {item}</li>" for item in report['repair_roadmap']['days_7_30'])
    phase3 = "".join(f"<li><input type='checkbox'> {item}</li>" for item in report['repair_roadmap']['days_30_90'])

    causes = "".join(f"<span class='cause-badge'>{c.replace('_', ' ').title()}</span>" for c in report['root_cause_categories'])

    lessons = "".join(f"<li>{p}</li>" for p in report['lessons_learned_prompts'])
    prevention = "".join(f"<li><input type='checkbox'> {p}</li>" for p in report['prevention_checklist'])

    escalation_path_display = " → ".join([p.replace('_', ' ').title() for p in report['escalation_path']])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Escalation Report - {report['incident_id']}</title>
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: #0a0a0f; color: #e0e0e0; line-height: 1.7; }}
  .container {{ max-width: 1000px; margin: 0 auto; padding: 40px 20px; }}
  .header {{ background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%); padding: 40px; border-radius: 16px; margin-bottom: 30px; border: 1px solid #1e3a5f; }}
  .header h1 {{ font-size: 2em; background: linear-gradient(135deg, #ff6b35, #f7c948, #ff6b35); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 10px; }}
  .incident-meta {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px; margin-top: 20px; }}
  .meta-card {{ background: rgba(255,255,255,0.05); padding: 15px; border-radius: 8px; border: 1px solid rgba(255,255,255,0.1); }}
  .meta-card .label {{ font-size: 0.8em; color: #888; text-transform: uppercase; letter-spacing: 1px; }}
  .meta-card .value {{ font-size: 1.2em; font-weight: 600; margin-top: 4px; }}
  .severity-meter {{ height: 12px; background: #1a1a2e; border-radius: 6px; margin: 10px 0; overflow: hidden; }}
  .severity-fill {{ height: 100%; border-radius: 6px; background: linear-gradient(90deg, #4ade80, #facc15, #fb923c, #ef4444, #dc2626); width: {report['severity_score'] * 10}%; }}
  .section {{ background: #111120; border-radius: 12px; padding: 30px; margin-bottom: 20px; border: 1px solid #1e1e3a; }}
  .section h2 {{ color: #f7c948; margin-bottom: 20px; font-size: 1.4em; border-bottom: 1px solid #1e1e3a; padding-bottom: 10px; }}
  table {{ width: 100%; border-collapse: collapse; }}
  th, td {{ padding: 12px; text-align: left; border-bottom: 1px solid #1e1e3a; }}
  th {{ color: #888; font-size: 0.85em; text-transform: uppercase; letter-spacing: 1px; }}
  .cause-badge {{ display: inline-block; background: rgba(247, 201, 72, 0.1); color: #f7c948; padding: 4px 12px; border-radius: 20px; margin: 3px; font-size: 0.85em; border: 1px solid rgba(247, 201, 72, 0.3); }}
  ul {{ list-style: none; padding: 0; }}
  li {{ padding: 8px 0; border-bottom: 1px solid rgba(255,255,255,0.05); }}
  li input[type="checkbox"] {{ margin-right: 10px; accent-color: #f7c948; }}
  .badge {{ display: inline-block; padding: 4px 14px; border-radius: 20px; font-size: 0.8em; font-weight: 600; }}
  .badge-critical {{ background: rgba(239, 68, 68, 0.15); color: #ef4444; border: 1px solid rgba(239, 68, 68, 0.3); }}
  .badge-serious {{ background: rgba(251, 146, 60, 0.15); color: #fb923c; border: 1px solid rgba(251, 146, 60, 0.3); }}
  .badge-moderate {{ background: rgba(250, 204, 21, 0.15); color: #facc15; border: 1px solid rgba(250, 204, 21, 0.3); }}
  .badge-minor {{ background: rgba(74, 222, 128, 0.15); color: #4ade80; border: 1px solid rgba(74, 222, 128, 0.3); }}
  .footer {{ text-align: center; padding: 30px; color: #666; font-size: 0.85em; }}
  @media (max-width: 600px) {{ .container {{ padding: 20px 10px; }} .header {{ padding: 20px; }} }}
</style>
</head>
<body>
<div class="container">

<div class="header">
  <h1>{report['crisis_level_emoji']}  Escalation & Crisis Report</h1>
  <p style="color:#888;">Comprehensive incident management, communication, and recovery framework</p>
  <div class="incident-meta">
    <div class="meta-card">
      <div class="label">Incident ID</div>
      <div class="value">{report['incident_id']}</div>
    </div>
    <div class="meta-card">
      <div class="label">Scenario</div>
      <div class="value">{report['scenario']}</div>
    </div>
    <div class="meta-card">
      <div class="label">Client</div>
      <div class="value">{report['client_name']}</div>
    </div>
    <div class="meta-card">
      <div class="label">Industry</div>
      <div class="value">{report['industry']}</div>
    </div>
    <div class="meta-card">
      <div class="label">Crisis Level</div>
      <div class="value"><span class="badge badge-{report['crisis_level']}">{report['crisis_level'].upper()}</span></div>
    </div>
    <div class="meta-card">
      <div class="label">Severity Score</div>
      <div class="value">{report['severity_score']}/10</div>
      <div class="severity-meter"><div class="severity-fill"></div></div>
    </div>
  </div>
</div>

<div class="section">
  <h2>📋 Escalation Path</h2>
  <p style="font-size:1.1em; color:#f7c948; margin-bottom:10px;">{escalation_path_display}</p>
  <p>Response Target: <strong>{report['response_time_target']}</strong></p>
  <h3 style="color:#ccc; margin: 20px 0 10px;">Industry Benchmarks</h3>
  <table>
    <tr><th>Metric</th><th>Value</th></tr>
    <tr><td>Avg Response Time (Industry)</td><td>{report['industry_benchmarks']['avg_response_time_hrs']} hours</td></tr>
    <tr><td>Avg Resolution Time (Industry)</td><td>{report['industry_benchmarks']['avg_resolution_time_days']} days</td></tr>
    <tr><td>Acceptable Churn Impact</td><td>{report['industry_benchmarks']['acceptable_churn_impact_pct']}%</td></tr>
  </table>
</div>

<div class="section">
  <h2>🎯 Resolution Strategies</h2>
  <table>
    <tr><th>#</th><th>Strategy</th><th>Action</th></tr>
    {strategies_rows}
  </table>
</div>

<div class="section">
  <h2>⏱ Resolution Timeline</h2>
  <table>
    <tr><th>Time</th><th>Action</th></tr>
    {timeline_rows}
  </table>
</div>

<div class="section">
  <h2>🔧 Repair Roadmap</h2>
  <h3 style="color:#4ade80; margin: 15px 0 10px;">Phase 1: Immediate (Days 0-7)</h3>
  <ul>{phase1}</ul>
  <h3 style="color:#facc15; margin: 15px 0 10px;">Phase 2: Recovery (Days 7-30)</h3>
  <ul>{phase2}</ul>
  <h3 style="color:#f7c948; margin: 15px 0 10px;">Phase 3: Restoration (Days 30-90)</h3>
  <ul>{phase3}</ul>
</div>

<div class="section">
  <h2>🔍 Root Cause Categories</h2>
  <p style="margin-bottom: 10px;">Common causes for {report['scenario']}:</p>
  {causes}
</div>

<div class="section">
  <h2>📚 Lessons Learned Prompts</h2>
  <ul>{lessons}</ul>
</div>

<div class="section">
  <h2>🛡 Prevention Checklist</h2>
  <ul>{prevention}</ul>
</div>

<div class="footer">
  <p>Generated by AI Agency Escalation & Crisis Management Toolkit</p>
  <p>E.S.C.A.L.A.T.E. Framework: Evaluate, Strategize, Communicate, Act, Lead, Analyze, Track, Evolve</p>
  <p>Generated: {report['generated']}</p>
</div>

</div>
</body>
</html>"""

# Fix for the missing crisis_level variable in HTML template
def render_html(report):
    cl = report['crisis_level']
    return format_html_report(report)

# ──────────────────────────────────────────────────────────────
# SAMPLE DATA & DEMO
# ──────────────────────────────────────────────────────────────

SAMPLE_CLIENTS = [
    {"name": "NovaTech Solutions", "scenario": "missed_sla", "industry": "saas", "service_line": "ai_automation",
     "duration_days": 14, "financial_impact": 45000, "client_tenure_months": 8, "public_exposure": False, "relationship_health": 4},
    {"name": "Meridian Health Group", "scenario": "data_breach", "industry": "healthcare", "service_line": "data_analytics",
     "duration_days": 2, "financial_impact": 120000, "client_tenure_months": 18, "public_exposure": True, "relationship_health": 3},
    {"name": "Quantum Retail Tech", "scenario": "ai_hallucination", "industry": "ecommerce", "service_line": "chatbot_development",
     "duration_days": 7, "financial_impact": 28000, "client_tenure_months": 24, "public_exposure": False, "relationship_health": 6},
    {"name": "Pinnacle Financial Advisors", "scenario": "compliance_violation", "industry": "finance", "service_line": "compliance_audit",
     "duration_days": 5, "financial_impact": 200000, "client_tenure_months": 36, "public_exposure": False, "relationship_health": 7},
    {"name": "Solstice E-Commerce", "scenario": "scope_dispute", "industry": "ecommerce", "service_line": "software_development",
     "duration_days": 21, "financial_impact": 35000, "client_tenure_months": 12, "public_exposure": False, "relationship_health": 5},
    {"name": "Atlas Construction Group", "scenario": "communication_breakdown", "industry": "real_estate", "service_line": "marketing_automation",
     "duration_days": 10, "financial_impact": 15000, "client_tenure_months": 6, "public_exposure": False, "relationship_health": 4},
    {"name": "BrightPath Consulting", "scenario": "quality_failure", "industry": "professional_services", "service_line": "content_generation",
     "duration_days": 3, "financial_impact": 12000, "client_tenure_months": 15, "public_exposure": True, "relationship_health": 5},
    {"name": "Legacy Realty Partners", "scenario": "personnel_conflict", "industry": "real_estate", "service_line": "managed_services",
     "duration_days": 30, "financial_impact": 8000, "client_tenure_months": 48, "public_exposure": False, "relationship_health": 3}
]

# ──────────────────────────────────────────────────────────────
# MAIN ENTRY POINTS
# ──────────────────────────────────────────────────────────────

def run_interactive():
    print("\n" + "="*65)
    print("  AI AGENCY ESCALATION & CRISIS MANAGEMENT TOOLKIT")
    print("  E.S.C.A.L.A.T.E. Framework Generator")
    print("="*65)

    print("\nSelect escalation scenario:")
    scenarios_list = list(SCENARIOS.items())
    for i, (key, val) in enumerate(scenarios_list, 1):
        print(f"  {i}. {val['name']} (Severity: {val['severity_range'][0]}-{val['severity_range'][1]})")
    sc_idx = int(input("\nEnter number [1-{}]: ".format(len(scenarios_list)))) - 1
    scenario = scenarios_list[sc_idx][0]

    print("\nSelect industry:")
    for i, ind in enumerate(INDUSTRIES, 1):
        print(f"  {i}. {ind.replace('_', ' ').title()}")
    ind_idx = int(input(f"\nEnter number [1-{len(INDUSTRIES)}]: ")) - 1
    industry = INDUSTRIES[ind_idx]

    print("\nSelect service line:")
    for i, sl in enumerate(SERVICE_LINES, 1):
        print(f"  {i}. {sl.replace('_', ' ').title()}")
    sl_idx = int(input(f"\nEnter number [1-{len(SERVICE_LINES)}]: ")) - 1
    service_line = SERVICE_LINES[sl_idx]

    client_name = input("\nClient name: ") or "[Client Name]"
    duration = int(input("Duration of issue (days): ") or "7")
    fin_impact = int(input("Financial impact ($): ") or "0") 
    tenure = int(input("Client tenure (months): ") or "12")
    rel_health = int(input("Relationship health (1-10): ") or "5")
    public_exp = input("Public exposure? (y/n): ").lower().startswith("y")

    severity = assess_severity(scenario, duration, fin_impact, tenure, public_exp, rel_health)

    data = {
        "incident_id": generate_incident_id(),
        "scenario": scenario,
        "industry": industry,
        "service_line": service_line,
        "client_name": client_name,
        "severity": severity,
        "relationship_health": rel_health,
        "public_exposure": public_exp,
        "financial_impact": fin_impact,
        "duration_days": duration,
        "client_tenure_months": tenure
    }

    report = generate_escalation_report(data)
    
    print(f"\n{'='*65}")
    print(f"  INCIDENT {report['incident_id']}")
    print(f"  Severity: {report['severity_score']}/10 | Level: {report['crisis_level_emoji']} {report['crisis_level'].upper()}")
    print(f"{'='*65}")

    md = format_markdown_report(report)
    html = render_html(report)

    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "escalation_outputs")
    os.makedirs(output_dir, exist_ok=True)

    base = f"{output_dir}/escalation_{report['incident_id']}"
    with open(f"{base}.md", "w") as f:
        f.write(md)
    with open(f"{base}.html", "w") as f:
        f.write(html)
    
    print(f"\n✅ Reports saved to:")
    print(f"   📄 {base}.md")
    print(f"   🌐 {base}.html")
    return report

def run_batch():
    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "escalation_outputs")
    os.makedirs(output_dir, exist_ok=True)
    reports = []
    
    print(f"\nGenerating {len(SAMPLE_CLIENTS)} sample escalation reports...\n")
    for client in SAMPLE_CLIENTS:
        severity = assess_severity(
            client["scenario"], client["duration_days"], client["financial_impact"],
            client["client_tenure_months"], client["public_exposure"], client["relationship_health"]
        )
        data = {
            "incident_id": generate_incident_id(),
            "scenario": client["scenario"],
            "industry": client["industry"],
            "service_line": client["service_line"],
            "client_name": client["name"],
            "severity": severity,
            "relationship_health": client["relationship_health"],
            "public_exposure": client["public_exposure"],
            "financial_impact": client["financial_impact"]
        }
        report = generate_escalation_report(data)
        reports.append(report)
        
        md = format_markdown_report(report)
        html = render_html(report)
        slug = client["name"].lower().replace(" ", "_").replace("-", "_")
        md_path = f"{output_dir}/escalation_{report['incident_id']}_{slug}.md"
        html_path = f"{output_dir}/escalation_{report['incident_id']}_{slug}.html"
        
        with open(md_path, "w") as f:
            f.write(md)
        with open(html_path, "w") as f:
            f.write(html)
        
        print(f"  ✓ {client['name']:30s} | Severity: {report['severity_score']}/10 | Level: {report['crisis_level_emoji']} {report['crisis_level'].upper():12s} | {report['incident_id']}")

    # Generate master summary
    summary_csv = f"{output_dir}/escalation_summary.csv"
    with open(summary_csv, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Incident ID", "Client", "Scenario", "Industry", "Severity", "Crisis Level", "Response Target", "Escalation Path"])
        for r in reports:
            writer.writerow([
                r["incident_id"], r["client_name"], r["scenario"], r["industry"],
                f"{r['severity_score']}/10", r["crisis_level"].upper(),
                r["response_time_target"],
                " -> ".join([p.replace("_", " ").title() for p in r["escalation_path"]])
            ])

    print(f"\n✅ Generated {len(reports)} reports in {output_dir}/")
    print(f"   📊 Summary CSV: {summary_csv}")
    return reports

def run_single(scenario, industry, client_name="Demo Client"):
    severity = assess_severity(scenario, 7, 25000, 12, False, 5)
    data = {
        "incident_id": generate_incident_id(),
        "scenario": scenario,
        "industry": industry,
        "service_line": "ai_automation",
        "client_name": client_name,
        "severity": severity,
        "relationship_health": 5,
        "public_exposure": False,
        "financial_impact": 25000
    }
    report = generate_escalation_report(data)
    return report

# ──────────────────────────────────────────────────────────────
# CLI ENTRY POINT
# ──────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--mode":
        mode = sys.argv[2] if len(sys.argv) > 2 else "interactive"
        
        if mode == "batch":
            run_batch()
        elif mode == "single":
            scenario = sys.argv[4] if len(sys.argv) > 4 else "missed_sla"
            industry = sys.argv[6] if len(sys.argv) > 6 else "saas"
            report = run_single(scenario, industry)
            md = format_markdown_report(report)
            html = render_html(report)
            output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "escalation_outputs")
            os.makedirs(output_dir, exist_ok=True)
            base = f"{output_dir}/escalation_{report['incident_id']}"
            with open(f"{base}.md", "w") as f:
                f.write(md)
            with open(f"{base}.html", "w") as f:
                f.write(html)
            print(f"✅ Generated single report: {report['incident_id']}")
            print(f"   {base}.md")
            print(f"   {base}.html")
        else:
            run_interactive()
    else:
        run_interactive()
