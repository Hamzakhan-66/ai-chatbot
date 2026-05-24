import json
import os

class ProfileMemory:

    def __init__(self):
        self.path = "memory_store/user_profile.json"

    def load_profile(self):
        if not os.path.exists(self.path):
            return {}
        with open(self.path, "r") as f:
            return json.load(f)

    def save_profile(self, data):
        with open(self.path, "w") as f:
            json.dump(data, f, indent=4)

    def update(self, key, value):
        profile = self.load_profile()
        profile[key] = value
        self.save_profile(profile)