# 🚀 Space Explorer: The Lost Planet

A text-based adventure game featuring Star Trek trivia.

## 📖 Game Overview

You've crash-landed on an unknown planet with **Spark**, an AI companion from the USS Discovery. Spark's systems are failing, and you need to help restore its memory banks by answering Star Trek trivia questions correctly. Your knowledge will determine whether you make it back home!

## ✨ Features

- **Interactive Story**: Engaging narrative with an AI companion
- **Multiple Categories**: Choose from three Star Trek trivia categories
  - Starfleet History & Exploration
  - Alien Species & First Contact
  - Starship Technology & Engineering
- **Smart Validation**: Name validation using regular expressions
- **Second Chances**: Get two attempts for each trivia question
- **Helpful Hints**: Receive hints when you answer incorrectly
- **Game Tracking**: All decisions and outcomes are saved to JSON files
- **Replay Feature**: Play multiple times to improve your score
- **Outcomes**: Four different endings based on your performance

## 🎮 How to Play

### Installation

Make sure you have Python 3.x installed on your system.

### Running the Game

```bash
python cs113_assignment_1_wordgame.py
```

### Gameplay Instructions

1. **Enter Your Name**: Provide a valid name (2-20 characters, letters, numbers, spaces, or underscores)
2. **Choose Your Category**: Select from three Star Trek trivia categories
3. **Confirm Your Choice**: Verify you're ready to proceed or change categories
4. **Answer Questions**: Answer 3 trivia questions from your chosen category
   - You get 2 attempts per question
   - Hints are provided if you answer incorrectly on the first try
5. **View Results**: See your score and outcome
6. **Review Journey**: Check all your decisions throughout the game
7. **Play Again**: Optionally start a new adventure

## 🏆 Scoring System

- **3/3 Correct** 🎉: Perfect Score - Full memory restoration! Optimal path home!
- **2/3 Correct** 😊: Great Job - 75% restoration. Safe navigation home!
- **1/3 Correct** 😟: Acceptable - 40% restoration. Unstable but survivable.
- **0/3 Correct** 💀: Critical Failure - Lost in space...

## 💾 Game Data

Each game session is automatically saved as a JSON file with:

- Player name
- Timestamp
- All decisions made
- Score
- Outcome message

Files are saved with the format: `game_data_YYYYMMDD_HHMMSS.json`

## 🛠️ Technical Details

### Python Concepts Used

- **Regular Expressions**: For name validation
- **JSON**: For saving game data
- **Datetime**: For timestamping game sessions
- **Functions**: Modular code organization
- **Global Variables**: Player name management
- **Dictionaries**: Question data and outcomes storage
- **Lists**: Tracking player decisions
- **Loops**: `for` and `while` loops for game flow
- **Conditional Logic**: Multiple `if/elif/else` statements
- **File I/O**: Writing JSON data to files

### Code Structure

```
- display_title()            # Show welcome screen
- validate_name()            # Validate player name
- select_category()          # Choose trivia category
- confidence_check()         # Confirm category selection
- get_trivia_questions()     # Retrieve questions by category
- ask_trivia_questions()     # Quiz gameplay logic
- get_outcome_message()      # Determine final outcome
- save_game_data()           # Save to JSON file
- main()                     # Main game loop
```

## 📝 Sample Questions

Each category contains 3 unique questions:

**Starfleet History**: Captains, ships, and missions  
**Alien Species**: Races, cultures, and the Prime Directive  
**Starship Technology**: Warp drives, transporters, and phasers

## 🎯 Assignment Requirements

This project demonstrates proficiency in:

- ✅ Functions and modular programming
- ✅ Regular expressions for input validation
- ✅ Data structures (lists, dictionaries)
- ✅ Control flow (loops and conditionals)
- ✅ File operations and JSON handling
- ✅ User input validation
- ✅ Error handling
- ✅ Code documentation

## 🖖 Credits

Created for CS113 - Introduction to Python Programming  
Theme inspired by Star Trek franchise

## 📄 License

Educational project for CS113 coursework.

---

**Live long and prosper!** 🖖
