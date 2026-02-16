"""SHAP Explainability Analysis"""

import numpy as np
import shap
from typing import Dict, List

class SHAPExplainer:
    """SHAP-based model explanations"""
    
    def __init__(self, model, background_data: np.ndarray):
        """Initialize SHAP explainer
        
        Args:
            model: Model to explain
            background_data: Background data for SHAP
        """
        self.model = model
        self.explainer = None
        self.background_data = background_data
        self._initialize_explainer()
    
    def _initialize_explainer(self):
        """Initialize explainer based on model type"""
        try:
            self.explainer = shap.KernelExplainer(
                self.model.predict if hasattr(self.model, 'predict') else self.model,
                self.background_data
            )
        except:
            self.explainer = None
    
    def explain_prediction(self, X: np.ndarray, top_n=5) -> Dict:
        """Explain individual prediction
        
        Args:
            X: Input sample (can be 1D or 2D)
            top_n: Number of top features to show
        
        Returns:
            Dictionary with feature importance
        """
        if self.explainer is None:
            return {'error': 'Explainer not initialized'}
        
        # Ensure 2D
        if len(X.shape) == 1:
            X = X.reshape(1, -1)
        
        try:
            shap_values = self.explainer.shap_values(X)
            
            if isinstance(shap_values, list):
                shap_values = shap_values[0]  # For multi-class
            
            # Get absolute importance
            importance = np.abs(shap_values[0])
            top_indices = np.argsort(importance)[-top_n:][::-1]
            
            explanation = {
                'top_features': {
                    f'feature_{idx}': {
                        'importance': float(importance[idx]),
                        'shap_value': float(shap_values[0, idx]),
                        'value': float(X[0, idx]) if idx < X.shape[1] else None
                    }
                    for idx in top_indices
                },
                'prediction_change': float(np.sum(shap_values)),
                'base_value': float(self.explainer.expected_value)
            }
            
            return explanation
        
        except Exception as e:
            return {'error': str(e)}
    
    def feature_importance(self, X: np.ndarray) -> Dict:
        """Get feature importance across multiple samples
        
        Args:
            X: Multiple input samples
        
        Returns:
            Feature importance ranking
        """
        if self.explainer is None:
            return {}
        
        try:
            shap_values = self.explainer.shap_values(X)
            
            if isinstance(shap_values, list):
                shap_values = shap_values[0]
            
            mean_importance = np.mean(np.abs(shap_values), axis=0)
            
            feature_importance = {
                f'feature_{i}': float(imp)
                for i, imp in enumerate(mean_importance)
            }
            
            return dict(sorted(
                feature_importance.items(),
                key=lambda x: x[1],
                reverse=True
            ))
        
        except Exception as e:
            return {'error': str(e)}


class AttentionVisualizer:
    """Visualize attention weights from Transformer models"""
    
    @staticmethod
    def analyze_attention(attention_weights: np.ndarray) -> Dict:
        """Analyze attention patterns
        
        Args:
            attention_weights: (seq_len,) or (batch, seq_len) array
        
        Returns:
            Attention analysis
        """
        if len(attention_weights.shape) > 1:
            attention_weights = attention_weights.mean(axis=0)
        
        # Find most attended timesteps
        top_indices = np.argsort(attention_weights)[-5:][::-1]
        
        analysis = {
            'mean_attention': float(np.mean(attention_weights)),
            'std_attention': float(np.std(attention_weights)),
            'max_attention': float(np.max(attention_weights)),
            'min_attention': float(np.min(attention_weights)),
            'top_attended_timesteps': {
                int(idx): float(attention_weights[idx])
                for idx in top_indices
            }
        }
        
        return analysis
    
    @staticmethod
    def attention_heatmap_data(attention_weights: np.ndarray) -> Dict:
        """Generate data for attention heatmap visualization
        
        Args:
            attention_weights: (seq_len,) array
        
        Returns:
            Formatted data for plotting
        """
        # Reshape for visualization
        heatmap_data = attention_weights.reshape(-1, 1)
        
        return {
            'data': heatmap_data.tolist(),
            'timestamps': list(range(len(attention_weights))),
            'color_scale': 'Blues'
        }


class RLExplainer:
    """Explain RL agent decisions"""
    
    @staticmethod
    def explain_action(state: np.ndarray, action: np.ndarray,
                      reward: float, next_state: np.ndarray) -> Dict:
        """Explain RL action taken
        
        Args:
            state: Current state
            action: Action taken
            reward: Reward received
            next_state: Resulting state
        
        Returns:
            Action explanation
        """
        # State changes
        state_changes = next_state - state
        
        # Identify which state variables changed most
        max_change_idx = np.argmax(np.abs(state_changes))
        
        explanation = {
            'action_description': f"Appliance {'on' if action > 0 else 'off' if action < 0 else 'normal'}",
            'action_value': float(action),
            'reward_received': float(reward),
            'primary_state_change': {
                'variable': f'state_{max_change_idx}',
                'change_magnitude': float(state_changes[max_change_idx])
            },
            'state_components': {
                'load_change': float(state_changes[0]) if len(state_changes) > 0 else 0,
                'price_change': float(state_changes[1]) if len(state_changes) > 1 else 0
            }
        }
        
        return explanation
    
    @staticmethod
    def trajectory_analysis(trajectory: List[Dict]) -> Dict:
        """Analyze RL trajectory
        
        Args:
            trajectory: List of (state, action, reward, next_state) dicts
        
        Returns:
            Trajectory analysis
        """
        total_reward = sum(t['reward'] for t in trajectory)
        avg_reward = total_reward / len(trajectory) if trajectory else 0
        
        actions = [t['action'] for t in trajectory]
        action_changes = np.sum(np.abs(np.diff(actions)))
        
        analysis = {
            'trajectory_length': len(trajectory),
            'total_reward': float(total_reward),
            'average_reward': float(avg_reward),
            'action_changes': float(action_changes),
            'avg_action_magnitude': float(np.mean(np.abs(actions))) if actions else 0
        }
        
        return analysis
