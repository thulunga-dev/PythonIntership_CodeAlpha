class MemoryManager:
    """Stores and retrieves user information during the current chat session."""

    def __init__(self):
        # Dictionary used to store session data
        self.memory = {}

    def set(self, key, value):
        """Store a value in memory."""
        self.memory[key] = value

    def get(self, key):
        """Retrieve a value from memory."""
        return self.memory.get(key)

    def has(self, key):
        """Check whether a key exists in memory."""
        return key in self.memory

    def clear(self):
        """Clear all stored session data."""
        self.memory.clear()

    def remember(self, user_input):
        """Extract and store user information from the input."""

        user_input = user_input.strip()

        # Remember the user's name
        if user_input.lower().startswith("my name is "):
            name = user_input[11:].strip()

            self.set("name", name)

            return f"Nice to meet you, {name}! I'll remember your name."

        return None

    def recall(self, user_input):
        """Retrieve previously stored information."""

        user_input = user_input.strip().lower()

        # Recall the user's name
        if user_input == "what is my name":
            if self.has("name"):
                return f"Your name is {self.get('name')}."

            return "I don't know your name yet."

        return None

