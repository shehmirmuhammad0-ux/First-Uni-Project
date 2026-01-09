import random

def generate_question():
    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)
    operator = random.choice(["+", "-", "*"])

    if operator == "+":
        answer = num1 + num2
    elif operator == "-":
        answer = num1 - num2
    else:
        answer = num1 * num2

    question = f"What is {num1} {operator} {num2}?"
    return question, answer

def get_user_answer(question):
    while True:
        try:
            return int(input(question))
        except ValueError:
            print("Please enter a valid number.")

def run_quiz():
    score = 0
    num_questions = 5

    print("Welcome to the Maths Quiz!")
    print(f"Answer the following {num_questions} questions:\n")

    for i in range(1, num_questions + 1):
        question, correct_answer = generate_question()
        user_answer = get_user_answer(f"{i}) {question} ")

        if user_answer == correct_answer:
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! The correct answer is {correct_answer}.\n")

    print(f"Quiz finished! Your final score is {score}/{num_questions}")

def main():
    run_quiz()

if __name__ == "__main__":
    main()
