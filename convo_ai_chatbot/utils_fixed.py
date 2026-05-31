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

    def load_intents(self, filename: str = 'intents.json') -> List[Dict]:
        """Load intents from JSON file."""
        try:
            intents_path = os.path.join(SCRIPT_DIR, filename)
            with open(intents_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            logger.error(f'Error loading intents: {e}')
            return []

    def load_model_meta(self) -> Optional[Dict]:
        try:
            with open(os.path.join(SCRIPT_DIR, 'model_meta.pkl'), 'rb') as f:
                return pickle.load(f)
        except Exception as e:
            logger.error(f'Error loading model meta: {e}')
            return None

    def clean_text(self, text: str) -> str:
        text = text.lower().strip()
        typo_corrections = {
            'matploltlib': 'matplotlib',
            'matplotib': 'matplotlib',
            'matplot': 'matplotlib',
            'matplotlibs': 'matplotlib',
            'pandaa': 'pandas',
            'pandass': 'pandas',
            'pndas': 'pandas',
            'np': 'numpy',
        }
        for wrong, right in typo_corrections.items():
            text = text.replace(wrong, right)
        text = re.sub(r'[?!.,;:]', '', text)
        return text

    def detect_language(self, text: str) -> str:
        try:
            text_clean = self.clean_text(text)

            if any('\u0900' <= char <= '\u097F' for char in text_clean):
                return 'hi'
            if any('\u0C80' <= char <= '\u0CFF' for char in text_clean):
                return 'kn'
            if any('\u0B80' <= char <= '\u0BFF' for char in text_clean):
                return 'ta'

            roman_hi = {
                'kaise', 'kya', 'hai', 'ho', 'hain', 'kyun', 'aap', 'mera', 'mujhe',
                'kuch', 'nahi', 'aisa', 'jab', 'kab', 'kahan', 'kyon',
                'namaste', 'dhanyavaad', 'shukriya', 'alvida', 'swagat',
            }
            if set(text_clean.split()) & roman_hi:
                return 'hi'

            roman_kn = {
                'nen', 'nanu', 'neenu', 'nimage', 'yenu', 'hegiddira', 'hegutte', 'ninna',
                'enu', 'ide', 'illa', 'iddini', 'iddira', 'barutte', 'madu', 'madabahudu',
                'keli', 'sanara', 'samachara', 'swagatha', 'namaskara', 'kannada',
            }
            if set(text_clean.split()) & roman_kn:
                return 'kn'

            roman_ta = {
                'vanakkam', 'nan', 'ennai', 'unggal', 'unga', 'epdi', 'ena', 'yum', 'mech',
                'sollu', 'sari', 'ama', 'illai', 'nalla', 'nandri',
                'vanthuchu', 'pogum', 'unaku', 'ungalukku', 'ennaku', 'naan',
                'ippo', 'appadi', 'melum', 'verum', 'pannika', 'pannirkala',
            }
            if set(text_clean.split()) & roman_ta:
                return 'ta'

            lang = detect(text_clean)[:2]
            if lang in {'en', 'hi', 'kn', 'ta'}:
                return lang
            return 'en'
        except Exception:
            return 'en'

    def preprocess_sentence(self, sentence: str, words: List[str]) -> List[int]:
        try:
            sentence_words = word_tokenize(sentence)
            sentence_words = [self.stemmer.stem(word.lower()) for word in sentence_words if word not in self.ignore_words]
            bag = [0] * len(words)
            for w in sentence_words:
                if w in words:
                    bag[words.index(w)] = 1
            return bag
        except Exception as e:
            logger.error(f'Preprocessing error: {e}')
            return [0] * len(words)

    def calculate_confidence(self, predictions: np.ndarray, threshold: float = 0.5) -> Tuple[float, int]:
        max_prob = float(np.max(predictions))
        max_index = int(np.argmax(predictions))
        return max_prob, max_index

    def get_intent_response(self, intent_tag: str, lang: str, intents: List[Dict] = None, sentence: str = "") -> str:
        """Return SINGLE-language response based on detected `lang` (en/hi/kn)."""
        intents = intents or []

        if lang not in {'en', 'hi', 'kn'}:
            lang = 'en'

        def pick_response_for_language(responses_map: Dict, l: str) -> str:
            resp_list = responses_map.get(l, []) or []
            if resp_list:
                import random
                return random.choice(resp_list)
            return ""

        # Find intent
        intent_obj = None
        for intent in intents:
            if intent.get('tag') == intent_tag:
                intent_obj = intent
                break

        # Safe alias fallback
        if not intent_obj:
            alias_map = {
                'dbms_sql': 'sql',
                'dbms': 'dbms',
                'sql': 'sql',
            }
            if intent_tag in alias_map:
                alias_tag = alias_map[intent_tag]
                for intent in intents:
                    if intent.get('tag') == alias_tag:
                        intent_obj = intent
                        break

        if not intent_obj:
            if lang == 'hi':
                return "मुझे सीखने में मदद चाहिए! Programming, ML, web development, college life या अन्य technical विषयों के बारे में पूछिए।"
            if lang == 'kn':
                return "ನಾನು ಕಲಿಯುತ್ತಿದ್ದೇನೆ! Programming, ML, web dev, college life ಅಥವ ಬೇರೆ technical ವಿಷಯಗಳ ಬಗ್ಗೆ ಕೇಳಿ."
            return "I'm learning! Ask about programming, ML, web development, college life, or other technical subjects."

        responses_map = intent_obj.get('responses', {})

        fallback_order = {
            'en': ['en', 'hi', 'kn'],
            'hi': ['hi', 'en', 'kn'],
            'kn': ['kn', 'en', 'hi'],
        }[lang]

        for l in fallback_order:
            text = pick_response_for_language(responses_map, l)
            if text:
                return text

        return "I don't have an appropriate response for that right now."

    def log_interaction(
        self,
        user_msg: str,
        bot_response: str,
        confidence: float = 0.0,
        intent: str = 'unknown',
        candidates: list = None
    ):
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'user': user_msg,
            'bot': bot_response,
            'confidence': confidence,
            'intent': intent,
            'candidates': candidates or [],
        }
        logger.info(f'[{intent}] ({confidence:.2f}): {user_msg} -> {bot_response[:50]}... | candidates: {len(candidates or [])}')
        return log_entry


utils = ChatUtils()

