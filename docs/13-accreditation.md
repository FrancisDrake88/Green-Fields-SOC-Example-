---
title: Accreditation (ATO/ATC)
nav_order: 9
---

# Security accreditation: Authority to Operate and Authority to Connect

**Scope (Andrew, 15 Dec 2026):** the organisation owns security accreditation. It prepares and assesses packages and gives internal sign-off for **Authority to Operate (ATO)** and **Authority to Connect (ATC)**. On government systems the **government Authorising Official (AO) signs**, and this function prepares and supports.

## Framework

| System type | Framework | Who signs |
|---|---|---|
| Internal enterprise, BU and OT systems | NIST RMF (SP 800-37 r2) with SP 800-53 r5 controls, tailored; ISA/IEC 62443 for OT | **Internal AO**: CISO, with delegates per BU for low-impact systems |
| Connection of a new system, site or OT network to the enterprise network | Internal ATC: interconnection agreement, minimum control baseline, scan and architecture review | Internal AO or delegate |
| CUI systems (DoD) | NIST SP 800-171 r2; CMMC Level 2 C3PAO assessment | C3PAO certifies; DoD contracting officer |
| Contractor-operated federal systems (civilian) | RMF, SP 800-53 r5 Moderate; FedRAMP for cloud | Agency AO |
| Classified collateral systems | DCSA Assessment and Authorization Process Manual (DAAPM) under 32 CFR 117 | DCSA AO |
| IC / SCI systems | ICD 503 | Customer AO |
| SAP systems | JSIG | Programme AO |
| Connection to government networks | Agency or DISA connection approval | Government connection approver |

## Separation of duties

- The **SOC Director is not the AO** for the SOC's own enclave. The CIO or another executive signs it, so the SOC does not approve its own risk.
- **Security control assessors are independent** of the BU security partners and engineers who design the systems (SP 800-37 r2, Task A-1, assessor independence).
- GRC owns the control baseline; Accreditation owns assessment and the AO recommendation.

## Sizing (estimates, v0.5)

| Workload | Volume / yr | Effort each | FTE |
|---|---|---|---|
| Classified system ATOs and reauthorisations (~150 systems in 50 SCIFs, 3-year cycle) | ~50 | 0.25 FTE-yr (ISSM prepares; this team assesses and coordinates with DCSA, IC and programme AOs) | 12.5 |
| Civilian federal system ATOs (~15, 3-year cycle) | ~5 | 0.4 | 2.0 |
| Continuous monitoring of government systems | ~165 systems | 0.03 | 5.0 |
| Internal ATCs (new BU, OT, construction-site and project connections) | ~150 | 0.05 | 7.5 |
| Internal ATOs for high-impact systems (~60, 3-year cycle) | ~20 | 0.2 | 4.0 |
| Head, AO secretariat, tooling and metrics | — | — | 3.0 |
| **Total (sufficient tier)** | | | **~34** |

Allocation: 12 in the enterprise unit, 20 in Government (cleared), 2 in OT. Poor tier ×0.7 (backlog accepted); platinum ×1.3 (continuous ATO, automated evidence).

## Process

1. **Intake.** Every BU project registers with its BU security partner at its first gate. The partner sets the impact level (FIPS 199 / SP 800-60).
2. **Design.** The project security engineer builds controls in and produces the system security plan.
3. **Assess.** An independent assessor tests the controls and writes the security assessment report plus the plan of action and milestones (POA&M).
4. **Authorise.** An AO recommendation goes to the internal AO, or a package is submitted to the government AO.
5. **Monitor.** The SOC watches the system; ConMon findings feed the POA&M; reauthorise at three years or on significant change.

Tooling: a GRC platform with OSCAL-based packages where customers accept them, and evidence pulled automatically from the SOC data platform.
