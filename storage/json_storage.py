import json
import os
from typing import Dict, Optional

class JsonStorage:
    def __init__(self, filename: str):
        self.filename = f"data/{filename}.json"
        self._ensure_file_exists()

    def _ensure_file_exists(self):
        os.makedirs("data", exist_ok=True)
        if not os.path.exists(self.filename):
            with open(self.filename, 'w') as f:
                json.dump({}, f)

    def get_all(self) -> Dict:
        with open(self.filename, 'r') as f:
            return json.load(f)

    def get(self, key: str) -> Optional[Dict]:
        data = self.get_all()
        return data.get(str(key))

    def set(self, key: str, value: Dict):
        data = self.get_all()
        data[str(key)] = value
        with open(self.filename, 'w') as f:
            json.dump(data, f, indent=2)

    def delete(self, key: str):
        data = self.get_all()
        if str(key) in data:
            del data[str(key)]
            with open(self.filename, 'w') as f:
                json.dump(data, f, indent=2)
