"""Configuration for peak detection"""

# Probabilistic Detector
PROB_DETECTOR_N_COMPONENTS = 2
PROB_DETECTOR_CONTAMINATION = 0.1

# Statistical Detector
STAT_DETECTOR_WINDOW_SIZE = 96
STAT_DETECTOR_THRESHOLD_STD = 2.5

# Isolation Forest
ISO_FOREST_CONTAMINATION = 0.1
ISO_FOREST_N_ESTIMATORS = 100

# Autoencoder
AE_INPUT_SIZE = 50
AE_HIDDEN_SIZES = [64, 32]
AE_EPOCHS = 50
AE_BATCH_SIZE = 32
AE_LEARNING_RATE = 0.001

# Ensemble
ENSEMBLE_WEIGHTS = {
    'probabilistic': 0.3,
    'isolation_forest': 0.3,
    'autoencoder': 0.4
}

# Peak threshold
PEAK_THRESHOLD = 0.5

# Metrics
PRECISION_TARGET = 0.90
RECALL_TARGET = 0.90
