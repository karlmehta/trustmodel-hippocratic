# trustmodel-hippocratic

**TrustModel + Hippocratic AI — independent HIPAA TrustScore for patient-facing AI.**

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![TrustScore](https://trustmodel.ai/badge/trustmodel-hippocratic.svg)](https://trustmodel.ai/agents/trustmodel-hippocratic)

Hippocratic AI builds AI agents specifically designed for safe, empathetic patient interactions. TrustModel adds an independently auditable TrustScore — a format that hospital procurement teams and regulators can verify externally, complementing the platform's built-in safety principles.

## Quick Start

```bash
pip install trustmodel
```

```python
from trustmodel_hippocratic import score_patient_interaction

# Always use de-identified / synthetic data until BAA is in place
result = score_patient_interaction(
    transcript="Patient reports medication adherence...",
    agent_id="care-navigator-v2",
    api_key="tm-..."
)
print(result["trust_score"])     # e.g. 94 / 100
print(result["hipaa_flags"])     # PHI handling signals
print(result["agentcert_url"])   # Verifiable by hospital procurement
```

Generate a procurement report for health system buyers:

```python
from trustmodel_hippocratic import generate_procurement_report

report = generate_procurement_report(
    agent_id="care-navigator-v2",
    sample_transcripts=synthetic_transcripts,
    api_key="tm-..."
)
# aggregate_trust_score, pass_rate, recommendation
```

## Compliance Frameworks

HIPAA · ONC HTI-1 · FDA SaMD · NIST AI RMF · Joint Commission · CMS

## Who uses this

- Health systems and payers procuring patient-facing AI — independent TrustScore supplements vendor's own safety documentation for procurement and board reporting
- Hospital Chief AI Officers — audit-ready trust record for every patient interaction
- Care navigation teams — continuous TrustScore monitoring catches clinical accuracy drift before it affects patient outcomes

## Related

- [trustmodel-evals](https://github.com/karlmehta/trustmodel-evals) — Braintrust-compatible compliance scorers
- [trustmodel.ai/developers/hippocratic](https://trustmodel.ai/developers/hippocratic) — Full integration guide

---

Built with ❤️ by [TrustModel.ai](https://trustmodel.ai) — the AI Assurance Control Plane.
