# Quiz Game

A fun and interactive command-line quiz application built with Python. Test your knowledge with dynamically generated questions and get instant feedback on your performance!

## Features

- � **Dynamically Generated Questions** - Questions are randomly generated each time you play, so no two games are the same!
- 📊 **Score Tracking** - Automatic calculation of your score with percentage breakdown
- ⚡ **Instant Feedback** - Immediate feedback after each answer with the correct solution
- ✨ **Performance Ratings** - Get performance feedback from "Perfect" to "Keep trying"
- 🔄 **Replay Option** - Play multiple rounds without restarting the program
- ✅ **Input Validation** - Safe input handling that only accepts valid answers (A, B, C, or D)
- 🎨 **User-Friendly Interface** - Clean, formatted output with visual separators and emojis
- 🧮 **Multiple Question Types** - Math and logic questions with randomized difficulty

## Requirements

- Python 3.x (Python 3.6 or higher)
- No external dependencies required (uses only built-in Python libraries)

## Installation

1. Clone or download the repository
2. Navigate to the project directory:
   ```bash
   cd simple
   ```
3. Ensure you have Python 3.x installed on your system

## Usage

Run the quiz game using Python:

```bash
python quiz_game.py
```

### Game Instructions

1. **Enter Your Name** - Start by entering your name for score tracking
2. **Answer Questions** - For each of the 10 questions:
   - Read the question carefully
   - Choose from 4 options (A, B, C, or D)
   - Type the letter of your answer and press Enter
3. **View Feedback** - Get instant feedback on whether your answer was correct
4. **See Your Results** - View your final score, percentage, and performance rating
5. **Play Again** - Choose to play another round or exit the game

## Sample Output

```
==================================================
         WELCOME TO THE QUIZ GAME!
==================================================

Instructions:
- Answer 10 multiple-choice questions
- Each question has 4 options (A, B, C, D)
- Enter the letter of your answer
- Your score will be calculated at the end
==================================================

Please enter your name: John

Question 1: What is 26 - 8?
  A) 18
  B) 46
  C) 16
  D) 52
Your answer (A/B/C/D): A
✓ Correct!

Question 2: Is 85 greater than 82?
  A) Yes
  B) No
Your answer (A/B/C/D): A
✓ Correct!

...

==================================================
          QUIZ COMPLETED!
==================================================
Player: John
Score: 8/10
Percentage: 80.0%
Rating: Excellent! Well done! 👏
==================================================
```

## Performance Ratings

- **100%** - Perfect! Outstanding! 🌟
- **80-99%** - Excellent! Well done! 👏
- **60-79%** - Good job! Keep practicing! 📚
- **40-59%** - Not bad! Study more! 💪
- **Below 40%** - Keep trying! You'll improve! 🚀

## Question Categories

The quiz automatically generates questions from multiple categories:

### 1. **Arithmetic Questions** 🧮

- Addition, Subtraction, and Multiplication problems
- Random numbers from 5 to 100
- Randomly generated wrong answers for variety
- Example: "What is 26 - 8?"

### 2. **Comparison Questions** 🔢

- Greater than, Less than, and Equals comparisons
- Yes/No format questions
- Logic-based problems
- Example: "Is 85 greater than 82?"

**Note:** Questions are generated randomly each time you play, ensuring no two games are identical!

## File Structure

```
simple/
├── quiz_game.py    # Main quiz game application
└── README.md       # This file
```

## Code Structure

The program is organized into several functions:

- `generate_random_questions()` - Dynamically generates random arithmetic and comparison questions
- `display_welcome()` - Shows welcome message and instructions
- `get_player_name()` - Gets the player's name
- `ask_question()` - Handles asking a single question and validating input
- `display_results()` - Shows final score and performance rating
- `play_again()` - Asks if the player wants to play another round
- `main()` - Main game loop that orchestrates the entire game

## How to Extend

### Add More Question Types

Edit the `generate_random_questions()` function to add new question types. For example:

- Boolean/True-False questions
- Percentage calculation questions
- Geometry questions
- Logic puzzles

Example of adding a new question type:

```python
# Add to generate_random_questions() function
for _ in range(num_questions // 4):
    # Your new question type here
    questions.append({
        "question": "Your question here?",
        "options": ["A) Option 1", "B) Option 2", "C) Option 3", "D) Option 4"],
        "correct": "A"
    })
```

### Adjust Difficulty

Modify the number ranges in the `generate_random_questions()` function:

```python
# Easy: random.randint(1, 20)
# Medium: random.randint(10, 100)  # Current
# Hard: random.randint(100, 1000)
```

### Change Number of Questions

Update the number in the main function:

```python
questions = generate_random_questions(num_questions=20)  # Instead of 10
```

## Future Enhancements

- [ ] Additional question types (Boolean, Geometry, Logic Puzzles)
- [ ] Difficulty levels selection (Easy, Medium, Hard)
- [ ] Question categories selection
- [ ] Leaderboard/High scores with file persistence
- [ ] Time limit per question
- [ ] Hints system
- [ ] GUI version using tkinter or PyQt
- [ ] Database integration for persistent score storage
- [ ] Multiplayer mode
- [ ] Customizable question difficulty

## License

This project is open source and free to use for educational purposes.

## Author

Created as a simple educational Python project for beginners.

## Contributing

Feel free to modify and extend this project! You can:

- Add more questions
- Improve the UI
- Add new features
- Fix any bugs

---

**Enjoy the quiz and happy learning!** 🎉
