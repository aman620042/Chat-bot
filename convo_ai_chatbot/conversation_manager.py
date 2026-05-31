import json
import os
from datetime import datetime
from typing import Dict, List, Any
from utils import utils
import logging
import numpy as np

logger = logging.getLogger(__name__)
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

class ConversationManager:
    def __init__(self, session_id: str = None):
        self.session_id = session_id or f"session_{int(datetime.now().timestamp())}"
        self.history: List[Dict[str, Any]] = []
        self.context: Dict[str, Any] = {}
        self.current_intent = None
        self.max_history = 20
        self.log_file = os.path.join(SCRIPT_DIR, f'chat_logs_{self.session_id}.json')
    
    def add_turn(self, user_msg: str, bot_response: str, intent: str, confidence: float, lang: str):
        """Add user-bot turn to conversation history."""
        turn = {
            'timestamp': datetime.now().isoformat(),
            'user': user_msg,
            'bot': bot_response,
            'intent': intent,
            'confidence': confidence,
            'lang': lang
        }
        self.history.append(turn)
        
        # Keep only recent history
        if len(self.history) > self.max_history:
            self.history = self.history[-self.max_history:]
        
        self.current_intent = intent
        self.save_session()
        logger.info(f'Session {self.session_id}: Added turn [{intent}] conf: {confidence:.2f}')
    
    def update_context(self, key: str, value: Any):
        """Update conversation context (e.g., user name, topic)."""
        self.context[key] = value
        logger.debug(f'Context updated: {key} = {value}')
    
    def get_context(self, key: str, default=None):
        """Get context value."""
        return self.context.get(key, default)
    
    def get_relevant_history(self, intent: str, lookback: int = 3) -> List[Dict]:
        """Get recent history relevant to current intent."""
        relevant = [turn for turn in self.history[-lookback:] if turn['intent'] == intent]
        return relevant
    
    def save_session(self):
        """Save conversation session to JSON."""
        session_data = {
            'session_id': self.session_id,
            'history': self.history,
            'context': self.context,
            'last_updated': datetime.now().isoformat()
        }
        try:
            with open(self.log_file, 'w', encoding='utf-8') as f:
                json.dump(session_data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            logger.error(f'Failed to save session: {e}')
    
    def load_session(self, session_file: str):
        """Load existing session."""
        try:
            with open(session_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.session_id = data.get('session_id', self.session_id)
                self.history = data.get('history', [])
                self.context = data.get('context', {})
                logger.info(f'Loaded session {self.session_id} with {len(self.history)} turns')
        except Exception as e:
            logger.error(f'Failed to load session: {e}')
    
    def generate_context_response(self, base_response: str, context_key: str) -> str:
        """Generate personalized response using context."""
        context_value = self.get_context(context_key)
        if context_value:
            return base_response.replace('{user}', str(context_value))
        return base_response
    
    def get_stats(self) -> Dict[str, Any]:
        """Get conversation statistics."""
        if not self.history:
            return {}
        
        intents = [turn['intent'] for turn in self.history]
        langs = [turn['lang'] for turn in self.history]
        
        stats = {
            'total_turns': len(self.history),
            'avg_confidence': np.mean([turn['confidence'] for turn in self.history]),
            'top_intent': max(set(intents), key=intents.count),
            'top_lang': max(set(langs), key=langs.count),
            'session_duration': (datetime.now() - datetime.fromisoformat(self.history[0]['timestamp'])).total_seconds()
        }
        return stats
    
    def clear_session(self):
        """Clear current session."""
        self.history = []
        self.context = {}
        self.current_intent = None
        if os.path.exists(self.log_file):
            os.remove(self.log_file)
        logger.info(f'Session {self.session_id} cleared')

# Example usage and global manager
manager = ConversationManager()
