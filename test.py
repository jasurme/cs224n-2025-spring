from typing import Optional
import sqlite3
import os
class Message:
    def __init__(self, type:int, text:str):
        self.type = type
        self.text = text
    
    def _format_message(self):
        type_mapping = {1: {"type":"system_message", "intent": "you are helpful assistant"},
                        2: {"type":"human_message", "intent": "it is human message"}, 
                        3: {"type":"ai_message", "intent": "it is ai-generated message"}}

        return f"<{type_mapping[self.type]['type']} intent={type_mapping[self.type]['intent']}>{self.text}</{type_mapping[self.type]['type']}>"

    def __str__(self):
        return self._format_message()
    def __repr__(self):
        return self._format_message()

class Messages:
    def __init__(self, message: Optional[str | list | Message] = None):
        self.message = message
        self._initialize()
    
    def _initialize(self):
        if self.message:
            os.makedirs("message_bank", exist_ok=True)
            conn = sqlite3.connect("messages.db")
            c = conn.cursor()
            c.execute("CREATE TABLE IF NOT EXISTS messages (message TEXT)")
            conn.commit()
            conn.close()
    
    def add(self, message1):
        conn = sqlite3.connect("messages.db")
        c = conn.cursor()
        c.execute("INSERT into messages (message) values (?)", (message1, ))
        conn.commit()
        print('successfully added')
        conn.close()
    

  

messages = []
messages.append(Message(1, "you are lionel messi who speak in eng"))

# gemini = Gemini(model="gemini-2.0-flash")
# messages.append(Message(2, 'whoa are you'))
# ai = gemini.generate(messages)
# print(ai)
message_bank = Messages('a')
message_bank.add(message1='ai')