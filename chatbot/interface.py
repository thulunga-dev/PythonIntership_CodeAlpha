
from pathlib import Path
from datetime import datetime

from .engine import IntentMatcher
from .memory import MemoryManager


class Chatbot:
    """Handles the chatbot interface and conversation flow."""

    def __init__(self):
        # Initialize chatbot components
        self.matcher = IntentMatcher()
        self.memory = MemoryManager()

        # Path to the conversation history file
        self.history_file = (
            Path(__file__).parent.parent / "data" / "chat_history.txt"
        )

        # Stores the conversation start time
        self.start_time = None

    def save_message(self, sender, message):
        """Save a message to the conversation history."""

        with open(self.history_file, "a", encoding="utf-8") as file:
            file.write(f"{sender}: {message}\n")

    def start_conversation(self):
        """Record the start time of the conversation."""

        self.start_time = datetime.now()
        timestamp = self.start_time.strftime("%Y-%m-%d %H:%M:%S")

        with open(self.history_file, "a", encoding="utf-8") as file:
            file.write("=" * 50 + "\n")
            file.write(f"Conversation Started : {timestamp}\n")
            file.write("=" * 50 + "\n\n")

    def end_conversation(self):
        """Record the end time and duration of the conversation."""

        end_time = datetime.now()
        timestamp = end_time.strftime("%Y-%m-%d %H:%M:%S")
        duration = str(end_time - self.start_time).split(".")[0]

        with open(self.history_file, "a", encoding="utf-8") as file:
            file.write("\n")
            file.write("=" * 50 + "\n")
            file.write(f"Conversation Ended : {timestamp}\n")
            file.write(f"Duration           : {duration}\n")
            file.write("=" * 50 + "\n\n")

    def run(self):
        """Start the chatbot and process user input."""

        print("🤖 AlphaCode Chatbot")
        print("Type 'exit' to quit.\n")

        # Start logging the conversation
        self.start_conversation()

        while True:
            # Read and clean the user's input
            user_input = input("You: ").strip()

            # Save the user's message
            self.save_message("You", user_input)

            # Exit the chatbot
            if user_input.lower() in ["exit", "quit", "stop"]:
                print("Bot: Goodbye!")
                self.save_message("Bot", "Goodbye!")
                self.end_conversation()
                break

            # Try to remember new information
            response = self.memory.remember(user_input)

            if response:
                print(f"Bot: {response}")
                self.save_message("Bot", response)
                continue

            # Try to recall previously stored information
            response = self.memory.recall(user_input)

            if response:
                print(f"Bot: {response}")
                self.save_message("Bot", response)
                continue

            # Generate a response using the regex engine
            response = self.matcher.get_response(user_input)

            print(f"Bot: {response}")
            self.save_message("Bot", response)
