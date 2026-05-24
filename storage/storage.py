import json
import os


class Storage:

    def __init__(self, file_path):

        self.file_path = file_path

        folder = os.path.dirname(file_path)
        os.makedirs(folder, exist_ok=True)

        if not os.path.exists(file_path):
            with open(file_path, "w") as f:
                json.dump([], f)

    def read(self):

        with open(self.file_path, "r") as f:
            return json.load(f)

    def write(self, data):

        with open(self.file_path, "w") as f:
            json.dump(data, f, indent=4)