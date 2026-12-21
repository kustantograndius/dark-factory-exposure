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

    def get_token_role(self, token):
        # We need to map tokens to roles
        # Looking at handlers.py, tokens are stored in self.data['tokens']
        # The spec says:
        # ops gives the feed, the scanner or a team a new token.
        # So we should have a mapping: {token: role}
        # In our reset, we initialize them.
        tokens = self.data.get('tokens', {})
        # tokens is {"feed": "...", "scanner": "...", "ops": "..."}
        # Actually, let's look at the structure in handlers.py again
        # The reset code:
        # \"tokens\": {
        #    \"feed\": data.get('feed_token'),
        #    \"scanner\": data.get('scanner_token'),
        #    \"ops\": data.get('ops_token')
        # }
        # This seems to store the tokens BY ROLE.
        # But incoming requests have headers Authorization: Bearer <token>.
        # We need to find which role corresponds to that token.
        for role, stored_token in tokens.items():
            if stored_token == token:
                return role
        # Also check team tokens which are stored differently?
        # \"teams\": {t['team_id']: t for t in data.get('teams', [])}
        # A team token would likely be associated with the team in the 'teams' dict.
        # Let's inspect 'teams' structure in memory if possible, but for now
        # let's assume we need to iterate over teams to check their tokens.
        for team_id, team_data in self.data.get('teams', {}).items():
            if team_data.get('token') == token:
                return 'team'
        return None
