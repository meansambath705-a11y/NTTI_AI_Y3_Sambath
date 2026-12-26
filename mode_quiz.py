# កម្រងសំណួរអំពី Interpreter Mode និង Script Mode
# ជ្រើសរើស a ឬ b; ចម្លើយត្រឹមត្រូវមួយទទួលបានមួយពិន្ទុ។
questions = []
questions.append(
    (
        "1. Where can you try 5 + 10 immediately?\n  a) IDLE >>> prompt\n  b) A .txt file",
        "a",
    )
)
questions.append(("2. What does print('Hello') display?\n  a) Hello\n  b) print", "a"))
questions.append(
    (
        "3. Which mode saves instructions in a .py file?\n  a) Interpreter mode\n  b) Script mode",
        "b",
    )
)
questions.append(("4. What is the result of 5 + 10?\n  a) 15\n  b) 510", "a"))
questions.append(
    (
        "5. What runs an open script in IDLE on Windows?\n  a) F5 / Run Module\n  b) F2",
        "a",
    )
)

score = 0
print("IDLE modes practice quiz (a/b)")
for question, answer in questions:
    print("\n" + question)
    choice = input("Your answer: ").strip().lower()
    while choice not in ("a", "b"):
        choice = input("Please enter a or b: ").strip().lower()
    if choice == answer:
        score += 1
        print("Correct!")
    else:
        print("Not quite. Answer:", answer)
print(f"\nScore: {score}/{len(questions)}")
