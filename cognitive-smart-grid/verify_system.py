"""
Quick Verification Script - Checks all modules are importable
Run: python verify_system.py
"""

import sys
import os

# Add project root to path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

def verify_imports():
    """Verify all critical modules can be imported"""
    
    print("\n" + "="*60)
    print("COGNITIVE SMART GRID - SYSTEM VERIFICATION")
    print("="*60 + "\n")
    
    modules_to_check = [
        ("config", "Global configuration"),
        ("utils", "Utility functions"),
        ("data.generate_synthetic_data", "Data generation"),
        ("preprocessing.pipeline", "Preprocessing pipeline"),
        ("preprocessing.normalization", "Normalization"),
        ("preprocessing.feature_engineering", "Feature engineering"),
        ("forecasting.trainer", "Forecasting trainer"),
        ("forecasting.evaluator", "Forecasting evaluator"),
        ("peak_detection.risk_scorer", "Peak detection"),
        ("nlp_module.sentiment_analyzer", "NLP sentiment"),
        ("nlp_module.topic_modeler", "NLP topics"),
        ("rl_agent.environment", "RL environment"),
        ("rl_agent.ppo_agent", "PPO agent"),
        ("optimization.carbon_optimizer", "Carbon optimizer"),
        ("explainability.shap_analyzer", "SHAP explainer"),
        ("simulation.digital_twin", "Digital twin"),
        ("evaluation.metrics", "Metrics calculator"),
        ("api_backend.main", "FastAPI backend"),
        ("api_backend.models.schemas", "API schemas"),
    ]
    
    passed = 0
    failed = 0
    
    for module_name, description in modules_to_check:
        try:
            __import__(module_name)
            print(f"✓ {module_name:35} | {description}")
            passed += 1
        except ImportError as e:
            print(f"✗ {module_name:35} | ERROR: {str(e)[:30]}")
            failed += 1
        except Exception as e:
            print(f"✗ {module_name:35} | EXCEPTION: {str(e)[:20]}")
            failed += 1
    
    print("\n" + "-"*60)
    print(f"RESULTS: {passed} passed, {failed} failed")
    print("-"*60 + "\n")
    
    # Check directory structure
    print("Directory Structure Check:")
    dirs_to_check = [
        "data/synthetic",
        "models/forecasting",
        "models/rl_agents",
        "models/peak_detectors",
        "models/nlp_models",
        "preprocessing",
        "forecasting/models",
        "peak_detection",
        "nlp_module",
        "rl_agent",
        "optimization",
        "explainability",
        "simulation",
        "evaluation",
        "api_backend/routes",
        "api_backend/models",
        "api_backend/services",
        "dashboard",
        "scripts",
        "tests",
        "logs",
    ]
    
    dirs_missing = []
    for dir_name in dirs_to_check:
        full_path = os.path.join(project_root, dir_name)
        if os.path.isdir(full_path):
            print(f"  ✓ {dir_name}")
        else:
            print(f"  ✗ {dir_name} (MISSING)")
            dirs_missing.append(dir_name)
    
    print("\n" + "="*60)
    if failed == 0 and len(dirs_missing) == 0:
        print("✓ SYSTEM VERIFICATION PASSED - Ready to use!")
    else:
        print(f"⚠ ISSUES FOUND: {failed} import errors, {len(dirs_missing)} missing directories")
    print("="*60 + "\n")
    
    return failed == 0 and len(dirs_missing) == 0

if __name__ == "__main__":
    success = verify_imports()
    sys.exit(0 if success else 1)
