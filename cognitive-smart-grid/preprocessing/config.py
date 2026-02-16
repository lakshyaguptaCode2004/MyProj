"""Configuration for preprocessing"""

import os
from pathlib import Path

# Paths
DATA_DIR = Path("./data")
SYNTHETIC_DATA_DIR = DATA_DIR / "synthetic"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
RAW_DATA_DIR = DATA_DIR / "raw"

# Preprocessing
TRAIN_RATIO = 0.7
VAL_RATIO = 0.15
TEST_RATIO = 0.15

# Feature engineering
ROLLING_WINDOWS = [4, 24, 96]  # 15min, 6hrs, 24hrs
LAG_WINDOWS = [1, 4, 24, 96]
DIFFERENCE_WINDOWS = [1, 24, 96]

# Normalization
SCALER_TYPE = 'standard'  # standard, minmax, robust
TARGET_SCALER_TYPE = 'standard'

# Output
SAVE_FIGURES = True
OUTPUT_DIR = Path("./outputs")
FIGURE_DIR = OUTPUT_DIR / "figures"
TABLE_DIR = OUTPUT_DIR / "tables"
REPORT_DIR = OUTPUT_DIR / "reports"
LOG_DIR = OUTPUT_DIR / "logs"

for d in [FIGURE_DIR, TABLE_DIR, REPORT_DIR, LOG_DIR]:
    d.mkdir(parents=True, exist_ok=True)
