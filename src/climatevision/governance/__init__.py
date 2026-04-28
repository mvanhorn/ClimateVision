"""
ClimateVision Governance Module

Provides responsible AI capabilities:
- SHAP-based explainability for segmentation predictions
- Regional bias and fairness auditing
- Anomaly detection for inference inputs/outputs
- Model audit trails and version tracking
"""

from .explainability import (
    explain_prediction,
    generate_shap_heatmap,
    get_band_contributions,
    SHAPExplainer,
)
from .bias_audit import (
    run_bias_audit,
    BiasAuditor,
    BiasReport,
    RegionMetrics,
    check_fairness_gate,
    SUPPORTED_REGIONS,
)

__all__ = [
    # Explainability
    "explain_prediction",
    "generate_shap_heatmap",
    "get_band_contributions",
    "SHAPExplainer",
    # Bias Audit
    "run_bias_audit",
    "BiasAuditor",
    "BiasReport",
    "RegionMetrics",
    "check_fairness_gate",
    "SUPPORTED_REGIONS",
]
