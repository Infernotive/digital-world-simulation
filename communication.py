# Stub for agent communication and emergent language

class CommunicationSystem:
    def __init__(self):
        self.messages = []

    def send(self, sender, receiver, message):
        self.messages.append((sender, receiver, message))

    def get_messages(self, agent):
        return [msg for msg in self.messages if msg[1] == agent]