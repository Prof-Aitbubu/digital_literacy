# data/questions_data.py

# -----------------------------
# Level 1
# -----------------------------
level1_questions = [
    {
        "question": "What does 'CPU' stand for?",
        "options": ["Central Processing Unit", "Control Panel Utility", "Computer Personal Unit"],
        "answer": "Central Processing Unit",
    },
    {
        "question": "Which of the following is NOT an input device?",
        "options": ["Keyboard", "Mouse", "Monitor"],
        "answer": "Monitor",
    },
    {
        "question": "What is the function of a web browser?",
        "options": ["To store files", "To access websites", "To create documents"],
        "answer": "To access websites",
    },
    {
        "question": "What does 'URL' stand for?",
        "options": ["Uniform Resource Locator", "Unique Reference Link", "Universal Resource Language"],
        "answer": "Uniform Resource Locator",
    },
    {
        "question": "What is a strong password?",
        "options": ["mypassword", "123456", "A$3fT#89"],
        "answer": "A$3fT#89",
    },
]
for i in range(6, 46):
    level1_questions.append({
        "question": f"What is the purpose of digital tool {i}?",
        "options": [f"Option A{i}", f"Option B{i}", f"Correct Answer {i}"],
        "answer": f"Correct Answer {i}",
    })

# -----------------------------
# Level 2
# -----------------------------
level2_questions = [
    {
        "question": "What is HTML?",
        "options": ["Programming language", "Markup language", "Operating system"],
        "answer": "Markup language",
    },
    {
        "question": "Which of these is a CSS property?",
        "options": ["font-size", "for-loop", "if-statement"],
        "answer": "font-size",
    },
    {
        "question": "What does HTTP stand for?",
        "options": ["HyperText Transfer Protocol", "HighText Transmission Process", "Hyperlink Text Transfer"],
        "answer": "HyperText Transfer Protocol",
    },
]
for i in range(4, 46):
    level2_questions.append({
        "question": f"Level 2 question {i}",
        "options": [f"Option A{i}", f"Option B{i}", f"Correct Answer {i}"],
        "answer": f"Correct Answer {i}",
    })

# -----------------------------
# Level 3
# -----------------------------
level3_questions = [
    {
        "question": "What is recursion?",
        "options": ["A function calling itself", "A database query", "A CSS property"],
        "answer": "A function calling itself",
    },
    {
        "question": "Which data structure uses FIFO?",
        "options": ["Queue", "Stack", "Tree"],
        "answer": "Queue",
    },
    {
        "question": "What is a REST API?",
        "options": ["Protocol", "Style of web API", "Database"],
        "answer": "Style of web API",
    },
]
for i in range(4, 46):
    level3_questions.append({
        "question": f"Level 3 question {i}",
        "options": [f"Option A{i}", f"Option B{i}", f"Correct Answer {i}"],
        "answer": f"Correct Answer {i}",
    })
