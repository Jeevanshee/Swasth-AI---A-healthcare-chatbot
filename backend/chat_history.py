from typing import List, Dict
import uuid
from datetime import datetime

import json
import os

class ChatHistoryManager:
    def __init__(self, storage_file="chat_history.json"):
        self.storage_file = storage_file
        self.history: Dict[str, List[Dict]] = self._load_history()

    def _load_history(self) -> Dict[str, List[Dict]]:
        if not os.path.exists(self.storage_file):
            return {}
        try:
            with open(self.storage_file, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            return {}

    def _save_history(self):
        with open(self.storage_file, 'w') as f:
            json.dump(self.history, f, indent=2)

    def add_message(self, user_email: str, role: str, message: str):
        if user_email not in self.history:
            self.history[user_email] = []
        
        self.history[user_email].append({
            "id": str(uuid.uuid4()),
            "timestamp": datetime.now().isoformat(),
            "role": role,
            "message": message
        })
        self._save_history()

    def get_history(self, user_email: str) -> List[Dict]:
        return self.history.get(user_email, [])

    def clear_history(self, user_email: str):
        if user_email in self.history:
            del self.history[user_email]
            self._save_history()
