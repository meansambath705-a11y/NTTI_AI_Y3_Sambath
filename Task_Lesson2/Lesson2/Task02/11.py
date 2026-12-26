# ============================================
# Task 11: ZeroDivisionError
# Objective: Perform safe division
# ============================================

total_score = 250
number_of_subjects = 0

if number_of_subjects == 0:
    print("Error: Number of subjects cannot be zero.")
else:
    average = total_score / number_of_subjects
    print("Average Score:", average)


# TODO:
# 1. Identify the ZeroDivisionError.
# 2. Explain why division by zero is not allowed.
# 3. Use an if statement to check the divisor.
# 4. Display an appropriate message.