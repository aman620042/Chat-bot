import json
import os
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
from typing import Dict, List
import logging
import numpy as np

logger = logging.getLogger(__name__)
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

class ChatAnalytics:
    def __init__(self, logs_dir: str = None):
        self.logs_dir = logs_dir or os.path.join(SCRIPT_DIR, 'chat_logs')
        os.makedirs(self.logs_dir, exist_ok=True)
    
    def aggregate_logs(self) -> List[Dict]:
        "Aggregate all chat log files."
        all_logs = []
        try:
            for filename in os.listdir(self.logs_dir):
                if filename.endswith('.json'):
                    filepath = os.path.join(self.logs_dir, filename)
                    try:
                        with open(filepath, 'r', encoding='utf-8') as f:
                            data = json.load(f)
                            for turn in data.get('history', []):
                                turn['session_id'] = data.get('session_id', filename)
                                all_logs.append(turn)
                    except Exception as e:
                        logger.error(f'Error reading {filename}: {e}')
        except FileNotFoundError:
            pass
        return all_logs
    
    def generate_report(self, output_file: str = None) -> Dict:
        "Generate comprehensive analytics report."
        logs = self.aggregate_logs()
        if not logs:
            return {'error': 'No log data found', 'total_turns': 0}
        
        df = pd.DataFrame(logs)
        
        report = {
            'total_sessions': df['session_id'].nunique() if 'session_id' in df.columns else 0,
            'total_turns': len(df),
            'avg_turns_per_session': len(df) / df['session_id'].nunique() if 'session_id' in df.columns and df['session_id'].nunique() > 0 else 0,
            'avg_confidence': df['confidence'].mean() if 'confidence' in df.columns else 0,
            'top_intents': df['intent'].value_counts().head(10).to_dict() if 'intent' in df.columns else {},
            'top_languages': df['lang'].value_counts().head(5).to_dict() if 'lang' in df.columns else {},
            'confidence_distribution': {
                'high': len(df[df['confidence'] >= 0.7]) if 'confidence' in df.columns else 0,
                'medium': len(df[(df['confidence'] >= 0.4) & (df['confidence'] < 0.7)]) if 'confidence' in df.columns else 0,
                'low': len(df[df['confidence'] < 0.4]) if 'confidence' in df.columns else 0
            },
            'time_range': {
                'first_turn': df['timestamp'].min() if 'timestamp' in df.columns and not df.empty else None,
                'last_turn': df['timestamp'].max() if 'timestamp' in df.columns and not df.empty else None
            }
        }
        
        if output_file:
            with open(output_file, 'w') as f:
                json.dump(report, f, indent=2, default=str)
        
        self.plot_charts(df, report)
        return report
    
    def plot_charts(self, df: pd.DataFrame, report: Dict):
        "Generate visualization charts."
        try:
            fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))
            
            if 'intent' in df.columns:
                df['intent'].value_counts().head(10).plot(kind='bar', ax=ax1)
                ax1.set_title('Top Intents')
                ax1.tick_params(axis='x', rotation=45)
            
            if 'lang' in df.columns:
                df['lang'].value_counts().plot(kind='pie', ax=ax2, autopct='%1.1f%%')
                ax2.set_title('Language Usage')
            
            if 'confidence' in df.columns:
                df['confidence'].hist(bins=20, ax=ax3)
                ax3.set_title('Confidence Distribution')
                ax3.set_xlabel('Confidence')
                ax3.set_ylabel('Frequency')
            
            if 'session_id' in df.columns:
                session_counts = df['session_id'].value_counts()
                session_counts.head(10).plot(kind='bar', ax=ax4)
                ax4.set_title('Active Sessions')
                ax4.tick_params(axis='x', rotation=45)
            
            plt.tight_layout()
            plt.savefig(os.path.join(self.logs_dir, f'analytics_{int(datetime.now().timestamp())}.png'))
            plt.close()
            logger.info('Analytics charts saved')
        except Exception as e:
            logger.error(f'Chart generation error: {e}')
    
    def export_csv(self, output_file: str):
        "Export logs to CSV for external analysis."
        logs = self.aggregate_logs()
        if logs:
            df = pd.DataFrame(logs)
            df.to_csv(output_file, index=False)
            logger.info(f'Exported {len(logs)} turns to {output_file}')
    
    def get_realtime_stats(self) -> Dict:
        "Quick stats for GUI display."
        logs = self.aggregate_logs()
        if not logs:
            return {'total_chats': 0, 'success_rate': 0, 'top_intent_today': 'N/A'}
        
        df = pd.DataFrame(logs)
        today_str = datetime.now().strftime('%Y-%m-%d')
        top_intent_today = df[df['timestamp'].str.startswith(today_str)]['intent'].mode().iloc[0] if 'timestamp' in df.columns and 'intent' in df.columns and not df[df['timestamp'].str.startswith(today_str)].empty else 'N/A'
        
        return {
            'total_chats': len(logs),
            'success_rate': len(df[df['confidence'] >= 0.5]) / len(df) * 100 if 'confidence' in df.columns and len(df) > 0 else 0,
            'top_intent_today': top_intent_today
        }

analytics = ChatAnalytics()

