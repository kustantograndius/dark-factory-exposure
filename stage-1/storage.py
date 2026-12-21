import json
import os
import threading

class Storage:
    def __init__(self, data_dir):
        self.data_dir = data_dir
        os.makedirs(self.data_dir, exist_ok=True)
        self.data_file = os.path.join(data_dir, 'data.json')
        self.lock = threading.Lock()
        self.data = self._load()
        self.highest_day = 0

    def _load(self):
        if not os.path.exists(self.data_file):
            return {"teams": {}, "deployments": {}, "advisories": {}, "day": 0}
        with open(self.data_file, 'r') as f:
            return json.load(f)

    def _save(self):
        with open(self.data_file, 'w') as f:
            json.dump(self.data, f)

    def update(self, day, update_func):
        with self.lock:
            if day < self.data.get('day', 0):
                return False, "409 stale_time"
            
            # Perform update
            success, result = update_func(self.data)
            if success:
                self.data['day'] = day
                self._save()
                return True, result
            else:
                return False, result
