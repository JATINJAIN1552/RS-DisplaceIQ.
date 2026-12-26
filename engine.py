"""Transparent, preliminary competitor displacement screening. Not an OEM cross-reference."""
from dataclasses import dataclass, asdict
from typing import List

@dataclass
class Opportunity:
    customer: str
    competitor: str
    model: str
    application: str
    racks: int
    age: int
    outage: str
    documents: bool
    channels: int
    integration: str
    diagnostic_need: bool
    budget_usd: float

CHECKS = [
    ('I/O and channel mapping', 'Obtain channel list, sensor types, ranges, and voting logic.'),
    ('Protection functions', 'Verify alarms, trips, relays, bypasses, voting and safety requirements.'),
    ('Sensor compatibility', 'Validate probes, drivers, wiring, barriers and calibration.'),
    ('Power and cabinet', 'Check supplies, redundancy, heat load, footprint and terminations.'),
    ('Integration and cybersecurity', 'Validate DCS interface, protocols, network segregation and security.'),
    ('Migration execution', 'Confirm outage window, cutover strategy, rollback and acceptance testing.'),
]

def assess(o: Opportunity):
    if o.racks < 0 or o.channels < 0 or o.age < 0 or o.budget_usd < 0:
        raise ValueError('Quantities and budget must not be negative')
    triggers = []
    if o.age >= 15: triggers.append('Aging installed base: discuss lifecycle and spares availability with customer.')
    if o.outage == 'Planned': triggers.append('Planned outage: investigate coordinated migration window.')
    if o.diagnostic_need: triggers.append('Diagnostic requirement: evaluate appropriate software and services.')
    if not o.documents: triggers.append('Missing as-built documentation: offer paid discovery or site survey.')
    if o.integration != 'None': triggers.append('Integration requirement: assess interfaces, testing and licenses.')
    readiness = 'Discovery required' if not o.documents or o.channels == 0 else ('Engineering feasibility review' if o.outage == 'Unknown' else 'Candidate for detailed assessment')
    # Transparent *engagement priority*, not probability of winning or technical compatibility.
    priority = min(100, (25 if o.age >= 15 else 10) + (20 if o.outage == 'Planned' else 0) + (20 if o.documents else 0) + (15 if o.channels > 0 else 0) + (10 if o.diagnostic_need else 0) + (10 if o.budget_usd > 0 else 0))
    return {
        'readiness': readiness,
        'engagement_priority': priority,
        'candidate_solution': 'AMS 6500 ATG feasibility assessment for machinery protection; no compatibility claim',
        'technical_checks': [{'topic': a, 'evidence_needed': b, 'status': 'Not verified'} for a,b in CHECKS],
        'opportunities': triggers,
        'next_actions': ['Request existing rack BOM, I/O list, drawings and cause-and-effect matrix', 'Confirm protection requirements, applicable standards and outage strategy', 'Ask product engineering to verify AMS 6500 ATG suitability', 'Develop approved configuration, cost and migration proposal'],
        'estimated_value': 'Not calculated: requires approved pricing and validated BOM',
    }
