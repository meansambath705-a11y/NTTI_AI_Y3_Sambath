# ============================================
# Task 05: Conditional Statements
# Objective: Evaluate student examination results
# ============================================

score = float(input("Enter student score: "))

# TODO 1: Check whether score is between 0 and 100
if score < 0 or score > 100:
    print("Invalid Score")
else:
    # TODO 2: If score >= 50, display "Pass"
    if score >= 50:
        print("Result: Pass")
    # TODO 3: If score < 50, display "Fail"
    else:
        print("Result: Fail")

# Expected Output:
# Enter student score: 75
# Result: Pass