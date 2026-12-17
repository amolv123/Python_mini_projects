# Simple Quiz Application
questions = [
    {
        "question": "Which language are we learning?",
        "options": ["1. Java", "2. Python", "3. C++", "4. PHP"],
        "answer": "2"
    },
    {
        "question": "Which keyword defines a function in Python?",
        "options": ["1. function", "2. define", "3. def", "4. fun"],
        "answer": "3"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["1. bool", "2. str", "3. list", "4. int"],
        "answer": "1"
    }
]

score = 0
for item in questions:
    print("\\n" + item["question"])
    print("\\n".join(item["options"]))
    answer = input("Your answer (1-4): ").strip()
    if answer == item["answer"]:
        print("Correct!")
        score += 1
    else:
        print("Incorrect.")

print(f"\\nYour score: {score}/{len(questions)}")
