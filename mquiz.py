import random

score = 0
num_questions = 5

print("Welcome to the Maths Quiz!")
print(f"Answer the following {num_questions} questions:\n")

for i in range(1, num_questions + 1):
    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)
    operator = random.choice(["+", "-", "*"])

    if operator == "+":
        correct_answer = num1 + num2
    elif operator == "-":
        correct_answer = num1 - num2
    else:
        correct_answer = num1 * num2

    while True:
        try:
            user_answer = int(input(f"{i}) What is {num1} {operator} {num2}? "))
            break
        except ValueError:
            print("Please enter a valid number.")

    if user_answer == correct_answer:
        print("Correct!\n")
        score += 1
    else:
        print(f"Wrong! The correct answer is {correct_answer}.\n")

print(f"Quiz finished! Your final score is {score}/{num_questions}")
