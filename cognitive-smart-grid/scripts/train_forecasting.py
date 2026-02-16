"""Training script for forecasting models"""

import sys
sys.path.insert(0, '.')

import numpy as np
import torch
from pathlib import Path

# Import modules
from preprocessing.pipeline import PreprocessingPipeline
from forecasting.models.lstm_model import LSTMForecaster
from forecasting.models.transformer_model import TransformerForecaster
from forecasting.trainer import ForecasterTrainer
from forecasting.evaluator import ForecasterEvaluator

def train_forecasting_models():
    """Train all forecasting models"""
    
    print("\n" + "="*60)
    print("  FORECASTING MODELS TRAINING")
    print("="*60)
    
    # Step 1: Load and preprocess data
    print("\n1️⃣  Preprocessing data...")
    pipeline = PreprocessingPipeline()
    data = pipeline.run()
    
    X_train = data['X_train']
    y_train = data['y_train']
    X_val = data['X_val']
    y_val = data['y_val']
    X_test = data['X_test']
    y_test = data['y_test']
    
    # Convert to tensor format
    X_train_tensor = torch.FloatTensor(X_train).unsqueeze(1)  # Add sequence dimension
    X_val_tensor = torch.FloatTensor(X_val).unsqueeze(1)
    X_test_tensor = torch.FloatTensor(X_test).unsqueeze(1)
    
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f"   Using device: {device}")
    
    # Step 2: Train LSTM
    print("\n2️⃣  Training LSTM model...")
    lstm_model = LSTMForecaster(
        input_size=X_train.shape[1],
        hidden_size=128,
        num_layers=2,
        output_size=1
    )
    
    lstm_trainer = ForecasterTrainer(lstm_model, device=device)
    lstm_trainer.train(
        X_train_tensor.numpy(),
        y_train,
        X_val_tensor.numpy(),
        y_val,
        epochs=50,
        batch_size=32
    )
    
    # Evaluate LSTM
    with torch.no_grad():
        y_pred_lstm, _ = lstm_model(X_test_tensor.to(device))
        y_pred_lstm = y_pred_lstm.cpu().numpy().flatten()
    
    metrics_lstm = ForecasterEvaluator.evaluate(y_test, y_pred_lstm)
    ForecasterEvaluator.print_metrics(metrics_lstm, "LSTM")
    
    # Step 3: Train Transformer
    print("\n3️⃣  Training Transformer model...")
    transformer_model = TransformerForecaster(
        input_size=X_train.shape[1],
        d_model=64,
        nhead=4,
        num_layers=2
    )
    
    transformer_trainer = ForecasterTrainer(transformer_model, device=device)
    transformer_trainer.train(
        X_train_tensor.numpy(),
        y_train,
        X_val_tensor.numpy(),
        y_val,
        epochs=50,
        batch_size=32
    )
    
    # Evaluate Transformer
    with torch.no_grad():
        y_pred_transformer = transformer_model(X_test_tensor.to(device))
        y_pred_transformer = y_pred_transformer.cpu().numpy().flatten()
    
    metrics_transformer = ForecasterEvaluator.evaluate(y_test, y_pred_transformer)
    ForecasterEvaluator.print_metrics(metrics_transformer, "Transformer")
    
    # Step 4: Ensemble
    print("\n4️⃣  Creating ensemble...")
    y_pred_ensemble = (y_pred_lstm + y_pred_transformer) / 2
    metrics_ensemble = ForecasterEvaluator.evaluate(y_test, y_pred_ensemble)
    ForecasterEvaluator.print_metrics(metrics_ensemble, "Ensemble")
    
    # Save models
    print("\n5️⃣  Saving models...")
    Path("./models/forecasting").mkdir(parents=True, exist_ok=True)
    torch.save(lstm_model.state_dict(), "./models/forecasting/lstm_model.pt")
    torch.save(transformer_model.state_dict(), "./models/forecasting/transformer_model.pt")
    print("   ✓ Models saved")
    
    print("\n" + "="*60)
    print("  ✅ TRAINING COMPLETE")
    print("="*60 + "\n")

if __name__ == "__main__":
    train_forecasting_models()
