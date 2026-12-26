# សំណួរអនុវត្ត៖ ពិន្ទុមួយសម្រាប់ចម្លើយត្រឹមត្រូវនីមួយៗ
questions = []
questions.append(
    (
        "1. Check Python version on Windows?\n  a) python --version\n  b) python install",
        "a",
    )
)
questions.append(("2. Which is the IDLE interactive prompt?\n  a) ###\n  b) >>>", "b"))
questions.append(
    ("3. What extension does a Python script use?\n  a) .py\n  b) .txt", "a")
)
questions.append(
    ("4. Which key runs a script in IDLE on Windows?\n  a) F2\n  b) F5", "b")
)
questions.append(
    (
        "5. In VS Code, how do you choose Python?\n  a) Python: Select Interpreter\n  b) Change the theme",
        "a",
    )
)
score = 0
print("Python setup quiz - enter a or b")
for question, answer in questions:
    print("\n" + question)
    choice = input("Your answer: ").strip().lower()
    correct = choice == answer
    score += int(correct)
    print("Correct!" if correct else "Incorrect. Answer: " + answer)
print(f"\nScore: {score}/{len(questions)}")
