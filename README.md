# 🤖 AlphaChatbot

A modular rule-based chatbot built with **Python**, **Object-Oriented Programming (OOP)**, and **Regular Expressions (Regex)**.

The chatbot matches user input against predefined regex patterns, stores conversation history, and remembers information during the current chat session.

---

# ✨ Features

## 💬 Conversation

* Rule-based chatbot
* Natural responses using Regular Expressions (Regex)
* Randomized responses
* Random fallback responses
* Case-insensitive input matching
* Input cleanup using `strip()`

## 🧠 Session Memory

* Remembers the user's name during the current conversation
* Recalls remembered information when asked
* Memory resets when the chatbot is restarted

## 📜 Chat History

* Automatically saves conversations
* Records conversation start time
* Records conversation end time
* Calculates session duration

## 🏗️ Software Design

* Modular project structure
* Object-Oriented Programming (OOP)
* Separation of concerns
* Easy to extend with new intents and features

---

# 📁 Project Structure

```text
AlphaCode_Chatbot/
│
├── chatbot/
│   ├── __init__.py
│   ├── engine.py          # Regex matching engine
│   ├── interface.py       # Chat interface
│   └── memory.py          # Session memory manager
│
├── data/
│   ├── rules.json         # Chatbot responses
│   └── chat_history.txt   # Conversation logs
│
├── main.py
├── requirements.txt
└── README.md
```

---

# 🚀 Getting Started

## Clone the repository

```bash
git clone https://github.com/your-username/AlphaCode_Chatbot.git
```

## Navigate to the project

```bash
cd AlphaCode_Chatbot
```

## Run the chatbot

```bash
python main.py
```

---

# 💬 Example Conversation

```text
🤖 AlphaCode Chatbot
Type 'exit' to quit.

You: Hello
Bot: Hi there!

You: My name is Thulu
Bot: Nice to meet you, Thulu! I'll remember your name.

You: What is my name?
Bot: Your name is Thulu.

You: Bye
Bot: Goodbye!
```

---

# 📜 Example Chat History

```text
==================================================
Conversation Started : 2026-06-29 18:30:05
==================================================

You: Hello
Bot: Hi there!

You: My name is Thulu
Bot: Nice to meet you, Thulu! I'll remember your name.

You: What is my name?
Bot: Your name is Thulu.

You: Bye
Bot: Goodbye!

==================================================
Conversation Ended : 2026-06-29 18:33:12
Duration           : 0:03:07
==================================================
```

---

# 🛠️ Technologies Used

* Python 3
* Object-Oriented Programming (OOP)
* Regular Expressions (`re`)
* JSON
* `random`
* `datetime`
* `pathlib`

# 🎯 Learning Objectives

This project demonstrates:

* Python classes and objects
* Modular project organization
* File handling
* JSON parsing
* Regular expressions
* Session memory
* Date and time handling
* Clean code practices

---

# 🚀 Future Improvements

* Remember additional user information (age, hobby, favorite color, city)
* Typing animation
* Conversation statistics
* Calculator support
* Date & time commands
* Weather API integration
* AI-powered fallback responses

---

# 👨‍💻 Author

**Thulunga Narzary**

Computer Science Graduate | Python Developer | AI & Data Science 
