"""
=========================================
Warisha AI Assistant
Knowledge Base
Version 1.1
=========================================
"""

RESPONSES = {

    # ---------------- Greetings ----------------

    "hello": "Hello! 👋 How can I help you today?",

    "hi": "Hi! 😊 Nice to see you.",

    "hey": "Hey! What can I do for you today?",

    "good morning": "Good morning! ☀️ Hope you have a wonderful day.",

    "good afternoon": "Good afternoon! 😊",

    "good evening": "Good evening! 🌙",

    "bye": "Goodbye! Have a great day. 👋",

    "goodbye": "See you next time! 😊",

    "thanks": "You're welcome! 😊",

    "thank you": "You're most welcome!",

    # ---------------- Identity ----------------

    "who are you":
        "I am Warisha AI Assistant, a desktop rule-based chatbot built using Python and Tkinter.",

    "what are you":
        "I'm a rule-based chatbot. I answer questions based on predefined rules and responses.",

    "who made you":
        "I was developed by Warisha Amjad as a Software Engineering portfolio project.",

    "your name":
        "My name is Warisha AI Assistant.",

    # ---------------- Programming ----------------

    "python":
        "Python is a high-level, easy-to-learn programming language widely used for web development, AI, automation, and data science.",

    "java":
        "Java is an object-oriented programming language commonly used for enterprise software and Android development.",

    "c++":
        "C++ is a powerful programming language often used in game development and system programming.",

    "html":
        "HTML stands for HyperText Markup Language and is used to create web pages.",

    "css":
        "CSS is used to style HTML pages and improve their appearance.",

    "javascript":
        "JavaScript adds interactivity and dynamic behavior to web pages.",

    "sql":
        "SQL is a language used to store, retrieve, and manage data in databases.",

    "oop":
        "Object-Oriented Programming is a programming paradigm based on classes and objects.",

    # ---------------- AI ----------------

    "ai":
        "Artificial Intelligence enables computers to perform tasks that normally require human intelligence.",

    "machine learning":
        "Machine Learning is a branch of AI where systems learn patterns from data instead of being explicitly programmed.",

    "deep learning":
        "Deep Learning uses neural networks with many layers to solve complex problems like image recognition.",

    "llm":
        "LLM stands for Large Language Model. It is trained on huge amounts of text to understand and generate human language.",

    "chatgpt":
        "ChatGPT is an AI assistant powered by a Large Language Model (LLM).",

    # ---------------- General ----------------

    "time":
        "I can't provide the current time yet. This feature can be added later.",

    "date":
        "I can't provide today's date yet. This feature can be added later.",

    "weather":
        "I can't access live weather information because I'm a rule-based chatbot.",

    "your purpose":
        "My purpose is to answer predefined questions and demonstrate desktop chatbot development using Python.",

    "help":
        """I can answer questions about:

• Python
• Java
• C++
• HTML
• CSS
• JavaScript
• SQL
• AI
• Machine Learning
• Deep Learning
• LLM

You can also ask:
• Who are you?
• Who made you?
• Your name
""",

    # ---------------- Portfolio ----------------

    "portfolio":
        "A software engineering portfolio is a collection of projects that demonstrate your technical skills and experience.",

    "github":
        "GitHub is a platform used to host, manage, and collaborate on software projects using Git.",

    "resume":
        "A resume summarizes your education, skills, projects, and experience for employers.",

    # ---------------- Farewell ----------------

    "see you":
        "See you again! 😊",

    "exit":
        "Goodbye! Thank you for using Warisha AI Assistant."
}


# ======================================================
# Default Response
# ======================================================

DEFAULT_RESPONSE = (
    "I'm sorry, I don't know the answer to that yet.\n\n"
    "This application is a Rule-Based Chatbot, so I can only answer "
    "questions that have been programmed into my knowledge base.\n\n"
    "Try asking about Python, AI, HTML, CSS, JavaScript, SQL, "
    "GitHub, or use the Help option from the menu."
)