import json
import re
import random
from pathlib import Path


class IntentMatcher:
    """Matches user input against predefined regex patterns."""

    def __init__(self):
        # Stores compiled regex rules
        self.rules = []

        # Default responses when no rule matches
        self.fallbacks = [
            "I'm not sure I understand that.",
            "Could you rephrase your question?",
            "Interesting! Tell me a little more.",
            "I'm still learning. Can you ask that differently?",
            "I don't have an answer for that yet."
        ]

        # Load chatbot rules from the JSON file
        self.load_rules()

    def load_rules(self):
        """Load and compile regex patterns from rules.json."""

        rules_path = Path(__file__).parent.parent / "data" / "rules.json"

        with open(rules_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        # Compile each regex pattern for faster matching
        for pattern, response in data.items():
            compiled_pattern = re.compile(pattern, re.IGNORECASE)
            self.rules.append((compiled_pattern, response))

    def get_response(self, user_input):
        """Return the chatbot response for the given user input."""

        # Remove unnecessary spaces
        user_input = user_input.strip()

        # Check each regex pattern
        for pattern, response in self.rules:

            if pattern.search(user_input):

                # Select a random response if multiple responses exist
                if isinstance(response, list):
                    return random.choice(response)

                return response

        # Return a random fallback response if nothing matches
        return random.choice(self.fallbacks)

