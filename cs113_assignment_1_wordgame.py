"""
Text-Based Adventure Game - Space Explorer with Spark
"""

import re
import json
from datetime import datetime

# Global variable for player name with default value
player_name = "Explorer"


# Display the welcome message and game instructions
def display_title():
    print(  "\n" + "🚀" * 6 + " SPACE EXPLORER: THE LOST PLANET " + "🚀" * 6)
    print("""
    ✨ Hello! I'm Spark 🖖, an AI companion from the starship, the USS Discovery.
    We've crash-landed on an unknown planet, and my systems are failing.

    ✨ I need YOUR help to find our way back home!
    To navigate this world, you'll need to prove your knowledge of space exploration.
    Answer these questions correctly, and we'll progress toward home!

    ✨ Instructions:
    - Read the story carefully
    - Answer Star Trek trivia to unlock paths
    - Make choices by entering the number of your decision
    - Your choices will determine our fate!
    - Let's boldly go where no one has gone before!
    """)
    print(  "🚀" * 29)

# Validate player name using regular expression.
def validate_name(name):
    # Name must be 2-20 characters and contain only letters, numbers, spaces, or underscores.
    pattern = r'^[a-zA-Z0-9_ ]{2,20}$'
    return bool(re.match(pattern, name))

# Let user select their trivia expertise category.
def select_category(decisions_list):
    global player_name
    
    print(  "\n" + "=" * 60)
    print(  "LEVEL 1: MAINFRAME MEMORY RESTORATION")
    print(  "=" * 60)
    print(f"""
    ✨ SPARK: {player_name}, critical system failure detected! The crash has severely
    damaged my mainframe memory banks. To repair the lost memory sectors,
    I need to verify data integrity by testing sample knowledge patterns.
    Please select your area of expertise. I'll use your knowledge to
    help restore my corrupted memory files.

    Choose your expertise category:

    1. Starfleet History & Exploration
    (Questions about Star Trek captains, ships, and famous missions)

    2. Alien Species & First Contact
    (Questions about alien races, cultures, and the Prime Directive)

    3. Starship Technology & Engineering
    (Questions about warp drive, transporters, and ship systems)
    """)
    
    while True:
        choice = input("\n✨ SPARK: 'Which category can you help me with?' (1/2/3): ").strip()
        
        if choice == "1":
            decisions_list.append("Selected Category: Starfleet History & Exploration")
            return 1
        elif choice == "2":
            decisions_list.append("Selected Category: Alien Species & First Contact")
            return 2
        elif choice == "3":
            decisions_list.append("Selected Category: Starship Technology & Engineering")
            return 3
        else:
            print("✨ SPARK: 'Invalid input! Please enter 1, 2, or 3.'")

# Confirm user is ready with selected category.
def confidence_check(category, decisions_list):
    print("\n" + "=" * 60)
    print("LEVEL 2: VERIFICATION PROTOCOL")
    print("=" * 60)
    
    # Category-specific messages
    if category == 1:
        print("""
        ✨ SPARK: Excellent choice! Starfleet History & Exploration is
        crucial for navigation protocols. I will need you to answer
        3 verification questions about Star Trek captains, ships, and missions.
        Your correct answers will help restore my navigation database.
        """)
    elif category == 2:
        print("""
        ✨ SPARK: Great! Alien Species & First Contact knowledge will help
        restore my diplomatic protocols. I will need you to answer
        3 verification questions about alien races and first contact procedures.
        Your answers will repair my cultural database.
        """)
    elif category == 3:
        print("""
        ✨ SPARK: Perfect! Starship Technology & Engineering expertise will
        help repair my technical systems. I will need you to answer
        3 verification questions about warp drives, transporters, and ship systems.
        Your knowledge will restore my engineering subroutines.
        """)
    
    print("""
        ✨ SPARK: Are you confident and ready to proceed with this category?

        1. Yes - I'm ready! Let's begin the verification!
        2. No - Let me choose a different category
        """)
    
    while True:
        choice = input("\nYour choice (1/2): ").strip()
        
        if choice == "1":
            decisions_list.append("Confirmed readiness for selected category")
            print("\n✨ SPARK: 'Initiating memory verification sequence...'")
            return True
        elif choice == "2":
            decisions_list.append("Chose to select a different category")
            print("\n✨ SPARK: 'Understood! Let's find a category you're more comfortable with.'")
            return False
        else:
            print(f"✨ SPARK: '{player_name}, Please enter 1 for Yes or 2 for No.'")

# Get trivia questions based on selected category.
def get_trivia_questions(category):
    # Category 1: Starfleet History & Exploration
    history_questions = [
        {
            'question': "Who was the captain of the original USS Enterprise (NCC-1701)?",
            'options': ["Jean-Luc Picard", "James T. Kirk", "Benjamin Sisko", "Kathryn Janeway"],
            'correct': 2,
            'hint': "He's known for dramatic pauses and... fighting... aliens!"
        },
        {
            'question': "What is the famous Star Trek mission statement?",
            'options': [
                "To infinity and beyond",
                "To explore strange new worlds and seek out new life",
                "May the Force be with you",
                "In space, no one can hear you scream"
            ],
            'correct': 2,
            'hint': "It's about exploring strange new worlds!"
        },
        {
            'question': "What is the name of Spock's home planet?",
            'options': ["Romulus", "Qo'noS", "Vulcan", "Bajor"],
            'correct': 3,
            'hint': "It's a planet known for logic and raised eyebrows!"
        }
    ]
    
    # Category 2: Alien Species & First Contact
    alien_questions = [
        {
            'question': "What is the Prime Directive in Star Trek?",
            'options': [
                "Always fire phasers first",
                "Never interfere with developing civilizations",
                "Collect all alien artifacts",
                "Establish trade routes everywhere"
            ],
            'correct': 2,
            'hint': "It's about non-interference with less advanced species!"
        },
        {
            'question': "Which alien species is known for the Vulcan salute and 'Live long and prosper'?",
            'options': ["Klingons", "Romulans", "Vulcans", "Andorians"],
            'correct': 3,
            'hint': "They're logical and have pointed ears!"
        },
        {
            'question': "Which warrior species values honor above all and drinks bloodwine?",
            'options': ["Vulcans", "Ferengi", "Klingons", "Borg"],
            'correct': 3,
            'hint': "Today is a good day to die! - Their famous battle cry!"
        }
    ]
    
    # Category 3: Starship Technology & Engineering
    tech_questions = [
        {
            'question': "What propulsion system allows Star Trek ships to travel faster than light?",
            'options': ["Hyperdrive", "Warp Drive", "Ion Drive", "Time Turner"],
            'correct': 2,
            'hint': "It warps space-time around the ship!"
        },
        {
            'question': "What device allows crew members to be transported instantly?",
            'options': ["Portal Gun", "Transporter", "Teleporter Pad", "Wormhole Generator"],
            'correct': 2,
            'hint': "Beam me up, Scotty! - though he never actually said that!"
        },
        {
            'question': "What is the name of the handheld weapon used by Starfleet?",
            'options': ["Lightsaber", "Phaser", "Blaster", "Plasma Rifle"],
            'correct': 2,
            'hint': "It can be set to stun or kill!"
        }
    ]
    
    if category == 1:
        return history_questions
    elif category == 2:
        return alien_questions
    else:
        return tech_questions

# Ask trivia questions and track score.
def ask_trivia_questions(category, decisions_list):
    print("\n" + "=" * 60)
    print("LEVEL 3: MEMORY VERIFICATION IN PROGRESS")
    print("=" * 60)
    print("""
    ✨ SPARK: Beginning data verification. Answer carefully - each
    correct answer repairs critical memory sectors!
    """)
    
    questions = get_trivia_questions(category)
    correct_count = 0
    
    # Ask each question using a for loop
    for i, question_data in enumerate(questions, 1):
        print("\n" + "-" * 60)
        print(f"VERIFICATION QUESTION {i} OF 3")
        print("-" * 60)
        print(f"\n{question_data['question']}\n")
        
        # Display options
        for j, option in enumerate(question_data['options'], 1):
            print(f"{j}. {option}")
        
        # Give player 2 attempts
        attempts = 2
        question_answered = False
        
        while attempts > 0 and not question_answered:
            answer = input(f"\nYour answer (1-{len(question_data['options'])}): ").strip()
            
            if answer == str(question_data['correct']):
                print("\n✨ SPARK: '✅ CORRECT! Memory sector restored!'")
                decisions_list.append(f"Q{i}: Correct - {question_data['options'][question_data['correct']-1]}")
                correct_count += 1
                question_answered = True
            else:
                attempts -= 1
                if attempts > 0:
                    print(f"\n✨ SPARK: '❌ Not quite! {question_data['hint']} Try again!'")
                else:
                    print(f"\n✨ SPARK: '❌ Incorrect. The answer was: {question_data['options'][question_data['correct']-1]}'")
                    decisions_list.append(f"Q{i}: Incorrect")
                    question_answered = True
    
    return correct_count

# Get the final outcome message based on trivia score.
def get_outcome_message(correct_count, outcomes_dict):
    if correct_count == 3:
        return "🎉 perfect", outcomes_dict["perfect"]
    elif correct_count == 2:
        return "😊 good", outcomes_dict["good"] 
    elif correct_count == 1:
        return "😟 survival", outcomes_dict["survival"]
    else:
        return "💀 lost", outcomes_dict["lost"]

# Save the player's game data to a JSON file.
def save_game_data(player_data):
    filename = f"game_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    
    try:
        with open(filename, 'w') as file:
            json.dump(player_data, indent=4, fp=file)
        print(f"\n✅ Game data saved to: {filename}")
    except Exception as e:
        print(f"\n❌ Error saving game data: {e}")

# control the game flow.
def main():
    global player_name
    
    # Dictionary mapping scores to final messages
    outcomes_dict = {
        "perfect": "🖖 SPARK: 'PERFECT SCORE! All 3 correct! Memory restoration at 100%! My navigation systems are fully operational! We found the optimal path home!'",
        "good": "👍 SPARK: 'GREAT JOB! 2 out of 3 correct! Memory restoration at 75%! My systems are mostly restored! We can navigate home safely!'",
        "survival": "👎 SPARK: 'ACCEPTABLE! 1 out of 3 correct. Memory restoration at 40%... My systems are unstable, but we can limp home. That was too close!'",
        "lost": "💀 SPARK: 'CRITICAL FAILURE! 0 correct answers... Insufficient data for memory restoration... My systems are shutting down... We're lost...'"
    }
    
    # Display title
    display_title()
    
    # Loop to allow replay
    play_again = True
    
    while play_again:
        # Get and validate player name
        while True:
            user_input = input("\n✨ SPARK: 'What's your name, explorer?': ").strip()
            
            # validate user input
            if validate_name(user_input):
                player_name = user_input
                print(f"\n✨ SPARK: 'Welcome, {player_name}! Together we'll find our way home!'")
                print("✨ SPARK: 'Let's begin our journey...'")
                break
            else:
                print(f"✨ SPARK: 'Invalid name {user_input}! Must be 2-20 characters (letters, numbers, spaces, or underscores).'")
        
        # Initialize player decisions list
        decisions = []
        
        # Category selection (with loop for retries)
        category_confirmed = False
        category = None
        
        while not category_confirmed:
            category = select_category(decisions)
            category_confirmed = confidence_check(category, decisions)
        
        # Ask trivia questions
        correct_count = ask_trivia_questions(category, decisions)
        
        # Display outcome
        print("\n" + "=" * 60)
        print("MEMORY VERIFICATION COMPLETE")
        print("=" * 60)
        print(f"\n✨ SPARK: 'Analyzing results... You answered {correct_count} out of 3 correctly!'")
        
        outcome_key, outcome_message = get_outcome_message(correct_count, outcomes_dict)
        print(f"\n{outcome_message}\n")
        
        # Display journey recap using a for loop
        print("\n✨ SPARK: 'Let me review our journey together...'")
        print("\nYour Journey:")
        for i, decision in enumerate(decisions, 1):
            print(f"  {i}. {decision}")
        
        # Prepare game data
        game_data = {
            "player_name": player_name,
            "timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            "decisions": decisions,
            "score": f"{correct_count}/3",
            "outcome": outcome_key,
            "outcome_message": outcome_message
        }
        
        # Save game data to JSON file
        save_game_data(game_data)
        
        # Ask if player wants to play again
        print("\n" + "=" * 60)
        replay = input(f"\n✨ SPARK: '{player_name}, would you like to try another adventure?' (yes/no): ").strip().lower()
        
        if replay not in ["yes", "y"]:
            play_again = False
            print(f"""
✨ SPARK: Thank you for exploring with me, {player_name}! 🚀
✨ SPARK: May your future adventures be legendary!
✨ SPARK: Live long and prosper! 🖖
""")


# Run the game
if __name__ == "__main__":
    main()
