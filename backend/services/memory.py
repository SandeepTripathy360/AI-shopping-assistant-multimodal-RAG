class ConversationMemory:

    def __init__(self):
        self.history = []

    def add_user_message(self, message):
        self.history.append({"role": "user", "content": message})

    def add_ai_message(self, message):
        self.history.append({"role": "assistant", "content": message})

    def get_history(self):
        return "\n".join(
            f"{m['role'].upper()}: {m['content']}"
            for m in self.history
        )

    def clear(self):
        self.history = []