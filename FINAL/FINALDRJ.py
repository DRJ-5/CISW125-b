def categories(game_data):
    cats = {
        "1":"Animals",
        "2":"Geography",
        "3":"Movies",
        "4":"Video Games",
        "5":"Ancient History",
}

    print("\n=== Choose a Category ===")
    for key, name in cats.items():
        print(f"{key}. {name}")

    while True:
        choice = input("\nEnter the number of your choice ")

        if choice in cats:
            selected= cats[choice]
            print(f"\nYou chose: {selected}!")
            return selected
        print("Invalid choice. Please re enter a correct number")



def questions():
    trivia_data = {
        "1": {
            "name": "Animals",
            "questions": [
                {"q": "What is the fastest land animal?", "options": ["Lion", "Cheetah", "Horse", "Greyhound"], "answer": 1},
                {"q": "How many legs does a spider have?", "options": ["6", "8", "10", "12"], "answer": 1},
                {"q": "What is a group of lions called?", "options": ["Pack", "Herd", "Pride", "Flock"], "answer": 2}
            ]
        },
        "2": {
            "name": "Geography",
            "questions": [
                {"q": "What is the capital of Japan?", "options": ["Osaka", "Kyoto", "Tokyo", "Seoul"], "answer": 2},
                {"q": "Which continent is the Sahara Desert on?", "options": ["Asia", "Africa", "Australia", "South America"], "answer": 1},
                {"q": "What is the longest river in the world?", "options": ["Amazon", "Nile", "Mississippi", "Yangtze"], "answer": 1}
            ]
        },
        "3": {
            "name": "Movies",
            "questions": [
                {"q": "Who directed Jurassic Park?", "options": ["James Cameron", "Steven Spielberg", "Ridley Scott", "George Lucas"], "answer": 1},
                {"q": "Which movie features the line 'I'll be back'?", "options": ["Rocky", "The Terminator", "Die Hard", "Predator"], "answer": 1},
                {"q": "What year was the first Toy Story released?", "options": ["1993", "1995", "1997", "1999"], "answer": 1}
            ]
        },
        "4": {
            "name": "Video Games",
            "questions": [
                {"q": "In Minecraft, what material do you need to mine diamond ore?", "options": ["Iron Pickaxe", "Stone Pickaxe", "Golden Pickaxe", "Wooden Pickaxe"], "answer": 0},
                {"q": "What is the best-selling video game of all time?", "options": ["Tetris", "Minecraft", "Grand Theft Auto V", "Wii Sports"], "answer": 1},
                {"q": "Which company created the Mario franchise?", "options": ["Sega", "Sony", "Nintendo", "Microsoft"], "answer": 2}
            ]
        },
        "5": {
            "name": "Ancient History",
            "questions": [
                {"q": "Which ancient civilization built the pyramids at Giza?", "options": ["Romans", "Greeks", "Egyptians", "Mesopotamians"], "answer": 2},
                {"q": "Who was the first emperor of Rome?", "options": ["Julius Caesar", "Augustus", "Nero", "Constantine"], "answer": 1},
                {"q": "The Trojan War is featured in which epic poem?", "options": ["The Odyssey", "The Aeneid", "The Iliad", "The Argonautica"], "answer": 2}
            ]
        }
    }
    return trivia_data





def play_game(category_key, trivia_data):
    questions = trivia_data[category_key]["questions"]
    score = 0

    print(f"\n--- Starting {trivia_data[category_key]['name']} Trivia ---")
    
    for i, q_data in enumerate(questions, start=1):
        print(f"\nQuestion {i}: {q_data['q']}")
        
        for opt_index, option in enumerate(q_data["options"], start=1):
            print(f"  {opt_index}. {option}")
            
        while True:
            guess = input("Your answer (1-4): ").strip()
            if guess.isdigit() and 1 <= int(guess) <= 4:
                break
            print("Please enter a number between 1 and 4.")
            
        if int(guess) - 1 == q_data["answer"]:
            print("Correct!")
            score += 1
        else:
            correct_answer = q_data["options"][q_data["answer"]]
            print(f"Wrong! The correct answer was: {correct_answer}")
            
    print(f"\nGame Over! You scored {score} out of {len(questions)}")

if __name__ == "__main__":
    print("Welcome to Trivia Night!")
    game_data = questions()

    chosen_category = categories(game_data) 

    play_game(chosen_category, game_data)

