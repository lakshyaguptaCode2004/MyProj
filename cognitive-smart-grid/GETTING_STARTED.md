# Getting Started Guide

## 🚀 Quick Start (5 minutes)

### 1. Install Dependencies
```bash
cd cognitive-smart-grid
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Generate Data & Test Pipeline
```bash
python setup_project.py
python run_pipeline.py
```

### 3. Train Models
```bash
# Forecasting (LSTM + Transformer)
python scripts/train_forecasting.py

# RL Agent (PPO)
python scripts/train_rl.py
```

### 4. Run Services
```bash
# Terminal 1: API
uvicorn api_backend.main:app --reload

# Terminal 2: Dashboard
streamlit run dashboard/app.py
```

## 📡 API Endpoints

### Forecasting
- `GET /forecast?hours_ahead=24` - 24-hour load forecast
- `GET /peak-risk` - Peak load risk assessment  
- `POST /analyze-feedback` - Analyze user preferences
- `POST /optimize-demand` - Get DR recommendations
- `GET /evaluation` - System performance metrics

### More at: http://localhost:8000/docs

## 📊 Dashboard
- **URL**: http://localhost:8501
- **Tabs**: Live Monitoring, Forecasting, Peak Detection, RL Optimization, Carbon Tracking

## 📁 Key Modules

| Module | Purpose | Status |
|--------|---------|--------|
| `preprocessing/` | Data pipeline | ✅ Ready |
| `forecasting/` | LSTM + Transformer | ✅ Ready |
| `peak_detection/` | Anomaly detection | ✅ Ready |
| `nlp_module/` | BERT + BERTopic | ✅ Ready |
| `rl_agent/` | PPO + MADDPG | ✅ Ready |
| `optimization/` | Carbon & cost optimizer | ✅ Ready |
| `explainability/` | SHAP + attention | ✅ Ready |
| `simulation/` | Digital twin | ✅ Ready |
| `api_backend/` | REST API | ✅ Ready |
| `dashboard/` | Streamlit UI | ✅ Ready |

## 📈 Expected Results

After full training:
- **Forecasting MAPE**: < 3%
- **Peak Detection Precision**: > 92%
- **Peak Reduction**: 15-25%
- **Cost Savings**: 10-20%
- **Carbon Reduction**: 15-30%

## 🧪 Testing
```bash
pytest tests/
python tests/test_modules.py
```

## 📚 Documentation

- **README.md** - Overview and features
- **Papers** - Research references in `research/paper/`
- **Notebooks** - Analysis in `notebooks/`

## 🐛 Troubleshooting

**CUDA not found?**
```
The system will automatically use CPU. For GPU:
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

**API won't start?**
```
Check if port 8000 is in use:
lsof -i :8000  # Linux/Mac
netstat -ano | findstr :8000  # Windows
```

**Dashboard issues?**
```
Clear cache: streamlit cache clear
Reinstall: pip install --upgrade streamlit
```

## 📝 License

MIT License

## 👥 Contributors

Smart Grid Research Team

---

**Questions?** Check the comprehensive documentation or create an issue.
