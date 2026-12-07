#Trivia game by Daniel Rodriguez


def categories(game_data):
    print("\n=== Choose a Category ===")
    for key, info in game_data.items():
        print(f"{key}. {info['name']}")

#this is just the category section, just either choose one of the available ones or retype a number

    while True:
        choice = input("\nEnter the number of your choice: ").strip()
        if choice in game_data:
            selected = game_data[choice]["name"]
            print(f"\nYou chose: {selected}!")
            return choice  
        print("Invalid choice. Please re-enter a correct number.")


#SO first the categories are stored inside a dictionary which has a dictionary containing the questions inside of those and another dictionary which has the trivia data


def questions():
    trivia_data = {
        "1": {
    "name": "Animals",
    "questions": [
        {"q": "What is the fastest land animal?", "options": ["Lion", "Cheetah", "Horse", "Greyhound"], "answer": 1},
        {"q": "How many legs does a spider have?", "options": ["6", "8", "10", "12"], "answer": 1},
        {"q": "What is a group of lions called?", "options": ["Pack", "Herd", "Pride", "Flock"], "answer": 2},
        {"q": "Which of these birds cannot fly?", "options": ["Penguin", "Eagle", "Sparrow", "Parrot"], "answer": 0},
        {"q": "What is the largest land animal in the world?", "options": ["Giraffe", "Rhino", "Hippo", "African Elephant"], "answer": 3},
        {"q": "Which animal is known for changing its color to blend in?", "options": ["Chameleon", "Gecko", "Iguana", "Komodo Dragon"], "answer": 0},
        {"q": "How many hearts does an octopus have?", "options": ["1", "2", "3", "4"], "answer": 2},
        {"q": "What is a young sheep called?", "options": ["Calf", "Lamb", "Foal", "Cub"], "answer": 1},
        {"q": "Which of these animals is a mammal?", "options": ["Shark", "Frog", "Dolphin", "Snake"], "answer": 2},
        {"q": "What is the largest species of shark?", "options": ["Great White Shark", "Hammerhead Shark", "Whale Shark", "Tiger Shark"], "answer": 2},
        {"q": "What do pandas primarily eat?", "options": ["Bamboo", "Fish", "Berries", "Meat"], "answer": 0},
        {"q": "Which animal is known as the 'King of the Jungle'?", "options": ["Tiger", "Gorilla", "Lion", "Elephant"], "answer": 2},
        {"q": "Which bird is known for mimicking human speech?", "options": ["Owl", "Parrot", "Duck", "Swan"], "answer": 1}
    ]
},
                "2": {
            "name": "Geography",
            "questions": [
                {"q": "What is the capital of Japan?", "options": ["Osaka", "Kyoto", "Tokyo", "Seoul"], "answer": 2},
                {"q": "Which continent is the Sahara Desert on?", "options": ["Asia", "Africa", "Australia", "South America"], "answer": 1},
                {"q": "What is the longest river in the world?", "options": ["Amazon", "Nile", "Mississippi", "Yangtze"], "answer": 1},
                {"q": "Which country has the largest population in the world?", "options": ["USA", "China", "India", "Russia"], "answer": 2},
                {"q": "What is the smallest country in the world by land area?", "options": ["Monaco", "Vatican City", "San Marino", "Liechtenstein"], "answer": 1},
                {"q": "Mount Everest is located on the border of Nepal and which other country?", "options": ["India", "Bhutan", "China", "Pakistan"], "answer": 2},
                {"q": "Which ocean is the largest and deepest?", "options": ["Atlantic Ocean", "Indian Ocean", "Arctic Ocean", "Pacific Ocean"], "answer": 3},
                {"q": "What is the capital of Australia?", "options": ["Sydney", "Melbourne", "Canberra", "Perth"], "answer": 2},
                {"q": "Which country is known as the Land of the Rising Sun?", "options": ["Japan", "Thailand", "South Korea", "Vietnam"], "answer": 0},
                {"q": "What is the largest desert in the world?", "options": ["Sahara Desert", "Gobi Desert", "Antarctic Desert", "Mojave Desert"], "answer": 2}
            ]
        },
                "3": {
            "name": "Movies",
            "questions": [
                {"q": "Who directed Jurassic Park?", "options": ["James Cameron", "Steven Spielberg", "Ridley Scott", "George Lucas"], "answer": 1},
                {"q": "Which movie features the line 'I'll be back'?", "options": ["Rocky", "The Terminator", "Die Hard", "Predator"], "answer": 1},
                {"q": "What year was the first Toy Story released?", "options": ["1993", "1995", "1997", "1999"], "answer": 1},
                {"q": "Which movie won the first Academy Award for Best Picture?", "options": ["Gone with the Wind", "Wings", "Casablanca", "Citizen Kane"], "answer": 1},
                {"q": "Who played the role of Iron Man in the Marvel Cinematic Universe?", "options": ["Chris Evans", "Chris Hemsworth", "Robert Downey Jr.", "Mark Ruffalo"], "answer": 2},
                {"q": "What is the highest-grossing film of all time?", "options": ["Titanic", "Avatar", "Avengers: Endgame", "Star Wars: The Force Awakens"], "answer": 1},
                {"q": "In 'The Wizard of Oz', what color are Dorothy's shoes?", "options": ["Silver", "Red", "Blue", "Yellow"], "answer": 1},
                {"q": "Who directed the movie 'Jaws'?", "options": ["Alfred Hitchcock", "Martin Scorsese", "Steven Spielberg", "Francis Ford Coppola"], "answer": 2},
                {"q": "Which actor voices Woody in the Toy Story franchise?", "options": ["Tim Allen", "Tom Hanks", "Robin Williams", "Billy Crystal"], "answer": 1},
                {"q": "What is the name of the fictional African country in Black Panther?", "options": ["Zamunda", "Genovia", "Wakanda", "Latveria"], "answer": 2}
            ]
        },
               "4": {
            "name": "Video Games",
            "questions": [
                {"q": "In Minecraft, what material do you need to mine diamond ore?", "options": ["Iron Pickaxe", "Stone Pickaxe", "Golden Pickaxe", "Wooden Pickaxe"], "answer": 0},
                {"q": "What is the best-selling video game of all time?", "options": ["Tetris", "Minecraft", "Grand Theft Auto V", "Wii Sports"], "answer": 1},
                {"q": "Which company created the Mario franchise?", "options": ["Sega", "Sony", "Nintendo", "Microsoft"], "answer": 2},
                {"q": "What is the name of the main character in The Legend of Zelda series?", "options": ["Zelda", "Link", "Ganon", "Navi"], "answer": 1},
                {"q": "In the game Among Us, what color is the character on the cover art?", "options": ["Red", "Blue", "Green", "Yellow"], "answer": 0},
                {"q": "Which video game features a battle royale on an island called 'Fortnite'?", "options": ["Apex Legends", "PUBG", "Fortnite", "Warzone"], "answer": 2},
                {"q": "What is the highest-selling video game console of all time?", "options": ["Nintendo Switch", "PlayStation 2", "Xbox 360", "Nintendo DS"], "answer": 1},
                {"q": "Who is the main protagonist in the God of War series?", "options": ["Kratos", "Atreus", "Ares", "Zeus"], "answer": 0},
                {"q": "In Pac-Man, what do the ghosts turn into when you eat a power pellet?", "options": ["Fruit", "Blue ghosts", "They disappear", "They turn into Pac-Man"], "answer": 1},
                {"q": "What is the best-selling video game franchise of all time?", "options": ["Call of Duty", "Pokemon", "Mario", "Grand Theft Auto"], "answer": 2}
            ]
        },
               "5": {
            "name": "Ancient History",
            "questions": [
                {"q": "Which ancient civilization built the pyramids at Giza?", "options": ["Romans", "Greeks", "Egyptians", "Mesopotamians"], "answer": 2},
                {"q": "Who was the first emperor of Rome?", "options": ["Julius Caesar", "Augustus", "Nero", "Constantine"], "answer": 1},
                {"q": "The Trojan War is featured in which epic poem?", "options": ["The Odyssey", "The Aeneid", "The Iliad", "The Argonautica"], "answer": 2},
                {"q": "Which ancient city was destroyed by Mount Vesuvius in 79 AD?", "options": ["Rome", "Athens", "Pompeii", "Carthage"], "answer": 2},
                {"q": "Who was the ancient Greek god of the sea?", "options": ["Zeus", "Poseidon", "Hades", "Apollo"], "answer": 1},
                {"q": "What was the famous ancient wonder located in Alexandria, Egypt?", "options": ["The Hanging Gardens", "The Lighthouse (Pharos)", "The Colossus", "The Mausoleum"], "answer": 1},
                {"q": "Which civilization developed the first known writing system, cuneiform?", "options": ["Egyptians", "Sumerians", "Greeks", "Mayans"], "answer": 1},
                {"q": "Who was the famous queen of ancient Egypt who allied with Julius Caesar?", "options": ["Nefertiti", "Cleopatra", "Hatshepsut", "Ankhesenamun"], "answer": 1},
                {"q": "In ancient Greece, what was the city-state known for its harsh military training called?", "options": ["Athens", "Thebes", "Sparta", "Corinth"], "answer": 2},
                {"q": "Which Roman emperor famously built a wall across northern Britain?", "options": ["Hadrian", "Nero", "Trajan", "Marcus Aurelius"], "answer": 0}
            ]
        }
    }
    return trivia_data 


#This is what allows the game to happen and connects all the other stuff together to make the game work
#the enumerate function turns the questions into numbers so that it will print out question 1 questions 2 etc
#   https://youtu.be/u5V8j66lYcI - this is the link to the vid i had to watch to learn this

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

#this is just the print it shoots out depending on wht was chosen

if __name__ == "__main__":
    print("Welcome to Trivia Night!")
    game_data = questions()
    
   
    while True:
        chosen_category = categories(game_data) 
        play_game(chosen_category, game_data)
        
        if input("\nPlay again? (y/n): ").strip().lower() != "y":
                   print("Thanks for playing!")
                   break

