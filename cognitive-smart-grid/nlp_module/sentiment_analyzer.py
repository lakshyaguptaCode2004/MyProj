"""BERT-based Sentiment Analysis"""

import numpy as np
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
from typing import Dict, List

class BERTSentimentAnalyzer:
    """Sentiment analysis using BERT"""
    
    def __init__(self, model_name="distilbert-base-uncased-finetuned-sst-2-english"):
        """Initialize BERT sentiment analyzer"""
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSequenceClassification.from_pretrained(model_name)
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        self.model.to(self.device)
        self.model.eval()
    
    def analyze(self, texts: List[str]) -> Dict:
        """Analyze sentiment of texts
        
        Args:
            texts: List of text strings
        
        Returns:
            Dictionary with sentiment scores and labels
        """
        results = {
            'text': texts,
            'sentiment_label': [],
            'sentiment_score': [],
            'confidence': []
        }
        
        for text in texts:
            inputs = self.tokenizer(
                text, return_tensors="pt", 
                truncation=True, max_length=512
            ).to(self.device)
            
            with torch.no_grad():
                outputs = self.model(**inputs)
                logits = outputs.logits
            
            probs = torch.softmax(logits, dim=-1)
            label_id = torch.argmax(probs, dim=-1).item()
            confidence = probs[0, label_id].item()
            
            # Map label: 0=negative, 1=positive
            label = "positive" if label_id == 1 else "negative"
            score = confidence if label == "positive" else 1 - confidence
            
            results['sentiment_label'].append(label)
            results['sentiment_score'].append(score)
            results['confidence'].append(confidence)
        
        return results
    
    def get_embeddings(self, texts: List[str]) -> np.ndarray:
        """Get BERT embeddings for texts"""
        embeddings = []
        
        for text in texts:
            inputs = self.tokenizer(
                text, return_tensors="pt",
                truncation=True, max_length=512
            ).to(self.device)
            
            with torch.no_grad():
                outputs = self.model(**inputs, output_hidden_states=True)
                # Use last layer as embedding
                embedding = outputs.hidden_states[-1][:, 0, :].cpu().numpy()
            
            embeddings.append(embedding.flatten())
        
        return np.array(embeddings)


class IntentClassifier:
    """Classify user intent from text"""
    
    def __init__(self):
        self.intent_keywords = {
            'comfort': ['comfort', 'temperature', 'cold', 'hot', 'comfortable', 'hvac', 'ac'],
            'cost': ['cost', 'price', 'expensive', 'cheap', 'minimize', 'save', 'money'],
            'environment': ['environment', 'carbon', 'green', 'renewable', 'sustainable', 'eco'],
            'flexibility': ['shift', 'delay', 'flexible', 'can', 'willing', 'postpone']
        }
    
    def classify(self, text: str) -> Dict:
        """Classify user intent"""
        text_lower = text.lower()
        intent_scores = {}
        
        for intent, keywords in self.intent_keywords.items():
            score = sum(1 for kw in keywords if kw in text_lower)
            intent_scores[intent] = score
        
        # Normalize
        total = sum(intent_scores.values())
        if total > 0:
            for intent in intent_scores:
                intent_scores[intent] /= total
        
        primary_intent = max(intent_scores, key=intent_scores.get)
        
        return {
            'primary_intent': primary_intent,
            'intent_scores': intent_scores,
            'confidence': intent_scores[primary_intent]
        }


class ConstraintExtractor:
    """Extract constraints from user text"""
    
    def __init__(self):
        self.constraint_patterns = {
            'no_shift': ['don\'t', 'do not', 'cannot', 'can\'t', 'must not'],
            'time_constraint': ['morning', 'afternoon', 'evening', 'night', 'time'],
            'duration_constraint': ['hours', 'minutes', 'delay', 'wait'],
            'temperature_constraint': ['above', 'below', 'at least', 'maximum']
        }
    
    def extract(self, text: str) -> Dict:
        """Extract constraints from text"""
        text_lower = text.lower()
        constraints = {}
        
        for constraint_type, keywords in self.constraint_patterns.items():
            found = any(kw in text_lower for kw in keywords)
            constraints[constraint_type] = found
        
        return {
            'text': text,
            'constraints': constraints,
            'num_constraints': sum(constraints.values())
        }
