# Simple global chat history
chat_history = []

def get_chat_history():
    return chat_history

def add_to_history(user, bot):
    chat_history.append((user, bot))