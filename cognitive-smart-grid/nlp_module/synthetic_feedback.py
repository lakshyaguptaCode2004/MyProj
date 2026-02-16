"""Synthetic Feedback Generation for Training"""

import random
import numpy as np
from typing import List

class SyntheticFeedbackGenerator:
    """Generate synthetic user feedback for training"""
    
    def __init__(self, seed=42):
        random.seed(seed)
        np.random.seed(seed)
    
    def generate_comfort_feedback(self, n=100) -> List[str]:
        """Generate comfort-focused feedback"""
        templates = [
            "I prefer to keep {app} at a comfortable {setting}",
            "Please don't adjust {app} - I need {setting} comfort",
            "{app} should maintain {setting} to keep me comfortable",
            "My {app} must stay {setting} no matter what",
            "I can't tolerate {app} changes - keep {setting}",
        ]
        
        apps = ['HVAC', 'air conditioning', 'heater', 'thermostat']
        settings = ['cool', 'warm', 'cold', 'hot', 'steady']
        
        feedback = []
        for _ in range(n):
            template = random.choice(templates)
            text = template.format(app=random.choice(apps), setting=random.choice(settings))
            feedback.append(text)
        
        return feedback
    
    def generate_cost_feedback(self, n=100) -> List[str]:
        """Generate cost-focused feedback"""
        templates = [
            "Minimize my energy costs by {amount}%",
            "I want to reduce my {app} usage during peak hours",
            "Shift {app} to off-peak times to save money",
            "Keep my electricity bill under {limit}",
            "I prefer cheaper off-peak electricity for {app}",
        ]
        
        apps = ['EV charging', 'water heater', 'dishwasher', 'laundry']
        amounts = ['10', '20', '30', '40', '50']
        limits = ['$100', '$50', '$150', '$200']
        
        feedback = []
        for _ in range(n):
            template = random.choice(templates)
            text = template.format(
                amount=random.choice(amounts),
                app=random.choice(apps),
                limit=random.choice(limits)
            )
            feedback.append(text)
        
        return feedback
    
    def generate_environment_feedback(self, n=100) -> List[str]:
        """Generate environment-focused feedback"""
        templates = [
            "Prioritize renewable energy for my {app}",
            "Use {app} when solar/wind is available",
            "Minimize carbon emissions from my {app}",
            "I want {app} powered by clean energy",
            "Reduce {app} usage for environmental reasons",
        ]
        
        apps = ['EV', 'pool pump', 'water heater', 'air conditioning', 'heating']
        
        feedback = []
        for _ in range(n):
            template = random.choice(templates)
            text = template.format(app=random.choice(apps))
            feedback.append(text)
        
        return feedback
    
    def generate_flexibility_feedback(self, n=100) -> List[str]:
        """Generate flexibility-focused feedback"""
        templates = [
            "{app} can be delayed by {hours} hours",
            "I'm flexible with {app} timing",
            "{app} doesn't need to run immediately",
            "You can postpone {app} for {hours} hours",
            "{app} is flexible as long as it completes by {hour}",
        ]
        
        apps = ['laundry', 'EV charging', 'dishwasher', 'pool pump', 'water heater']
        hours = ['1', '2', '3', '4', '6', '12', '24']
        end_hours = ['8pm', '6pm', 'midnight', '6am', 'noon']
        
        feedback = []
        for _ in range(n):
            template = random.choice(templates)
            is_hours = '{hours}' in template
            text = template.format(
                app=random.choice(apps),
                hours=random.choice(hours) if is_hours else '',
                hour=random.choice(end_hours)
            )
            feedback.append(text)
        
        return feedback
    
    def generate_all(self, n_per_category=100) -> List[Dict]:
        """Generate all types of feedback"""
        all_feedback = []
        
        comfort = self.generate_comfort_feedback(n_per_category)
        for text in comfort:
            all_feedback.append({'text': text, 'category': 'comfort'})
        
        cost = self.generate_cost_feedback(n_per_category)
        for text in cost:
            all_feedback.append({'text': text, 'category': 'cost'})
        
        environment = self.generate_environment_feedback(n_per_category)
        for text in environment:
            all_feedback.append({'text': text, 'category': 'environment'})
        
        flexibility = self.generate_flexibility_feedback(n_per_category)
        for text in flexibility:
            all_feedback.append({'text': text, 'category': 'flexibility'})
        
        random.shuffle(all_feedback)
        return all_feedback
