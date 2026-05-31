import json
import os
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
from typing import Dict, List
import logging

logger = logging.getLogger(__name__)
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

class ChatAnalytics:
    def __init__(self, logs_dir: str = None):
        self.logs_dir = logs_dir or os.path.join(SCRIPT_DIR, 'chat_logs')
        os.makedirs(self.logs_dir, exist_ok=True)
    
    def aggregate_logs(self) -> List[Dict]:
        """Aggregate all chat log files."""
        all_logs = []
        for filename in os.listdir(self.logs_dir):
            if filename.endswith('.json'):
                try:
                    with open(os.path.join(self.logs_dir, filename), 'r') as f:
                        data = json.load(f)
                        for turn in data.get('history', []):
                            turn['session_id'] = data['session_id']
                            all_logs.append(turn)
                except Exception as e:
                    logger.error(f'Error reading {filename}: {e}')
        return all_logs
    
    def generate_report(self, output_file: str = None) -> Dict:
        """Generate comprehensive analytics report."""
        logs = self.aggregate_logs()
        if not logs:
            return {'error': 'No log data found'}
        
        df = pd.DataFrame(logs)
        
        report = {
            'total_sessions': len(set(df['session_id'])),
            'total_turns': len(df),
            'avg_turns_per_session': len(df) / len(set(df['session_id'])),
            'avg_confidence': df['confidence'].mean(),
            'top_intents': df['intent'].value_counts().head(10).to_dict(),
            'top_languages': df['lang'].value_counts().head(5).to_dict(),
            'confidence_distribution': {
                'high': len(df[df['confidence'] >= 0.7]),
                'medium': len(df[(df['confidence'] >= 0.4) & (df['confidence'] < 0.7)]),
                'low': len(df[df['confidence'] < 0.4])
            },
            'time_range': {
                'first_turn': df['timestamp'].min(),
                'last_turn': df['timestamp'].max()
            }
        }
        
        if output_file:
            with open(output_file, 'w') as f:
                json.dump(report, f, indent=2, default=str)
        
        self.plot_charts(df, report)
        return report
    
    def plot_charts(self, df: pd.DataFrame, report: Dict):
        """Generate visualization charts."""
        try:
            fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))
            
            # Intent distribution
            df['intent'].value_counts().head(10).plot(kind='bar', ax=ax1)
            ax1.set_title('Top Intents')
            ax1.tick_params(axis='x', rotation=45)
            
            # Language distribution
            df['lang'].value_counts().plot(kind='pie', ax=ax2, autopct='%1.1f%%')
            ax2.set_title('Language Usage')
            
            # Confidence histogram
            df['confidence'].hist(bins=20, ax=ax3)
            ax3.set_title('Confidence Distribution')
            ax3.set_xlabel('Confidence')
            ax3.set_ylabel('Frequency')
            
            # Turns per session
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
        """Export logs to CSV for external analysis."""
        logs = self.aggregate_logs()
        if logs:
            df = pd.DataFrame(logs)
            df.to_csv(output_file, index=False)
            logger.info(f'Exported {len(logs)} turns to {output_file}')
    
    def get_realtime_stats(self) -> Dict:
        """Quick stats for GUI display."""
        logs = self.aggregate_logs()
        if not logs:
            return {}
        
        df = pd.DataFrame(logs)
        return {
            'total_chats': len(logs),
            'success_rate': len(df[df['confidence'] >= 0.5]) / len(df) * 100,
            'top_intent_today': df[df['timestamp'].str.startswith(datetime.now().strftime('%Y-%m-%d'))]['intent'].mode().iloc[0] if not df[df['timestamp'].str.startswith(datetime.now().strftime('%Y-%m-%d'))].empty else 'N/A'
        }

# Global analytics instance
analytics = ChatAnalytics()
