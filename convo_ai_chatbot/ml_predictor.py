import os
import logging
import numpy as np
from typing import List, Tuple, Optional

# Suppress TensorFlow GPU warnings before importing
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'  # 0=DEBUG, 1=INFO, 2=WARNING, 3=ERROR
import tensorflow as tf
tf.get_logger().setLevel('ERROR')

from tensorflow.keras.models import load_model
from utils import utils

logger = logging.getLogger(__name__)
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

class MLPredictor:
    def __init__(self, model_path: str = None):
        self.model = None
        self.words = []
        self.classes = []
        self.model_path = model_path or os.path.join(SCRIPT_DIR, 'chat_model.h5')
        self.utils = utils
        self.load_model()
    
    def load_model(self):
        "Load trained Keras model and metadata."
        try:
            self.model = load_model(self.model_path, compile=False)
            logger.info(f'Model loaded from {self.model_path}')
            
            meta = self.utils.load_model_meta()
            if meta:
                self.words = meta['words']
                self.classes = meta['classes']
                logger.info(f'Model meta loaded: {len(self.words)} words, {len(self.classes)} classes')
            else:
                logger.warning('No model meta found. Using rule-based fallback only.')
        except Exception as e:
            logger.error(f'Model load error: {e}')
            self.model = None
    
    def predict(self, sentence: str, threshold: float = 0.7) -> Tuple[Optional[str], float, str]:
        "Predict intent using ML model. Returns (intent, confidence, lang)."
        if not self.model or not self.words:
            logger.debug(f"Predict: No model/words, returning None")
            return None, 0.0, self.utils.detect_language(sentence)
        
        try:
            cleaned_sentence = self.utils.clean_text(sentence)
            bow = self.utils.preprocess_sentence(cleaned_sentence, self.words)
            bow_array = np.array([bow])
            
            predictions = self.model.predict(bow_array, verbose=0)[0]
            
            # DEBUG: Log raw predictions to trace why 0.34 vs 1.50
            logger.debug(f"Predict raw preds: min={np.min(predictions):.3f}, max={np.max(predictions):.3f}, len={len(predictions)}")
            logger.debug(f"Predict raw array[:5]: {predictions[:5]}")
            
            confidence, class_idx = self.utils.calculate_confidence(predictions)
            
            logger.debug(f"Predict: confidence={confidence:.3f}, class_idx={class_idx}, threshold={threshold}")
            
            if confidence >= threshold:
                intent = self.classes[class_idx]
                lang = self.utils.detect_language(sentence)
                logger.info(f'ML Prediction: {intent} ({confidence:.2f})')
                return intent, confidence, lang
            
            logger.debug(f"Predict: Below threshold, returning None with conf={confidence:.3f}")
            return None, confidence, self.utils.detect_language(sentence)
        except Exception as e:
            logger.error(f'Prediction error: {e}')
            return None, 0.0, self.utils.detect_language(sentence)
    
    def hybrid_predict(self, sentence: str, rule_threshold: float = 0.15, ml_threshold: float = 0.7) -> Tuple[str, float, str, str]:
        "Hybrid: ML first, fallback to improved rule-based matching with n-grams."
        logger.debug(f"=== Hybrid predict START: '{sentence}' ===")
        ml_intent, ml_conf, lang = self.predict(sentence, ml_threshold)
        logger.debug(f"=== ML result: intent={ml_intent}, conf={ml_conf:.3f}, lang={lang} ===")

        if ml_intent:
            logger.debug(f"=== Using ML result (conf >= threshold) ===")
            response = self.utils.get_intent_response(ml_intent, lang, self.utils.load_intents(), sentence)
            self.utils.log_interaction(sentence, response, ml_conf, ml_intent)
            return response, ml_conf, lang, ml_intent

        # ML below threshold - fallback to rule-based
        logger.debug(f"=== ML below threshold, falling back to rule-based ===")
        
        intents = self.utils.load_intents()
        message_clean = self.utils.clean_text(sentence)
        message_words = set(message_clean.split())
        
        # Generate n-grams for better matching (1-3 grams)
        message_ngrams = set()
        words_list = message_clean.split()
        for i in range(len(words_list)):
            for length in range(1, min(4, len(words_list)-i+1)):
                ngram = ' '.join(words_list[i:i+length])
                message_ngrams.add(ngram)
        
        logger.debug(f"Message n-grams count: {len(message_ngrams)}")
        
        candidates = []  # (score, intent)
        
        for intent in intents:
            patterns = intent.get('patterns', {})
            for lng in ['en', 'hi', 'kn']:
                lang_patterns = patterns.get(lng, [])
                for pattern in lang_patterns:
                    pattern_clean = self.utils.clean_text(pattern)
                    pattern_ngrams = set()
                    p_words = pattern_clean.split()
                    for i in range(len(p_words)):
                        for length in range(1, min(4, len(p_words)-i+1)):
                            ngram = ' '.join(p_words[i:i+length])
                            pattern_ngrams.add(ngram)
                    
                    # Jaccard on n-grams + boost for key terms
                    overlap = len(message_ngrams & pattern_ngrams)
                    total = len(message_ngrams | pattern_ngrams)
                    score = overlap / total if total > 0 else 0
                    
                    # Boost for key technical and course-related terms
                    key_terms = {
                        'lab', 'python', 'java', 'c++', 'c', 'programming', 'coding', 'software',
                        'machine learning', 'ml', 'data', 'data analytics', 'analytics', 'algorithm', 'algorithms',
                        'internet technologies', 'internet', 'technology', 'web programming', 'web dev', 'web development', 'html', 'css', 'javascript',
                        'database', 'network', 'os', 'operating system', 'computer', 'computer science', 'dbms', 'daa', 'discrete', 'networking',
                        'technical', 'subject', 'syllabus', 'project', 'internship',
                        'pandas', 'matplotlib', 'dataframe', 'plot', 'plotting', 'visualization', 'visualisation', 'library',
                        'android', 'ios', 'flutter', 'react native'
                    }
                    if any(term in message_clean for term in key_terms):
                        score *= 1.5
                    
                    if score >= rule_threshold:
                        candidates.append((score, intent))
        
        # Sort and log top candidates
        candidates.sort(reverse=True, key=lambda x: x[0])
        logger.debug(f"Top 10 rule candidates: {[round(c[0], 3) for c in candidates[:10]]}")
        logger.debug(f"=== Rule match: {candidates[0][1]['tag'] if candidates else 'None'} with score={candidates[0][0]:.3f} ===")
        
        best_match = candidates[0][1] if candidates else None
        best_score = candidates[0][0] if candidates else 0

        
        if best_match:
            logger.debug(f"=== Rule-based match selected: {best_match['tag']} ({best_score:.3f}) ===")
            response = self.utils.get_intent_response(best_match['tag'], lang, intents, sentence)
            self.utils.log_interaction(sentence, response, best_score, best_match['tag'])
            return response, best_score, lang, best_match['tag']


        
        fallback_trilingual = (
            "📌 English:\nI'm learning! Ask about programming, ML, web development, college life, or other technical subjects.\n\n"
            "📌 Hindi:\nMain seekh raha hoon! Programming, ML, web dev, college life ya anya technical vishayon ke baare mein poochiye.\n\n"
            "📌 Kannada (ಕನ್ನಡ):\nNaanu shikshisutteeni! Programming, ML, web dev, college life athava bere technical vishayagala bagge keḷi."
        )
        self.utils.log_interaction(sentence, fallback_trilingual, 0.0, 'fallback')
        return fallback_trilingual, 0.0, lang, 'fallback'

    
    def retrain_from_logs(self, log_file: str, epochs: int = 100):
        "Future: Retrain model from chat logs (placeholder)."
        logger.info(f'Retraining from {log_file} for {epochs} epochs (TODO: implement log parsing)')

predictor = MLPredictor()
