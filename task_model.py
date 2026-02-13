from datetime import datetime

class Task:
    def __init__(self, name):
        self.name = name
        self.completed = False
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M")
