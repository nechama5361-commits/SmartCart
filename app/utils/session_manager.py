class SessionManager:
    def __init__(self):
        self.sessions = {}

    def get_session(self, session_id: str):
        return self.sessions.get(session_id, {"step": 0, "data": {}})

    def update_session(self, session_id: str, data):
        self.sessions[session_id] = data

    def clear_session(self, session_id: str):
        if session_id in self.sessions:
            del self.sessions[session_id]
