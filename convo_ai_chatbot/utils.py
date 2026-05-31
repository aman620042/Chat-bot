import re
import json
import logging
import pickle
import nltk
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize
from langdetect import detect
import spacy
import os
from typing import List, Dict, Tuple, Optional
import numpy as np
from datetime import datetime

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

class ChatUtils:
    def __init__(self):
        self.stemmer = PorterStemmer()
        self.ignore_words = ['?', '!', '.', ',', ';', ':']
        self.nlp = None
        try:
            self.nlp = spacy.load('en_core_web_sm')
        except OSError:
            logger.warning('spaCy model not found. Run: python -m spacy download en_core_web_sm')
    
    def load_intents(self) -> List[Dict]:
        """Load intents from JSON file."""
        try:
            intents_path = os.path.join(SCRIPT_DIR, 'intents.json')
            with open(intents_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            logger.error(f'Error loading intents: {e}')
            return []
    
    def load_model_meta(self) -> Optional[Dict]:
        """Load model metadata (words, classes)."""
        try:
            with open(os.path.join(SCRIPT_DIR, 'model_meta.pkl'), 'rb') as f:
                return pickle.load(f)
        except Exception as e:
            logger.error(f'Error loading model meta: {e}')
            return None
    
    def clean_text(self, text: str) -> str:
        """Clean and normalize text for processing."""
        text = text.lower().strip()
        text = re.sub(r'[?!.,;:]', '', text)
        return text
    
    def detect_language(self, text: str) -> str:
        """Detect language from text (en/hi/kn fallback)."""
        try:
            text_clean = self.clean_text(text)
            if any('\u0900' <= char <= '\u097F' for char in text_clean):
                return 'hi'
            elif any('\u0C80' <= char <= '\u0CFF' for char in text_clean):
                return 'kn'
            return detect(text_clean)[:2]
        except:
            return 'en'
    
    def preprocess_sentence(self, sentence: str, words: List[str]) -> List[int]:
        """Convert sentence to bag-of-words vector for ML model."""
        try:
            sentence_words = word_tokenize(sentence)
            sentence_words = [self.stemmer.stem(word.lower()) for word in sentence_words 
                            if word not in self.ignore_words]
            bag = [0] * len(words)
            for w in sentence_words:
                if w in words:
                    bag[words.index(w)] = 1
            return bag
        except Exception as e:
            logger.error(f'Preprocessing error: {e}')
            return [0] * len(words)
    
    def extract_entities(self, text: str) -> List[Dict]:
        """Extract named entities using spaCy (if available)."""
        if not self.nlp:
            return []
        doc = self.nlp(text)
        entities = [{'text': ent.text, 'label': ent.label_} for ent in doc.ents]
        return entities
    
    def calculate_confidence(self, predictions: np.ndarray, threshold: float = 0.5) -> Tuple[float, int]:
        """Get max confidence and class index. Properly normalize softmax or raw logits."""
        preds = np.array(predictions, dtype=np.float64)
        
        # If predictions look like raw logits (values > 1), apply softmax normalization
        if np.max(preds) > 1.0:
            # Subtract max for numerical stability (softmax shift)
            preds_shifted = preds - np.max(preds)
            # Apply softmax: exp(x) / sum(exp(x))
            exp_preds = np.exp(preds_shifted)
            preds = exp_preds / np.sum(exp_preds)
        
        max_prob = float(np.max(preds))
        max_index = int(np.argmax(preds))
        
        return max_prob, max_index
    
    def get_intent_response(self, intent_tag: str, lang: str, intents: List[Dict], sentence: str = "") -> str:
        """Get response for intent tag in all three languages (en, hi, kn)."""
        for intent in intents:
            if intent['tag'] == intent_tag:
                responses_map = intent.get('responses', {})
                en_resp = responses_map.get('en', [])
                hi_resp = responses_map.get('hi', [])
                kn_resp = responses_map.get('kn', [])

                import random
                en_text = random.choice(en_resp) if en_resp else "Sorry, I don't have an English response for that yet."
                hi_text = random.choice(hi_resp) if hi_resp else "Kshama karein, mujhe iske liye Hindi mein jawab nahi mila."
                kn_text = random.choice(kn_resp) if kn_resp else "Kshamisi, adakke naanu Kannada dalli uttara hondilla."

                combined = (
                    "📌 English:\n" + en_text +
                    "\n\n📌 Hindi:\n" + hi_text +
                    "\n\n📌 Kannada (ಕನ್ನಡ):\n" + kn_text
                )
                logger.info(f"Trilingual response for '{intent_tag}' returned.")
                return combined

        return (
            "📌 English:\nSorry, I don't have a response for that yet. Ask about programming!"
            "\n\n📌 Hindi:\nKshama karein, mujhe iska jawab nahi pata. Programming ke baare mein poochiye!"
            "\n\n📌 Kannada (ಕನ್ನಡ):\nKshamisi, nimage uttara gottilla. Programming bagge keli!"
        )
    
    def log_interaction(self, user_msg: str, bot_response: str, confidence: float = 0.0, intent: str = 'unknown', candidates: list = None):
        """Log chat interaction for analytics."""
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'user': user_msg,
            'bot': bot_response,
            'confidence': confidence,
            'intent': intent,
            'candidates': candidates or []
        }
        logger.info(f'[{intent}] ({confidence:.2f}): {user_msg} -> {bot_response[:50]}... | candidates: {len(candidates or [])}')
        if confidence < 0.3 and candidates:
            logger.debug(f"Low conf candidates: {[(c[0], c[1]['tag']) for c in candidates[:3]]}")
        return log_entry

# Global utils instance
utils = ChatUtils()
