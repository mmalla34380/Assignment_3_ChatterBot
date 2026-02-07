"""
Simple Q&A Chatbot using ChatterBot
Python 3.11 compatible
Single-file, terminal-based chatbot
"""

# ---- Python 3.11 compatibility patch ----
import collections
import collections.abc

collections.Mapping = collections.abc.Mapping
collections.MutableMapping = collections.abc.MutableMapping
collections.Sequence = collections.abc.Sequence
# ----------------------------------------

from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer


def main():
    # Create chatbot
    bot = ChatBot(
        "SimpleBot",
        storage_adapter="chatterbot.storage.SQLStorageAdapter",
        database_uri="sqlite:///database.sqlite3"
    )

    # Train chatbot with simple conversations (NO corpus)
    trainer = ListTrainer(bot)

    trainer.train([
        "Good morning!",
        "I am doing very well, thank you for asking.",
        "How are you?",
        "I am doing great!",
        "What is your name?",
        "My name is SimpleBot.",
        "Thank you",
        "You're welcome.",
        "Bye",
        "Goodbye! Have a nice day."
    ])

    print("🤖 Chatbot is ready! Type 'exit' to quit.\n")

    # Chat loop
    while True:
        user_input = input("user: ")

        if user_input.lower() in ["exit", "quit", "bye"]:
            print("bot: Goodbye! 👋")
            break

        response = bot.get_response(user_input)
        print("bot:", response)


if __name__ == "__main__":
    main()
