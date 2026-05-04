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
from .model_card import (
    ModelCard,
    build_model_card,
    generate as generate_model_card,
    render_markdown,
    write_model_card,
)

__all__ = [
    "explain_prediction",
    "generate_shap_heatmap",
    "get_band_contributions",
    "SHAPExplainer",
    "ModelCard",
    "build_model_card",
    "generate_model_card",
    "render_markdown",
    "write_model_card",
]
