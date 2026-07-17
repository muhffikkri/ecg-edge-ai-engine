"""
src/app/config.py

Global configuration for ECG Wave Preprocessing Workbench.

This module centralizes all configurable parameters including:
- Project paths
- Dataset locations
- AI model locations
- DSP parameters
- Inference configuration
"""

from pathlib import Path
import logging

# =============================================================================
# PROJECT ROOT
# ========================================= ====================================

# src/app/config.py -> src -> project root
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# =============================================================================
# MODEL PATHS
# =============================================================================

MODEL_DIR = PROJECT_ROOT / "models" 

# =============================================================================
# DSP CONFIGURATION
# =============================================================================

TARGET_FS = 250.0
DEFAULT_LEADS = (0, 1, 2)

# Panjang sinyal yang diberikan ke CNN
MODEL_INPUT_LENGTH = 2500

# Preprocessing Defaults
WAVELET_DEFAULT = "db4"
WAVELET_LEVEL_DEFAULT = 4
MEDIAN_KERNEL_DEFAULT = 51
MEDIAN_KERNEL_500 = 101
BUTTERWORTH_LOWCUT = 0.5
BUTTERWORTH_HIGHCUT_DEFAULT = 45.0
BUTTERWORTH_HIGHCUT_250 = 100.0  # Used if src_fs >= 250 in offline BP

DEFAULT_CLIP_MIN = -5.0
DEFAULT_CLIP_MAX = 5.0

# =============================================================================
# AI MODEL CONFIGURATION
# =============================================================================

TARGET_CLASSES = (
    "Normal",
    "AF",
    "Takikardia",
    "Bradikardia",
)

# =============================================================================
# APPLICATION METADATA
# =============================================================================

PIPELINE_VERSION = "v1.0_research_grade"
APP_NAME = "ECG Inference Engine"
APP_DESCRIPTION = "ECG Filtering and Inference Engine"