"""Configuration for NLP module"""

# BERT Model
BERT_MODEL_NAME = "distilbert-base-uncased-finetuned-sst-2-english"
SENTIMENT_THRESHOLD = 0.5

# BERTopic
N_TOPICS = 5
LANGUAGE = "english"
MIN_TOPIC_SIZE = 10

# Intent Classification
INTENT_LABELS = ['comfort', 'cost', 'environment', 'flexibility']

# Constraint Extraction
CONSTRAINT_TYPES = ['no_shift', 'time_constraint', 'duration_constraint', 'temperature_constraint']

# Synthetic Data
SYNTHETIC_FEEDBACK_N = 400  # Per category
SYNTHETIC_DATA_SEED = 42

# Model Paths
NLP_MODEL_PATH = "./models/nlp/"
BERT_MODEL_PATH = "./models/nlp/bert_model.pt"
TOPIC_MODEL_PATH = "./models/nlp/topic_model.pkl"
