"""Installation and setup script"""

import subprocess
import sys
from pathlib import Path

def install_dependencies():
    """Install required dependencies"""
    print("Installing dependencies...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    print("✓ Dependencies installed")

def create_directories():
    """Create necessary directories"""
    dirs = [
        "data/raw",
        "data/synthetic", 
        "data/processed",
        "models/forecasting",
        "models/rl_agents",
        "models/nlp",
        "outputs/figures",
        "outputs/tables",
        "outputs/reports",
        "outputs/logs"
    ]
    
    for d in dirs:
        Path(d).mkdir(parents=True, exist_ok=True)
    
    print("✓ Directories created")

def test_installation():
    """Test that key modules import correctly"""
    modules = [
        "torch",
        "tensorflow",
        "transformers",
        "sklearn",
        "fastapi",
        "streamlit"
    ]
    
    print("Testing imports...")
    for module in modules:
        try:
            __import__(module)
            print(f"   ✓ {module}")
        except ImportError:
            print(f"   ✗ {module} - NOT INSTALLED")
    
    print("✓ Import test complete")

if __name__ == "__main__":
    print("\n" + "="*50)
    print("  COGNITIVE SMART GRID - SETUP")
    print("="*50 + "\n")
    
    install_dependencies()
    create_directories()
    test_installation()
    
    print("\n" + "="*50)
    print("  ✅ SETUP COMPLETE")
    print("="*50)
    print("""
    Next steps:
    1. python run_pipeline.py       # Test pipeline
    2. python scripts/train_forecasting.py   # Train models
    3. uvicorn api_backend.main:app --reload  # Start API
    4. streamlit run dashboard/app.py         # Launch dashboard
    """)
