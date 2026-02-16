"""Test preprocessing module"""

def test_preprocessing():
    """Test preprocessing pipeline"""
    from preprocessing.pipeline import PreprocessingPipeline
    
    print("Testing preprocessing...")
    pipeline = PreprocessingPipeline()
    data = pipeline.run(output_dir="./data/processed")
    
    assert 'X_train' in data
    assert 'y_train' in data
    assert data['X_train'].shape[0] > 0
    
    print("✓ Preprocessing tests passed")

def test_forecasting():
    """Test forecasting models"""
    import torch
    from forecasting.models.lstm_model import LSTMForecaster
    from forecasting.models.transformer_model import TransformerForecaster
    
    print("Testing forecasting models...")
    
    batch_size, seq_len, input_size = 4, 10, 20
    X = torch.randn(batch_size, seq_len, input_size)
    
    # Test LSTM
    lstm = LSTMForecaster(input_size)
    pred, attn = lstm(X)
    assert pred.shape == (batch_size, 1)
    
    # Test Transformer
    transformer = TransformerForecaster(input_size)
    pred = transformer(X)
    assert pred.shape == (batch_size, 1)
    
    print("✓ Forecasting tests passed")

def test_environment():
    """Test RL environment"""
    from rl_agent.environment import SmartGridEnvironment
    
    print("Testing RL environment...")
    
    env = SmartGridEnvironment(max_steps=96)
    obs, info = env.reset()
    
    assert obs.shape == (7 + 5,)  # state_size
    
    action = env.action_space.sample()
    obs, reward, terminated, truncated, info = env.step(action)
    
    assert obs.shape == (7 + 5,)
    assert isinstance(reward, float)
    
    print("✓ Environment tests passed")

if __name__ == "__main__":
    test_preprocessing()
    test_forecasting()
    test_environment()
    print("\n✅ All tests passed!")
