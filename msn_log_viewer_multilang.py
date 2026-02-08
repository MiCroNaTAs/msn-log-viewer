import os
import xml.etree.ElementTree as ET
import tkinter as tk
from tkinter import filedialog, messagebox, ttk, scrolledtext
from datetime import datetime
import webbrowser

class LanguageManager:
    """Håndterer oversettelser for applikasjonen"""
    
    TRANSLATIONS = {
        'en': {
            'title': "MSN Log Viewer - Nostalgia Edition",
            'open_log': "📂 Open Log",
            'export_html': "💾 Export HTML",
            'no_file': "No file loaded - select an MSN log file to start",
            'search': "🔍 Search:",
            'stats': "Statistics: -",
            'no_messages': "No messages to display.\n",
            'session_break': "• • •",
            'total': "Total",
            'messages': "messages",
            'file': "📁 File:",
            'participants': "👥 Participants:",
            'period': "📅 Period:",
            'statistics': "📊 Statistics:",
            'no_stats': "Statistics: No messages",
            'select_file': "Select MSN Log File",
            'no_messages_found': "No messages found",
            'no_messages_text': "No messages found in the file.",
            'invalid_xml': "Invalid XML file. Please select a valid MSN log file.",
            'error': "Error",
            'load_error': "Could not load file:",
            'no_data': "No data",
            'load_first': "Load a log file first.",
            'save_html': "Save as HTML",
            'exported': "Exported",
            'file_exported': "File exported! Do you want to open it?",
            'export_error': "Could not export:",
            'msn_conversation': "MSN Messenger Conversation",
            'conversation_stats': "Conversation Statistics",
            'language': "🌐 Language:",
            'norwegian': "🇳🇴 Norwegian",
            'english': "🇬🇧 English"
        },
        'no': {
            'title': "MSN Log Viewer - Nostalgi Edition",
            'open_log': "📂 Åpne logg",
            'export_html': "💾 Eksporter HTML",
            'no_file': "Ingen fil lastet - velg en MSN logg-fil for å starte",
            'search': "🔍 Søk:",
            'stats': "Statistikk: -",
            'no_messages': "Ingen meldinger å vise.\n",
            'session_break': "• • •",
            'total': "Totalt",
            'messages': "meldinger",
            'file': "📁 Fil:",
            'participants': "👥 Deltakere:",
            'period': "📅 Periode:",
            'statistics': "📊 Statistikk:",
            'no_stats': "Statistikk: Ingen meldinger",
            'select_file': "Velg MSN logg-fil",
            'no_messages_found': "Ingen meldinger",
            'no_messages_text': "Fant ingen meldinger i filen.",
            'invalid_xml': "Ugyldig XML-fil. Velg en gyldig MSN logg-fil.",
            'error': "Feil",
            'load_error': "Kunne ikke laste filen:",
            'no_data': "Ingen data",
            'load_first': "Last en logg-fil først.",
            'save_html': "Lagre som HTML",
            'exported': "Eksportert",
            'file_exported': "Filen er eksportert! Vil du åpne den?",
            'export_error': "Kunne ikke eksportere:",
            'msn_conversation': "MSN Samtale",
            'conversation_stats': "Samtale-statistikk",
            'language': "🌐 Språk:",
            'norwegian': "🇳🇴 Norsk",
            'english': "🇬🇧 English"
        }
    }
    
    def __init__(self, language='no'):
        self.current_language = language
    
    def get(self, key):
        """Hent oversettelse for nøkkel"""
        return self.TRANSLATIONS[self.current_language].get(key, key)
    
    def set_language(self, language):
        """Bytt språk"""
        if language in self.TRANSLATIONS:
            self.current_language = language
            return True
        return False

class MSNLogViewer:
    def __init__(self, root):
        self.root = root
        self.lang = LanguageManager('no')  # Start med norsk
        self.root.title(self.lang.get('title'))
        self.root.geometry("1000x700")
        
        # Fargetema inspirert av gammel MSN Messenger
        self.colors = {
            'bg': '#E5E5E5',
            'fg': '#000000',
            'accent': '#0066CC',
            'hover': '#0099FF',
            'msg_bg_from': '#D6E9F8',
            'msg_bg_to': '#F0F0F0',
            'header': '#003366'
        }
        
        self.root.configure(bg=self.colors['bg'])
        
        # Data
        self.current_messages = []
        self.current_file = None
        
        # Opprett widgets
        self.create_widgets()
        
    def create_widgets(self):
        # Top header frame
        header_frame = tk.Frame(self.root, bg=self.colors['header'], height=60)
        header_frame.pack(fill=tk.X, padx=0, pady=0)
        header_frame.pack_propagate(False)
        
        # Logo/Title
        self.title_label = tk.Label(
            header_frame, 
            text=f"📩 {self.lang.get('title')}", 
            font=("Arial", 16, "bold"),
            bg=self.colors['header'],
            fg='white'
        )
        self.title_label.pack(side=tk.LEFT, padx=20, pady=10)
        
        # Language selector in header
        lang_frame = tk.Frame(header_frame, bg=self.colors['header'])
        lang_frame.pack(side=tk.RIGHT, padx=20)
        
        self.lang_label = tk.Label(
            lang_frame,
            text=self.lang.get('language'),
            font=("Arial", 9),
            bg=self.colors['header'],
            fg='white'
        )
        self.lang_label.pack(side=tk.LEFT, padx=(0, 5))
        
        self.lang_var = tk.StringVar(value=self.lang.get('norwegian'))
        self.lang_combo = ttk.Combobox(
            lang_frame,
            textvariable=self.lang_var,
            values=[self.lang.get('norwegian'), self.lang.get('english')],
            state='readonly',
            width=12,
            font=("Arial", 9)
        )
        self.lang_combo.pack(side=tk.LEFT)
        self.lang_combo.bind('<<ComboboxSelected>>', self.change_language)
        
        # Button frame
        button_frame = tk.Frame(header_frame, bg=self.colors['header'])
        button_frame.pack(side=tk.RIGHT, padx=(0, 20))
        
        # Buttons
        btn_style = {
            'font': ("Arial", 10),
            'bg': self.colors['accent'],
            'fg': 'white',
            'relief': tk.FLAT,
            'cursor': 'hand2',
            'padx': 15,
            'pady': 5
        }
        
        self.load_btn = tk.Button(
            button_frame, 
            text=self.lang.get('open_log'),
            command=self.load_log_file,
            **btn_style
        )
        self.load_btn.pack(side=tk.LEFT, padx=5)
        
        self.export_btn = tk.Button(
            button_frame,
            text=self.lang.get('export_html'),
            command=self.export_to_html,
            state=tk.DISABLED,
            **btn_style
        )
        self.export_btn.pack(side=tk.LEFT, padx=5)
        
        # Info frame
        info_frame = tk.Frame(self.root, bg=self.colors['bg'])
        info_frame.pack(fill=tk.X, padx=20, pady=10)
        
        self.info_label = tk.Label(
            info_frame,
            text=self.lang.get('no_file'),
            font=("Arial", 10),
            bg=self.colors['bg'],
            fg=self.colors['fg'],
            anchor='w'
        )
        self.info_label.pack(fill=tk.X)
        
        # Search frame
        search_frame = tk.Frame(self.root, bg=self.colors['bg'])
        search_frame.pack(fill=tk.X, padx=20, pady=(0, 10))
        
        self.search_label = tk.Label(
            search_frame,
            text=self.lang.get('search'),
            font=("Arial", 10),
            bg=self.colors['bg']
        )
        self.search_label.pack(side=tk.LEFT, padx=(0, 10))
        
        self.search_var = tk.StringVar()
        self.search_var.trace('w', lambda *args: self.filter_messages())
        
        self.search_entry = tk.Entry(
            search_frame,
            textvariable=self.search_var,
            font=("Arial", 10),
            relief=tk.FLAT,
            bg='white'
        )
        self.search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # Main content frame with chat-style display
        content_frame = tk.Frame(self.root, bg='white', relief=tk.SUNKEN, bd=1)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
        # Chat display area
        self.chat_display = scrolledtext.ScrolledText(
            content_frame,
            wrap=tk.WORD,
            font=("Arial", 10),
            bg='white',
            relief=tk.FLAT,
            padx=10,
            pady=10,
            state=tk.DISABLED
        )
        self.chat_display.pack(fill=tk.BOTH, expand=True)
        
        # Configure text tags for chat styling
        self.chat_display.tag_config('timestamp', foreground='#666666', font=("Arial", 9))
        self.chat_display.tag_config('sender1', foreground='#0066CC', font=("Arial", 10, "bold"))
        self.chat_display.tag_config('sender2', foreground='#CC6600', font=("Arial", 10, "bold"))
        self.chat_display.tag_config('message', font=("Arial", 10))
        self.chat_display.tag_config('session_break', foreground='#999999', font=("Arial", 9, "italic"))
        
        # Stats frame
        stats_frame = tk.Frame(self.root, bg=self.colors['bg'])
        stats_frame.pack(fill=tk.X, padx=20, pady=(0, 10))
        
        self.stats_label = tk.Label(
            stats_frame,
            text=self.lang.get('stats'),
            font=("Arial", 9),
            bg=self.colors['bg'],
            fg='#666666',
            anchor='w'
        )
        self.stats_label.pack(fill=tk.X)
    
    def change_language(self, event=None):
        """Bytt språk og oppdater UI"""
        selected = self.lang_var.get()
        new_lang = 'no' if '🇳🇴' in selected else 'en'
        self.lang.set_language(new_lang)
        
        # Oppdater dropdown-verdier
        self.lang_combo['values'] = [self.lang.get('norwegian'), self.lang.get('english')]
        
        # Oppdater alle tekster
        self.root.title(self.lang.get('title'))
        self.title_label.config(text=f"📩 {self.lang.get('title')}")
        self.lang_label.config(text=self.lang.get('language'))
        self.load_btn.config(text=self.lang.get('open_log'))
        self.export_btn.config(text=self.lang.get('export_html'))
        self.search_label.config(text=self.lang.get('search'))
        
        # Oppdater info hvis fil er lastet
        if self.current_file:
            self.update_info(None)
            self.update_statistics(self.current_messages)
            # Re-display messages to update session breaks
            self.display_messages()
        else:
            self.info_label.config(text=self.lang.get('no_file'))
            self.stats_label.config(text=self.lang.get('stats'))
        
    def load_log_file(self):
        file_path = filedialog.askopenfilename(
            title=self.lang.get('select_file'),
            filetypes=[("XML files", "*.xml"), ("All files", "*.*")]
        )
        
        if not file_path:
            return
            
        try:
            # Parse XML
            tree = ET.parse(file_path)
            root = tree.getroot()
            
            # Hent meldinger
            messages = root.findall(".//Message")
            
            if not messages:
                messagebox.showwarning(
                    self.lang.get('no_messages_found'), 
                    self.lang.get('no_messages_text')
                )
                return
            
            self.current_file = file_path
            self.current_messages = []
            
            # Parse alle meldinger
            for msg in messages:
                try:
                    timestamp = msg.get("DateTime", "")
                    date = msg.get("Date", "")
                    time = msg.get("Time", "")
                    session_id = msg.get("SessionID", "")
                    
                    # Parse timestamp
                    try:
                        parsed_time = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
                        formatted_time = parsed_time.strftime("%d.%m.%Y %H:%M:%S")
                    except:
                        formatted_time = f"{date} {time}"
                    
                    # Hent avsender og mottaker
                    from_user = msg.find("From/User")
                    to_user = msg.find("To/User")
                    
                    sender = from_user.get("FriendlyName", "Unknown") if from_user is not None else "Unknown"
                    recipient = to_user.get("FriendlyName", "Unknown") if to_user is not None else "Unknown"
                    
                    # Hent melding
                    text_elem = msg.find("Text")
                    message_text = text_elem.text if text_elem is not None and text_elem.text else ""
                    
                    self.current_messages.append({
                        'timestamp': formatted_time,
                        'sender': sender,
                        'recipient': recipient,
                        'message': message_text,
                        'session_id': session_id
                    })
                except Exception as e:
                    print(f"Error parsing message: {e}")
                    continue
            
            # Oppdater display
            self.display_messages()
            self.update_info(root)
            self.export_btn.config(state=tk.NORMAL)
            
        except ET.ParseError:
            messagebox.showerror(
                self.lang.get('error'), 
                self.lang.get('invalid_xml')
            )
        except Exception as e:
            messagebox.showerror(
                self.lang.get('error'), 
                f"{self.lang.get('load_error')}\n{str(e)}"
            )
    
    def display_messages(self, filtered_messages=None):
        messages = filtered_messages if filtered_messages is not None else self.current_messages
        
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.delete(1.0, tk.END)
        
        if not messages:
            self.chat_display.insert(tk.END, self.lang.get('no_messages'), 'session_break')
            self.chat_display.config(state=tk.DISABLED)
            return
        
        last_session = None
        sender_colors = {}
        color_index = 0
        
        for msg in messages:
            # Session break
            if msg['session_id'] != last_session:
                if last_session is not None:
                    self.chat_display.insert(tk.END, "\n" + "─" * 80 + "\n\n", 'session_break')
                last_session = msg['session_id']
            
            # Assign color to sender
            if msg['sender'] not in sender_colors:
                sender_colors[msg['sender']] = f"sender{(color_index % 2) + 1}"
                color_index += 1
            
            # Display message
            self.chat_display.insert(tk.END, f"[{msg['timestamp']}] ", 'timestamp')
            self.chat_display.insert(tk.END, f"{msg['sender']}: ", sender_colors[msg['sender']])
            self.chat_display.insert(tk.END, f"{msg['message']}\n", 'message')
        
        self.chat_display.config(state=tk.DISABLED)
        self.chat_display.see(1.0)  # Scroll to top
        
        # Update statistics
        self.update_statistics(messages)
    
    def filter_messages(self):
        search_term = self.search_var.get().lower()
        
        if not search_term:
            self.display_messages()
            return
        
        filtered = [
            msg for msg in self.current_messages
            if search_term in msg['message'].lower() or 
               search_term in msg['sender'].lower()
        ]
        
        self.display_messages(filtered)
    
    def update_info(self, log_element):
        # Hent deltakere
        participants = set()
        for msg in self.current_messages:
            participants.add(msg['sender'])
            participants.add(msg['recipient'])
        
        # Finn første og siste melding
        if self.current_messages:
            first_date = self.current_messages[0]['timestamp']
            last_date = self.current_messages[-1]['timestamp']
            
            info_text = f"{self.lang.get('file')} {os.path.basename(self.current_file)} | "
            info_text += f"{self.lang.get('participants')} {', '.join(sorted(participants))} | "
            info_text += f"{self.lang.get('period')} {first_date} - {last_date}"
        else:
            info_text = f"{self.lang.get('file')} {os.path.basename(self.current_file)}"
        
        self.info_label.config(text=info_text)
    
    def update_statistics(self, messages):
        if not messages:
            self.stats_label.config(text=self.lang.get('no_stats'))
            return
        
        # Beregn statistikk
        total_messages = len(messages)
        
        # Meldinger per person
        sender_counts = {}
        for msg in messages:
            sender_counts[msg['sender']] = sender_counts.get(msg['sender'], 0) + 1
        
        stats_text = f"{self.lang.get('statistics')} {self.lang.get('total')}: {total_messages} {self.lang.get('messages')} | "
        
        for sender, count in sorted(sender_counts.items(), key=lambda x: x[1], reverse=True):
            percentage = (count / total_messages) * 100
            stats_text += f"{sender}: {count} ({percentage:.1f}%) | "
        
        self.stats_label.config(text=stats_text[:-3])  # Remove last " | "
    
    def export_to_html(self):
        if not self.current_messages:
            messagebox.showwarning(
                self.lang.get('no_data'), 
                self.lang.get('load_first')
            )
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".html",
            filetypes=[("HTML files", "*.html"), ("All files", "*.*")],
            title=self.lang.get('save_html')
        )
        
        if not file_path:
            return
        
        try:
            # Generate HTML
            html_content = self.generate_html()
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            # Ask to open
            if messagebox.askyesno(
                self.lang.get('exported'), 
                self.lang.get('file_exported')
            ):
                webbrowser.open('file://' + os.path.abspath(file_path))
                
        except Exception as e:
            messagebox.showerror(
                self.lang.get('error'), 
                f"{self.lang.get('export_error')}\n{str(e)}"
            )
    
    def generate_html(self):
        # Get participants
        participants = set()
        for msg in self.current_messages:
            participants.add(msg['sender'])
        
        html = f"""<!DOCTYPE html>
<html lang="{self.lang.current_language}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{self.lang.get('msn_conversation')} - {', '.join(sorted(participants))}</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            max-width: 900px;
            margin: 0 auto;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }}
        .container {{
            background: white;
            border-radius: 10px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
            overflow: hidden;
        }}
        .header {{
            background: #0066CC;
            color: white;
            padding: 20px;
        }}
        .header h1 {{
            margin: 0;
            font-size: 24px;
        }}
        .header p {{
            margin: 5px 0 0 0;
            opacity: 0.9;
        }}
        .chat {{
            padding: 20px;
            max-height: 70vh;
            overflow-y: auto;
        }}
        .message {{
            margin-bottom: 15px;
            padding: 10px;
            border-radius: 5px;
            background: #f5f5f5;
        }}
        .timestamp {{
            font-size: 11px;
            color: #666;
            margin-bottom: 3px;
        }}
        .sender {{
            font-weight: bold;
            margin-bottom: 5px;
        }}
        .sender1 {{
            color: #0066CC;
        }}
        .sender2 {{
            color: #CC6600;
        }}
        .text {{
            color: #333;
            line-height: 1.4;
        }}
        .session-break {{
            text-align: center;
            color: #999;
            margin: 20px 0;
            font-size: 12px;
            border-top: 1px solid #ddd;
            padding-top: 10px;
        }}
        .stats {{
            background: #f9f9f9;
            padding: 15px 20px;
            border-top: 1px solid #eee;
            font-size: 13px;
            color: #666;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📩 {self.lang.get('msn_conversation')}</h1>
            <p>{self.lang.get('participants')}: {', '.join(sorted(participants))}</p>
        </div>
        <div class="chat">
"""
        
        last_session = None
        sender_colors = {}
        color_index = 0
        
        for msg in self.current_messages:
            # Session break
            if msg['session_id'] != last_session:
                if last_session is not None:
                    html += f'<div class="session-break">{self.lang.get("session_break")}</div>\n'
                last_session = msg['session_id']
            
            # Assign color
            if msg['sender'] not in sender_colors:
                sender_colors[msg['sender']] = f"sender{(color_index % 2) + 1}"
                color_index += 1
            
            html += f"""
            <div class="message">
                <div class="timestamp">[{msg['timestamp']}]</div>
                <div class="sender {sender_colors[msg['sender']]}">{msg['sender']}:</div>
                <div class="text">{msg['message']}</div>
            </div>
"""
        
        # Statistics
        total = len(self.current_messages)
        sender_counts = {}
        for msg in self.current_messages:
            sender_counts[msg['sender']] = sender_counts.get(msg['sender'], 0) + 1
        
        stats_html = f'<div class="stats"><strong>{self.lang.get("conversation_stats")}:</strong> '
        for sender, count in sorted(sender_counts.items(), key=lambda x: x[1], reverse=True):
            percentage = (count / total) * 100
            stats_html += f'{sender}: {count} {self.lang.get("messages")} ({percentage:.1f}%) • '
        stats_html = stats_html[:-3] + '</div>'
        
        html += f"""
        </div>
        {stats_html}
    </div>
</body>
</html>
"""
        return html

def main():
    root = tk.Tk()
    app = MSNLogViewer(root)
    root.mainloop()

if __name__ == "__main__":
    main()
