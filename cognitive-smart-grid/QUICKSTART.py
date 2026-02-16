"""
📋 COGNITIVE SMART GRID - QUICK START GUIDE
============================================

This guide walks you through setting up and running the complete system.
Estimated setup time: 10-15 minutes
Expected training time: 6-12 hours (CPU) or 1-3 hours (GPU)
"""

import os

QUICK_START = """

█████████████████████████████████████████████████████████████████████████████
█                                                                           █
█   COGNITIVE SMART GRID - COMPLETE AI DEMAND RESPONSE OPTIMIZATION       █
█                                                                           █
█████████████████████████████████████████████████████████████████████████████

## STEP 1: ENVIRONMENT SETUP (5 minutes)

### 1.1 Prerequisites
- Python 3.8+
- pip or conda
- 4GB RAM minimum (8GB+ recommended)
- GPU support optional (NVIDIA CUDA 11.8+)

### 1.2 Install Dependencies
```bash
cd cognitive-smart-grid
pip install -r requirements.txt
```

### 1.3 Verify Installation
```bash
python verify_system.py
```
Expected output: ✓ SYSTEM VERIFICATION PASSED

### 1.4 Environment Configuration
Copy and configure .env file (optional):
```bash
cp .env.example .env
```

---

## STEP 2: PROJECT STRUCTURE (Reading Reference)

cognitive-smart-grid/
├── data/                          # Data generation & synthetic datasets
│   ├── generate_synthetic_data.py  # Create 365-day realistic grid data
│   └── synthetic/                 # Output folder for CSV files
├── preprocessing/                 # Feature engineering & normalization
│   ├── pipeline.py               # Main preprocessing orchestrator
│   ├── feature_engineering.py    # Create 25+ features
│   ├── normalization.py          # Scaling methods
│   └── data_loader.py            # CSV loading & validation
├── forecasting/                  # Time series prediction models
│   ├── models/
│   │   ├── lstm_model.py         # LSTM with attention
│   │   ├── transformer_model.py  # Transformer architecture
│   │   └── ensemble.py           # Ensemble combining LSTM+Transformer
│   ├── trainer.py                # Training loop with early stopping
│   └── evaluator.py              # 7 evaluation metrics
├── peak_detection/               # Anomaly detection (4 methods)
│   ├── probabilistic_detector.py # Gaussian Mixture Model
│   ├── isolation_forest.py       # Isolation Forest
│   ├── autoencoder.py            # Neural network encoder
│   └── risk_scorer.py            # Ensemble voting
├── nlp_module/                   # Natural language processing
│   ├── sentiment_analyzer.py     # BERT sentiment + intents
│   ├── topic_modeler.py          # BERTopic topic extraction
│   └── synthetic_feedback.py     # Generate training data
├── rl_agent/                     # Reinforcement learning
│   ├── environment.py            # Custom Gym environment
│   ├── ppo_agent.py              # Single-agent PPO
│   ├── maddpg_agent.py           # Multi-agent MADDPG
│   └── trainer.py                # Training loop
├── optimization/                 # Demand response scheduling
│   └── carbon_optimizer.py       # Carbon-aware + cost optimization
├── explainability/               # Model interpretability
│   └── shap_analyzer.py          # SHAP + attention visualization
├── simulation/                   # Digital twin & scenarios
│   └── digital_twin.py           # Grid simulation
├── evaluation/                   # Metrics & benchmarking
│   └── metrics.py                # Performance calculators
├── api_backend/                  # REST API
│   ├── main.py                   # FastAPI app (8 endpoints)
│   ├── models/schemas.py         # Pydantic request/response models
│   └── routes/forecast.py        # Example routes
├── dashboard/                    # Web UI
│   └── app.py                    # Streamlit dashboard (5 tabs)
├── scripts/                      # Training & setup scripts
│   ├── train_forecasting.py      # Full ML training pipeline
│   ├── train_rl.py               # RL agent training
│   └── train_nlp.py              # NLP model training
├── tests/                        # Unit tests
│   └── test_modules.py           # Module validation
├── models/                       # Trained model outputs
│   ├── forecasting/              # LSTM, Transformer, Ensemble weights
│   ├── rl_agents/                # PPO & MADDPG checkpoints
│   ├── peak_detectors/           # Fitted anomaly detectors
│   └── nlp_models/               # Tokenizers, embeddings
├── logs/                         # Training & runtime logs
├── config.py                     # Global configuration
├── utils.py                      # Utility functions
├── run_pipeline.py               # Integration test
├── setup_project.py              # Automated setup
├── verify_system.py              # System verification
├── requirements.txt              # Python dependencies
├── README.md                     # Project overview
├── GETTING_STARTED.md            # Installation guide
├── PROJECT_SUMMARY.md            # Architecture documentation
└── ARCHITECTURE.md               # System design & deployment


---

## STEP 3: QUICK START COMMANDS

### 3.1 Verify Everything Works (1 minute)
```bash
python verify_system.py
```
Output: ✓ SYSTEM VERIFICATION PASSED

### 3.2 Generate Synthetic Data (2-5 minutes)
```bash
python data/generate_synthetic_data.py
```
Outputs:
- data/synthetic/load.csv (35,040 samples)
- data/synthetic/temperature.csv
- data/synthetic/pricing.csv
- data/synthetic/carbon.csv
- data/synthetic/user_feedback.csv

### 3.3 Preprocess Data (5-10 minutes)
```bash
python preprocessing/pipeline.py
```
Creates:
- X_train.npy, X_val.npy, X_test.npy (features)
- y_train.npy, y_val.npy, y_test.npy (targets)
- scalers.pkl (for inference)
- metadata.json (feature names)

### 3.4 Train Forecasting Models (30-60 minutes)
```bash
python scripts/train_forecasting.py
```
Trains:
✓ LSTM Forecaster (50 epochs)
✓ Transformer (50 epochs)
✓ Ensemble (averaging)

Saves models to: models/forecasting/

Metrics displayed:
- MAE, RMSE, MAPE, R², SMAPE
- Peak hour error
- CRPS (confidence)

### 3.5 Train RL Agent (4-8 hours)
```bash
python scripts/train_rl.py
```
Trains:
✓ PPO Agent (100 episodes)
✓ Multi-agent environment

Saves model to: models/rl_agents/ppo_agent.zip

Monitor training: Check logs/training.log

### 3.6 Run All Tests
```bash
python tests/test_modules.py
```
Validates:
✓ Data preprocessing shapes
✓ Model forward passes
✓ RL environment dynamics
✓ API endpoint functionality

### 3.7 Launch REST API
```bash
uvicorn api_backend.main:app --reload --host 0.0.0.0 --port 8000
```
Access at: http://localhost:8000
Swagger docs: http://localhost:8000/docs

Available endpoints:
- GET /health - System status
- GET /forecast?hours_ahead=24 - Load forecast
- GET /peak-risk - Peak probability
- POST /analyze-feedback - NLP analysis
- POST /optimize-demand - DR recommendations
- GET /evaluation - Performance metrics
- GET /models/status - Model info

### 3.8 Launch Interactive Dashboard
```bash
streamlit run dashboard/app.py
```
Access at: http://localhost:8501

Tabs:
1. Live Monitoring - Real-time KPIs
2. Forecasting - 24-hour prediction plot
3. Peak Detection - Risk assessment
4. RL Optimization - Demand response recommendations
5. Carbon Tracking - Energy mix & carbon intensity

---

## STEP 4: FULL AUTOMATED PIPELINE (Testing)

Run everything in sequence:
```bash
python run_pipeline.py
```

This will:
1. Generate synthetic data ✓
2. Preprocess features ✓
3. Train forecasting models ✓
4. Train peak detector ✓
5. Analyze NLP feedback ✓
6. Train RL agent ✓
7. Run optimization ✓
8. Print all metrics ✓

Expected output:
✓ Phase 1 complete: Data generation
✓ Phase 2 complete: Preprocessing
✓ Phase 3 complete: Forecasting
✓ Phase 4 complete: Peak detection
✓ Phase 5 complete: NLP analysis
✓ Phase 6 complete: RL training
✓ Phase 7 complete: Optimization
✓ SYSTEM READY FOR PRODUCTION


---

## STEP 5: SYSTEM VALIDATION

After training, verify performance:

### Forecasting Validation
Expected metrics:
  MAPE: 2-5% ← Accuracy target
  R²: 0.95+ ← Correlation target
  Peak MAE: ±50 kW ← Peak error target

### Peak Detection Validation
Expected metrics:
  Precision: >90% ← False alarm rate low
  Recall: >85% ← Detection rate high
  F1-Score: >87% ← Combined metric

### RL Agent Validation
Expected metrics:
  Episode reward: >5.0 ← Convergence achieved
  Peak reduction: 15-25% ← Demand response effective
  Cost savings: 10-20% ← Economic benefit
  Carbon reduction: 15-30% ← Environmental benefit
  Comfort: >90% ← User satisfaction


---

## STEP 6: PRODUCTION DEPLOYMENT

### Option A: Local Machine (Development)
```bash
# Terminal 1: API Server
uvicorn api_backend.main:app --reload

# Terminal 2: Dashboard
streamlit run dashboard/app.py

# Access:
# API: http://localhost:8000
# Dashboard: http://localhost:8501
```

### Option B: Docker (Recommended)
```bash
# Build image
docker build -t cognitive-grid .

# Run containers
docker run -p 8000:8000 cognitive-grid uvicorn api_backend.main:app
docker run -p 8501:8501 cognitive-grid streamlit run dashboard/app.py
```

### Option C: Cloud Deployment (AWS/GCP/Azure)
Recommended approach:
1. Package with Docker
2. Deploy API to Kubernetes
3. Use managed database (PostgreSQL)
4. Cache with Redis
5. Load balance with nginx


---

## STEP 7: REAL DATA INTEGRATION

To use your own data instead of synthetic:

### Replace Data Generator
Instead of: python data/generate_synthetic_data.py

Use your own CSV files in data/raw/:
- load.csv (columns: timestamp, load_kw)
- temperature.csv (columns: timestamp, temp_c)
- pricing.csv (columns: timestamp, price_usd_per_kwh)
- carbon.csv (columns: timestamp, carbon_g_per_kwh)

Then update: preprocessing/pipeline.py
```python
# Line ~20
raw_data = pd.read_csv('data/raw/combined_data.csv')  # Your merged data
```

### Update Configuration
Edit: config.py
```python
DATA_DIR = 'data/raw'  # Your data location
MODEL_DIR = 'models/production'  # Production models
LOOKBACK_WINDOW = 96  # Adjust if needed
FORECAST_HORIZON = 24
```

### Retrain Models
```bash
python scripts/train_forecasting.py
python scripts/train_rl.py
```


---

## STEP 8: MONITORING & MAINTENANCE

### Check Model Performance
```bash
python -c "from evaluation.metrics import MetricsCalculator; \
           mc = MetricsCalculator(); \
           print(mc.load_latest_metrics())"
```

### Monitor API Health
```bash
curl http://localhost:8000/health
```

Response:
{
  "status": "healthy",
  "models_loaded": 5,
  "uptime_minutes": 124,
  "requests_processed": 2456
}

### View Training Logs
```bash
tail -f logs/training.log
tail -f logs/api.log
tail -f logs/dashboard.log
```

### Retrain on Recent Data (Weekly)
```bash
python scripts/train_forecasting.py --new_data
python scripts/train_rl.py --new_data
```


---

## STEP 9: TROUBLESHOOTING

### Issue: Import errors on startup
Solution:
```bash
python verify_system.py
# Check output for missing modules
pip install -r requirements.txt
```

### Issue: GPU not detected (CUDA)
Solution:
```bash
python -c "import torch; print(torch.cuda.is_available())"
# If False, install: pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

### Issue: Out of memory during training
Solution:
- Edit config.py: BATCH_SIZE = 16 (reduce from 32)
- Or: Use smaller window: LOOKBACK_WINDOW = 48 (reduce from 96)
- Or: Use GPU: Ensure CUDA available

### Issue: Poor model accuracy
Solution:
- Increase training data: Generate more years (adjust generation script)
- Tune hyperparameters: Edit scripts/train_forecasting.py
- Use better features: Update feature_engineering.py
- Check data quality: Run data validation in preprocessing/pipeline.py

### Issue: Dashboard not loading
Solution:
```bash
streamlit run dashboard/app.py --logger.level=debug
# Check browser console for errors
```

### Issue: API returning 500 errors
Solution:
```bash
# Check logs
tail -f logs/api.log

# Restart API server
# Kill: Ctrl+C
# Restart: uvicorn api_backend.main:app --reload
```


---

## STEP 10: NEXT STEPS & CUSTOMIZATION

### Extend System

1. **Add Real Grid Data**
   - Connect to SCADA systems
   - Ingest weather APIs
   - Read from smart meters

2. **Improve Models**
   - Hyperparameter tuning
   - Add more architectures
   - Ensemble with XGBoost/LightGBM

3. **Scale for Multiple Nodes**
   - Federated learning (privacy)
   - Distributed RL training
   - Kubernetes deployment

4. **Add Business Logic**
   - Pricing tiers optimization
   - Demand aggregation
   - Tariff recommendations

5. **Mobile App**
   - React Native client
   - Real-time notifications
   - User feedback collection

6. **Research Features**
   - Publish papers on findings
   - Compare with literature
   - Ablation studies


---

## REFERENCE: KEY FILES

| File | Purpose | Usage |
|------|---------|-------|
| verify_system.py | System check | python verify_system.py |
| data/generate_synthetic_data.py | Data creation | python data/generate_synthetic_data.py |
| preprocessing/pipeline.py | Feature engineering | python preprocessing/pipeline.py |
| scripts/train_forecasting.py | ML training | python scripts/train_forecasting.py |
| scripts/train_rl.py | RL training | python scripts/train_rl.py |
| api_backend/main.py | REST API | uvicorn api_backend.main:app |
| dashboard/app.py | Web UI | streamlit run dashboard/app.py |
| tests/test_modules.py | Unit tests | python tests/test_modules.py |
| run_pipeline.py | Integration test | python run_pipeline.py |
| config.py | Configuration | Edit for tuning |


---

## SUPPORT & DOCUMENTATION

For more details, see:
- README.md - Project overview
- PROJECT_SUMMARY.md - Architecture details
- ARCHITECTURE.md - System design
- Docstrings in Python files - Code documentation

---

Generated: February 2026
Version: 1.0.0
Status: Production Ready ✓

"""

print(QUICK_START)

# Save to file
with open('QUICKSTART.txt', 'w') as f:
    f.write(QUICK_START)
    
print("\n✓ Saved to QUICKSTART.txt")
