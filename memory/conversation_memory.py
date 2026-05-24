import json
import os

class ConversationMemory:

    def __init__(self):
        self.path = "memory_store/chat_history.json"

        # ✅ AUTO CREATE FOLDER
        os.makedirs(os.path.dirname(self.path), exist_ok=True)

        # ✅ AUTO CREATE FILE
        if not os.path.exists(self.path):
            with open(self.path, "w") as f:
                json.dump([], f)

    def load(self):
        with open(self.path, "r") as f:
            return json.load(f)

    def save(self, messages):
        with open(self.path, "w") as f:
            json.dump(messages, f, indent=4)

    def add(self, role, content):
        messages = self.load()
        messages.append({"role": role, "content": content})
        self.save(messages)
        return messages

    def get(self):
        return self.load()