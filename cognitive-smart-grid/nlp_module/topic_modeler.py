"""BERTopic for Topic Modeling of User Feedback"""

import numpy as np
from bertopic import BERTopic
from sklearn.feature_extraction.text import CountVectorizer
from typing import List, Dict

class UserPreferenceTopicModeler:
    """Topic modeling for user preference analysis"""
    
    def __init__(self, n_topics=5, language="english"):
        """Initialize topic modeler
        
        Args:
            n_topics: Number of topics
            language: Language for stopwords
        """
        self.n_topics = n_topics
        
        # Initialize BERTopic
        self.topic_model = BERTopic(
            language=language,
            calculate_probabilities=True,
            nr_topics=n_topics
        )
    
    def fit(self, texts: List[str]) -> Dict:
        """Fit topic model on texts
        
        Args:
            texts: List of user feedback texts
        
        Returns:
            Topics and probabilities
        """
        topics, probs = self.topic_model.fit_transform(texts)
        
        return {
            'topics': topics,
            'probabilities': probs,
            'n_topics': len(set(topics))
        }
    
    def get_topics(self, top_n=10):
        """Get top words for each topic"""
        freq = self.topic_model.get_topic_freq()
        
        topics_dict = {}
        for topic_id in range(self.topic_model.topics_.max() + 1):
            words = self.topic_model.get_topic(topic_id)
            top_words = [word for word, score in words[:top_n]]
            topics_dict[f'topic_{topic_id}'] = top_words
        
        return topics_dict
    
    def predict(self, texts: List[str]):
        """Predict topics for new texts"""
        topics, probs = self.topic_model.transform(texts)
        return {'topics': topics, 'probabilities': probs}
    
    def get_user_preference_profile(self, texts: List[str]) -> Dict:
        """Build user preference profile from texts"""
        prediction = self.predict(texts)
        topics = prediction['topics']
        
        # Topic distribution
        topic_dist = {}
        for topic in set(topics):
            topic_dist[topic] = sum(1 for t in topics if t == topic) / len(topics)
        
        # Get representative words
        representative_words = []
        for topic_id in set(topics):
            words = self.topic_model.get_topic(topic_id)
            representative_words.extend([w for w, _ in words[:3]])
        
        return {
            'topic_distribution': topic_dist,
            'representative_words': representative_words,
            'dominant_topic': max(topic_dist, key=topic_dist.get)
        }
