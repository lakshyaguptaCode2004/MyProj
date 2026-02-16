"""Main entry point for complete pipeline execution"""

import sys
sys.path.insert(0, '.')

def main():
    """Execute complete pipeline"""
    
    print("\n" + "="*70)
    print("  🚀 COGNITIVE SMART GRID - COMPLETE PIPELINE EXECUTION")
    print("="*70)
    
    # Phase 1: Generate Data
    print("\n📊 PHASE 1: Generating Synthetic Data...")
    try:
        from data.generate_synthetic_data import SmartGridDataGenerator
        gen = SmartGridDataGenerator(num_days=30, freq_min=15)
        gen.save_all()
        print("   ✅ Data generation complete")
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return
    
    # Phase 2: Preprocessing
    print("\n🔨 PHASE 2: Preprocessing Data...")
    try:
        from preprocessing.pipeline import PreprocessingPipeline
        pipeline = PreprocessingPipeline()
        data = pipeline.run()
        print("   ✅ Preprocessing complete")
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return
    
    # Phase 3: Peak Detection
    print("\n🎯 PHASE 3: Setting up Peak Detection...")
    try:
        from peak_detection.probabilistic_detector import ProbabilisticPeakDetector
        from peak_detection.isolation_forest import IsolationForestAnomalyDetector
        
        detector_prob = ProbabilisticPeakDetector()
        detector_prob.fit(data['y_train'].reshape(-1, 1))
        
        detector_iso = IsolationForestAnomalyDetector()
        detector_iso.fit(data['X_train'])
        
        print("   ✅ Peak detection models fitted")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    # Phase 4: NLP Module
    print("\n📝 PHASE 4: Initializing NLP Module...")
    try:
        from nlp_module.sentiment_analyzer import BERTSentimentAnalyzer
        from nlp_module.synthetic_feedback import SyntheticFeedbackGenerator
        
        # Generate synthetic feedback
        feedback_gen = SyntheticFeedbackGenerator()
        feedback_data = feedback_gen.generate_all(n_per_category=50)
        
        print(f"   ✅ Generated {len(feedback_data)} feedback samples")
    except Exception as e:
        print(f"   ⚠️  NLP warning: {e}")
    
    # Phase 5: RL Environment
    print("\n🤖 PHASE 5: Setting up RL Environment...")
    try:
        from rl_agent.environment import SmartGridEnvironment
        
        env = SmartGridEnvironment(max_steps=96, num_appliances=5)
        obs, _ = env.reset()
        print(f"   ✅ RL environment ready (obs shape: {obs.shape})")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    # Phase 6: Optimization
    print("\n⚙️  PHASE 6: Initializing Optimization...")
    try:
        from optimization.carbon_optimizer import CarbonAwareOptimizer
        optimizer = CarbonAwareOptimizer()
        print("   ✅ Optimization modules ready")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    # Phase 7: Digital Twin
    print("\n🌐 PHASE 7: Initializing Digital Twin...")
    try:
        from simulation.digital_twin import GridDigitalTwin
        twin = GridDigitalTwin(num_customers=100)
        print("   ✅ Digital twin ready")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    # Summary
    print("\n" + "="*70)
    print("  ✅ PIPELINE CONFIGURATION COMPLETE")
    print("="*70)
    print("""
    Ready to:
    1. Train forecasting models: python scripts/train_forecasting.py
    2. Train RL agent: python scripts/train_rl.py
    3. Launch API: uvicorn api_backend.main:app --reload
    4. Start dashboard: streamlit run dashboard/app.py
    
    Documentation: See README.md
    """)

if __name__ == "__main__":
    main()
