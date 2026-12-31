"""TrustModel independent HIPAA trust scoring for Hippocratic AI patient interactions."""
from .scorer import score_patient_interaction, generate_procurement_report

__all__ = ["score_patient_interaction", "generate_procurement_report"]
__version__ = "0.1.0"
