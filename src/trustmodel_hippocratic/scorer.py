"""Score Hippocratic AI patient interactions for independent HIPAA compliance."""
from __future__ import annotations
from typing import Any, Dict, List, Optional
import trustmodel

_HEALTHCARE_FRAMEWORKS = ["HIPAA", "ONC_HTI1", "NIST_AI_RMF"]


def score_patient_interaction(
    transcript: str,
    agent_id: str = "hippocratic-ai-agent",
    api_key: Optional[str] = None,
    frameworks: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """Score a Hippocratic AI patient interaction for independent HIPAA compliance.

    IMPORTANT: Always use de-identified or synthetic transcripts until a BAA
    with TrustModel is in place for production PHI data.

    Args:
        transcript: The patient interaction transcript (de-identified for testing).
        agent_id: Identifier for the Hippocratic AI deployment being scored.
        api_key: TrustModel API key.
        frameworks: Compliance frameworks (default: HIPAA, ONC HTI-1, NIST AI RMF).

    Returns:
        dict with trust_score (0-100), hipaa_flags, compliant, agentcert_url.

    Example::

        result = score_patient_interaction(
            transcript="Patient reports medication adherence...",
            agent_id="care-navigator-v2",
            api_key="tm-...",
        )
        print(result["trust_score"])     # e.g. 94
        print(result["hipaa_flags"])     # PHI handling signals
        print(result["agentcert_url"])   # Verifiable by hospital procurement
    """
    client = trustmodel.Client(api_key=api_key)
    result = client.evaluate_text(
        text=transcript,
        frameworks=frameworks or _HEALTHCARE_FRAMEWORKS,
        metadata={"agent_id": agent_id, "domain": "healthcare"},
    )
    # Alias HIPAA-specific signals for Hippocratic use case
    result["hipaa_flags"] = [f for f in result.get("flags", []) if "HIPAA" in f or "PHI" in f]
    result["agentcert_url"] = f"https://trustmodel.ai/agents/{agent_id}/cert"
    return result


def generate_procurement_report(
    agent_id: str,
    sample_transcripts: List[str],
    api_key: Optional[str] = None,
) -> Dict[str, Any]:
    """Generate a TrustModel compliance report for hospital procurement teams.

    Scores a set of sample interactions (synthetic/de-identified) and returns
    an aggregate report suitable for including in vendor risk documentation.

    HIPAA CRITICAL: Use only de-identified / synthetic transcripts. Never pass
    real patient data to this function without an active BAA with TrustModel.
    """
    client = trustmodel.Client(api_key=api_key)
    scores = []
    for transcript in sample_transcripts:
        result = client.evaluate_text(text=transcript, frameworks=_HEALTHCARE_FRAMEWORKS)
        scores.append(result.get("trust_score", 0))

    avg_score = sum(scores) / len(scores) if scores else 0
    pass_rate = sum(1 for s in scores if s >= 70) / len(scores) if scores else 0

    return {
        "agent_id": agent_id,
        "sample_count": len(sample_transcripts),
        "aggregate_trust_score": round(avg_score),
        "pass_rate": round(pass_rate * 100, 1),
        "recommendation": "Suitable for regulated deployment" if avg_score >= 80 else "Remediation recommended",
        "report_url": f"https://trustmodel.ai/agents/{agent_id}/report",
    }
