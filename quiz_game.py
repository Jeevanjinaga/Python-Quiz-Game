"""
Simple Quiz Game
A command-line quiz application with dynamically generated questions
"""

import random

def generate_random_questions(num_questions=10):
    """
    Generate random math and logic questions dynamically.
    
    Args:
        num_questions: Number of questions to generate (default: 10)
    
    Returns:
        List of randomly generated questions
    """
    questions = []
    
    # Generate arithmetic questions
    for _ in range(num_questions // 2):
        num1 = random.randint(10, 100)
        num2 = random.randint(1, 20)
        
        # Randomly pick operation
        operation = random.choice(['+', '-', '*'])
        
        if operation == '+':
            answer = num1 + num2
        elif operation == '-':
            answer = num1 - num2
        else:  # multiplication
            answer = num1 * num2
        
        # Create wrong answers
        wrong_answers = set()
        while len(wrong_answers) < 3:
            wrong_answer = answer + random.randint(-50, 50)
            if wrong_answer != answer and wrong_answer > 0:
                wrong_answers.add(wrong_answer)
        
        # Create options
        all_options = list(wrong_answers) + [answer]
        random.shuffle(all_options)
        
        # Map to A, B, C, D
        correct_letter = chr(65 + all_options.index(answer))  # 65 is ASCII for 'A'
        options = [f"{chr(65 + i)}) {opt}" for i, opt in enumerate(all_options)]
        
        questions.append({
            "question": f"What is {num1} {operation} {num2}?",
            "options": options,
            "correct": correct_letter
        })
    
    # Generate comparison/logic questions
    for _ in range(num_questions - len(questions)):
        num1 = random.randint(5, 100)
        num2 = random.randint(5, 100)
        
        comparisons = ['<', '>', '=']
        correct_comparison = random.choice(comparisons)
        
        if correct_comparison == '<':
            question = f"Is {num1} less than {num2}?"
            answer_is_yes = num1 < num2
        elif correct_comparison == '>':
            question = f"Is {num1} greater than {num2}?"
            answer_is_yes = num1 > num2
        else:  # equality
            question = f"Is {num1} equal to {num2}?"
            answer_is_yes = num1 == num2
        
        # Create options
        correct_answer = "Yes" if answer_is_yes else "No"
        options = ["A) Yes", "B) No"]
        
        if correct_answer == "No":
            correct_letter = "B"
        else:
            correct_letter = "A"
        
        questions.append({
            "question": question,
            "options": options,
            "correct": correct_letter
        })
    
    return questions[:num_questions]


def display_welcome():
    """Display welcome message and game instructions."""
    print("\n" + "=" * 50)
    print("         WELCOME TO THE QUIZ GAME!")
    print("=" * 50)
    print("\nInstructions:")
    print("- Answer 10 multiple-choice questions")
    print("- Each question has 4 options (A, B, C, D)")
    print("- Enter the letter of your answer")
    print("- Your score will be calculated at the end")
    print("=" * 50 + "\n")


def get_player_name():
    """Get the player's name."""
    name = input("Please enter your name: ").strip()
    if not name:
        name = "Player"
    return name


def ask_question(question_num, question_data):
    """
    Ask a single question and get the player's answer.
    Returns True if the answer is correct, False otherwise.
    """
    print(f"\nQuestion {question_num}: {question_data['question']}")
    for option in question_data['options']:
        print(f"  {option}")
    
    while True:
        user_answer = input("Your answer (A/B/C/D): ").strip().upper()
        if user_answer in ['A', 'B', 'C', 'D']:
            break
        print("Invalid input! Please enter A, B, C, or D.")
    
    is_correct = user_answer == question_data['correct']
    
    if is_correct:
        print("✓ Correct!")
    else:
        print(f"✗ Wrong! The correct answer is {question_data['correct']}")
    
    return is_correct


def display_results(player_name, score, total_questions):
    """Display final results and score."""
    percentage = (score / total_questions) * 100
    
    print("\n" + "=" * 50)
    print(f"          QUIZ COMPLETED!")
    print("=" * 50)
    print(f"Player: {player_name}")
    print(f"Score: {score}/{total_questions}")
    print(f"Percentage: {percentage:.1f}%")
    
    # Display performance feedback
    if percentage == 100:
        print("Rating: Perfect! Outstanding! 🌟")
    elif percentage >= 80:
        print("Rating: Excellent! Well done! 👏")
    elif percentage >= 60:
        print("Rating: Good job! Keep practicing! 📚")
    elif percentage >= 40:
        print("Rating: Not bad! Study more! 💪")
    else:
        print("Rating: Keep trying! You'll improve! 🚀")
    
    print("=" * 50 + "\n")


def play_again():
    """Ask if the player wants to play again."""
    while True:
        choice = input("Do you want to play again? (Yes/No): ").strip().lower()
        if choice in ['yes', 'y']:
            return True
        elif choice in ['no', 'n']:
            return False
        else:
            print("Invalid input! Please enter Yes or No.")


def main():
    """Main game loop."""
    while True:
        display_welcome()
        player_name = get_player_name()
        questions = generate_random_questions(num_questions=10)
        
        score = 0
        total_questions = len(questions)
        
        # Ask all questions
        for i, question_data in enumerate(questions, 1):
            if ask_question(i, question_data):
                score += 1
        
        # Display results
        display_results(player_name, score, total_questions)
        
        # Ask if player wants to play again
        if not play_again():
            print("Thanks for playing! Goodbye!")
            break


if __name__ == "__main__":
    main()
