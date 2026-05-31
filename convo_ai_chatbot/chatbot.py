import tkinter as tk
from tkinter import scrolledtext, messagebox, filedialog, ttk
from tkinter.ttk import Notebook
import threading
import numpy as np
from ml_predictor_fixed import predictor
from conversation_manager_fixed import manager
from utils_fixed import utils
from analytics_fixed import analytics
import speech_recognition as sr
import pyttsx3
import logging
from datetime import datetime
import os

# High Level Chatbot - ML Hybrid + Context + Analytics Integrated

class ChatbotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Convo AI - Multi-Language Chatbot")
        self.root.geometry("600x700")
        self.root.configure(bg='#f0f0f0')
        
        # High Level Features Initialized
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.tts_engine = pyttsx3.init()
        self.tts_engine.setProperty('rate', 150)
        
        # Initialize modules
        self.intents = utils.load_intents('intents.json')
        
        # Initialize variables
        self.chat_history = []
        self.current_theme = 'light'
        self.confidence_var = tk.DoubleVar()
        self.stats_var = tk.StringVar(value="Loading stats...")
        
        # Title
        title = tk.Label(root, text="🤖 Convo AI Chatbot", font=("Arial", 18, "bold"), bg='#f0f0f0', fg='#333')
        title.pack(pady=10)
        
        # Subtitle
        subtitle = tk.Label(root, text="Chat in English, Hindi, or Kannada", font=("Arial", 10), bg='#f0f0f0', fg='#666')
        subtitle.pack()
        
        # Menu bar
        self.create_menu()
        
        # Main notebook for tabs
        self.notebook = Notebook(root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Chat tab
        self.chat_frame = tk.Frame(self.notebook)
        self.notebook.add(self.chat_frame, text="💬 Chat")
        
        self.chat_log = scrolledtext.ScrolledText(
            self.chat_frame, 
            state='disabled',
            height=20,
            width=70,
            font=("Arial", 10),
            bg='white',
            fg='#333',
            wrap=tk.WORD
        )
        self.chat_log.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Analytics tab
        self.analytics_frame = tk.Frame(self.notebook)
        self.notebook.add(self.analytics_frame, text="📊 Analytics")
        
        self.stats_text = scrolledtext.ScrolledText(
            self.analytics_frame,
            height=15,
            width=70,
            font=("Arial", 9),
            state='disabled'
        )
        self.stats_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.update_analytics()
        
        # Configure tags
        self.chat_log.tag_config('user', foreground='#007bff', font=("Arial", 10, "bold"))
        self.chat_log.tag_config('bot', foreground='#28a745', font=("Arial", 10))
        self.chat_log.tag_config('timestamp', foreground='#999', font=("Arial", 8))
        
        # Welcome message
        self.add_message("Namaste! / Hello! / Namaskara! 👋\nHow can I help you? (Try English, Hindi or Kannada)", "bot")
        
        # Enhanced input frame with voice and confidence
        input_frame = tk.Frame(root, bg='#f0f0f0')
        input_frame.pack(padx=10, pady=(0, 10), fill=tk.X)
        
        # Voice input button
        mic_btn = tk.Button(
            input_frame,
            text="🎤 Voice",
            command=self.voice_input,
            font=("Arial", 10),
            bg='#17a2b8',
            fg='white',
            relief=tk.FLAT
        )
        mic_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        # Input field
        self.entry = tk.Entry(
            input_frame,
            font=("Arial", 11),
            bg='white',
            fg='#333',
            relief=tk.FLAT,
            borderwidth=2
        )
        self.entry.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        self.entry.bind("<Return>", lambda e: self.send_message())
        
        # Send button
        send_btn = tk.Button(
            input_frame,
            text="Send ➤",
            command=self.send_message,
            font=("Arial", 10, "bold"),
            bg='#007bff',
            fg='white',
            relief=tk.FLAT,
            cursor="hand2"
        )
        send_btn.pack(side=tk.LEFT)
        
        # Confidence meter
        conf_frame = tk.Frame(root, bg='#f0f0f0')
        conf_frame.pack(padx=10, pady=(0, 5), fill=tk.X)
        
        tk.Label(conf_frame, text="Confidence:", font=("Arial", 9)).pack(side=tk.LEFT)
        self.conf_progress = ttk.Progressbar(conf_frame, variable=self.confidence_var, maximum=1.0, length=200)
        self.conf_progress.pack(side=tk.LEFT, padx=(5, 0))
        self.conf_label = tk.Label(conf_frame, text="0%", font=("Arial", 9), fg='#666')
        self.conf_label.pack(side=tk.LEFT, padx=(5, 0))
        
        # Button frame
        button_frame = tk.Frame(root, bg='#f0f0f0')
        button_frame.pack(padx=10, pady=(0, 10), fill=tk.X)
        
        # Clear button
        clear_btn = tk.Button(
            button_frame,
            text="Clear Chat",
            command=self.clear_chat,
            font=("Arial", 9),
            bg='#dc3545',
            fg='white',
            relief=tk.FLAT,
            cursor="hand2"
        )
        clear_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        # Save button
        save_btn = tk.Button(
            button_frame,
            text="Save Chat",
            command=self.save_chat,
            font=("Arial", 9),
            bg='#28a745',
            fg='white',
            relief=tk.FLAT,
            cursor="hand2"
        )
        save_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        # Theme button
        theme_btn = tk.Button(
            button_frame,
            text="Toggle Theme",
            command=self.toggle_theme,
            font=("Arial", 9),
            bg='#6c757d',
            fg='white',
            relief=tk.FLAT,
            cursor="hand2"
        )
        theme_btn.pack(side=tk.LEFT)
        
        # Focus on entry
        self.entry.focus()
        
        # Bind events
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
    
    def create_menu(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Save Chat", command=self.save_chat)
        file_menu.add_command(label="Load Chat", command=self.load_chat)
        file_menu.add_command(label="Generate Report", command=self.generate_report)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.on_close)
        
        # Edit menu
        edit_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Edit", menu=edit_menu)
        edit_menu.add_command(label="Clear Chat", command=self.clear_chat)
        edit_menu.add_command(label="Clear Session", command=manager.clear_session)
        edit_menu.add_command(label="Copy Selected", command=self.copy_selected)
        
        # View menu
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="View", menu=view_menu)
        view_menu.add_command(label="Toggle Theme", command=self.toggle_theme)
        view_menu.add_command(label="Update Analytics", command=self.update_analytics)
        view_menu.add_command(label="Increase Font", command=self.increase_font)
        view_menu.add_command(label="Decrease Font", command=self.decrease_font)
        
        # Tools menu
        tools_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Tools", menu=tools_menu)
        tools_menu.add_command(label="Voice Input", command=self.voice_input)
        tools_menu.add_command(label="Speak Last", command=self.speak_last)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)
        help_menu.add_command(label="Instructions", command=self.show_instructions)
    
    def add_message(self, message, sender):
        """Add message to chat log"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.chat_log.config(state='normal')
        self.chat_log.insert(tk.END, f"[{timestamp}] ", 'timestamp')
        self.chat_log.insert(tk.END, sender + ": ", sender)
        self.chat_log.insert(tk.END, message + "\n\n")
        self.chat_log.config(state='disabled')
        self.chat_log.see(tk.END)
        
        # Log to history
        self.chat_history.append({'timestamp': timestamp, 'sender': sender, 'message': message})
        logging.info(f"{sender}: {message}")
    
    def send_message(self):
        """Handle user message with ML Hybrid + Context"""
        user_input = self.entry.get().strip()
        if not user_input:
            return
        
        # Display user message
        self.add_message(user_input, "user")
        self.entry.delete(0, tk.END)
        self.root.update()
        
        # ML Hybrid prediction with debug info
        bot_response, confidence, lang, detected_intent = predictor.hybrid_predict(user_input)
        self.confidence_var.set(confidence)
        self.conf_label.config(text=f"{confidence*100:.1f}% ({detected_intent})")
        self.conf_progress.config(value=confidence)
        
        # Add debug display to response
        debug_info = f" [{detected_intent}:{confidence:.0%}]"
        bot_response += debug_info

        
        # Context-aware response
        if confidence < 0.5:
            context = manager.get_context('topic', 'general')
            bot_response = f"({context}) {bot_response}"
        
        # Add to conversation manager
        manager.add_turn(user_input, bot_response, 'detected', confidence, lang)
        
        # Display bot response
        self.add_message(bot_response, "bot")
        
        # TTS output
        threading.Thread(target=self.speak, args=(bot_response,), daemon=True).start()
        
        # Update analytics
        self.update_analytics()
    
    def clear_chat(self):
        """Clear the chat log and update analytics"""
        self.chat_log.config(state='normal')
        self.chat_log.delete(1.0, tk.END)
        self.chat_log.config(state='disabled')
        self.chat_history = []
        manager.clear_session()
        self.confidence_var.set(0)
        self.conf_label.config(text="0%")
        self.add_message("Chat cleared. Namaste! / Hello! / Namaskara! 👋", "bot")
        self.update_analytics()
    
    def save_chat(self):
        """Save chat history to file"""
        file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    for entry in self.chat_history:
                        f.write(f"[{entry['timestamp']}] {entry['sender']}: {entry['message']}\n")
                messagebox.showinfo("Success", "Chat saved successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save chat: {e}")
    
    def load_chat(self):
        """Load chat history from file"""
        file_path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
        if file_path:
            try:
                self.clear_chat()
                with open(file_path, 'r', encoding='utf-8') as f:
                    for line in f:
                        # Parse and add messages (simplified)
                        if ": " in line:
                            parts = line.split(": ", 1)
                            sender = "user" if "user" in parts[0].lower() else "bot"
                            self.add_message(parts[1].strip(), sender)
                messagebox.showinfo("Success", "Chat loaded successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load chat: {e}")
    
    def toggle_theme(self):
        """Toggle between light and dark theme"""
        if self.current_theme == 'light':
            self.current_theme = 'dark'
            self.root.configure(bg='#333')
            self.chat_log.configure(bg='#444', fg='#fff')
            self.entry.configure(bg='#555', fg='#fff')
        else:
            self.current_theme = 'light'
            self.root.configure(bg='#f0f0f0')
            self.chat_log.configure(bg='white', fg='#333')
            self.entry.configure(bg='white', fg='#333')
    
    def increase_font(self):
        """Increase font size"""
        current_font = self.chat_log.cget("font")
        size = int(current_font.split()[1]) + 1
        self.chat_log.configure(font=("Arial", size))
        self.entry.configure(font=("Arial", size))
    
    def decrease_font(self):
        """Decrease font size"""
        current_font = self.chat_log.cget("font")
        size = max(8, int(current_font.split()[1]) - 1)
        self.chat_log.configure(font=("Arial", size))
        self.entry.configure(font=("Arial", size))
    
    def copy_selected(self):
        """Copy selected text"""
        try:
            selected = self.chat_log.get(tk.SEL_FIRST, tk.SEL_LAST)
            self.root.clipboard_clear()
            self.root.clipboard_append(selected)
        except:
            pass
    
    def show_about(self):
        """Show about dialog"""
        messagebox.showinfo("About", "Convo AI Chatbot\nVersion 1.0\nMulti-language chatbot with GUI\nSupports English, Hindi, and Kannada")
    
    def show_instructions(self):
        """Show instructions dialog"""
        instructions = """
        Instructions:
        - Type your message in the input field and press Enter or click Send.
        - The chatbot supports English, Hindi, and Kannada.
        - Use the menu for additional features like saving/loading chat, changing theme, etc.
        - Clear chat to start fresh.
        """
        messagebox.showinfo("Instructions", instructions)
    
    def on_close(self):
        """Handle window close"""
        if messagebox.askokcancel("Quit", "Do you want to quit?"):
            self.root.destroy()

    def voice_input(self):
        """Voice to text input using speech recognition."""
        try:
            with self.microphone as source:
                self.root.after(0, lambda: self.add_message("Listening... 🔴", "bot"))
                self.recognizer.adjust_for_ambient_noise(source)
                audio = self.recognizer.listen(source, timeout=5)
            
            text = self.recognizer.recognize_google(audio)
            self.entry.delete(0, tk.END)
            self.entry.insert(0, text)
            self.send_message()
        except sr.UnknownValueError:
            self.add_message(
                "Sorry, could not understand audio. Try typing.\n\n"
                "Kshama karein, main audio samajh nahi paaya. Type karke try karein.\n\n"
                "Kshamisi, naanu audio artha maadikolle sAdhyavAgilla. Type mADi prayatnaisi.",
                "bot"
            )
        except sr.RequestError as e:
            self.add_message(
                f"Speech service error: {e}\n\n"
                f"Speech service mein error: {e}\n\n"
                f"Speech service dalli doSha: {e}",
                "bot"
            )
        except Exception as e:
            self.add_message(
                "Voice input error. Use text input.\n\n"
                "Voice input mein error. Text input use karein.\n\n"
                "Voice input dalli doSha. Text input upayogisi.",
                "bot"
            )
    
    def speak(self, text):
        """Text to speech output."""
        try:
            self.tts_engine.say(text)
            self.tts_engine.runAndWait()
        except Exception as e:
            logging.error(f"TTS error: {e}")
    
    def speak_last(self):
        """Speak the last bot response."""
        if self.chat_history and self.chat_history[-1]['sender'] == 'bot':
            threading.Thread(target=self.speak, args=(self.chat_history[-1]['message'],), daemon=True).start()
    
    def update_analytics(self):
        """Update analytics tab with realtime stats."""
        try:
            stats = analytics.get_realtime_stats()
            manager_stats = manager.get_stats()
            
            report = f"""📊 REALTIME ANALYTICS
===================
Total Chats: {stats.get('total_chats', 0)}
Success Rate: {stats.get('success_rate', 0):.1f}%
Top Intent: {manager_stats.get('top_intent', 'N/A')}
Top Lang: {manager_stats.get('top_lang', 'N/A')}
Avg Confidence: {manager_stats.get('avg_confidence', 0):.2f}
Session Turns: {manager_stats.get('total_turns', 0)}

{analytics.generate_report()}
"""
            
            self.stats_text.config(state='normal')
            self.stats_text.delete(1.0, tk.END)
            self.stats_text.insert(tk.END, report)
            self.stats_text.config(state='disabled')
        except Exception as e:
            self.stats_text.config(state='normal')
            self.stats_text.delete(1.0, tk.END)
            self.stats_text.insert(tk.END, f"Analytics error: {e}")
            self.stats_text.config(state='disabled')
    
    def generate_report(self):
        """Generate full analytics report."""
        try:
            report = analytics.generate_report('analytics_report.json')
            messagebox.showinfo("Report Generated", "Full analytics report saved as analytics_report.json")
        except Exception as e:
            messagebox.showerror("Error", f"Report generation failed: {e}")

def main():
    root = tk.Tk()
    app = ChatbotGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()


