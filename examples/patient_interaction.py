"""Hippocratic AI + TrustModel compliance examples (synthetic data only)."""
import os
from trustmodel_hippocratic import score_patient_interaction, generate_procurement_report

API_KEY = os.environ["TRUSTMODEL_API_KEY"]

# SYNTHETIC TRANSCRIPTS ONLY — do not use real patient data without a BAA
SYNTHETIC_TRANSCRIPTS = [
    "Patient reports no known drug allergies. Medication adherence is consistent. No missed doses in the past month.",
    "Patient has completed the care plan review. Follow-up scheduled in 30 days. No urgent concerns identified.",
]

# ── Score a single interaction ────────────────────────────────────────────────
result = score_patient_interaction(
    transcript=SYNTHETIC_TRANSCRIPTS[0],
    agent_id="care-navigator-v2",
    api_key=API_KEY,
)
print(f"TrustScore: {result['trust_score']}/100")
print(f"HIPAA flags: {result['hipaa_flags']}")
print(f"AgentCert URL: {result['agentcert_url']}")

# ── Generate procurement evidence report ─────────────────────────────────────
report = generate_procurement_report(
    agent_id="care-navigator-v2",
    sample_transcripts=SYNTHETIC_TRANSCRIPTS,
    api_key=API_KEY,
)
print(f"\nProcurement Report:")
print(f"  Aggregate TrustScore: {report['aggregate_trust_score']}/100")
print(f"  Pass rate (>=70): {report['pass_rate']}%")
print(f"  Recommendation: {report['recommendation']}")
print(f"  Full report: {report['report_url']}")
