    # NBA Player Guessing Game
    #### Video Demo:  https://youtu.be/lb2wjaR2uNM
    #### Description:
    Project Overview:

	When deciding on what I should do for my project, I thought about the hobbies in which I was passionate about. One of those hobbies was watching the NBA (National Basketball Association), especially clips on my socials. The NBA Player Guessing Game is a user interactive command-line game that challenges players to identify NBA superstars through strategic guessing. Players can make guesses about various player attributes such as their current team affiliation, physical characteristics, accolades, and draft history. The game combines basketball knowledge with reasoning to create a fun little minigame for NBA fans of all levels.

    Functionality:

	The game offers 2 difficulties in order to cater to users of different skill levels or preferences. In easy mode, players have unlimited attempts to correctly identify the mystery player, making it perfect for casual players or those learning about NBA statistics. Hard mode provides a more challenging experience with a 15-attempt limit, requiring players to conserve their guesses and prioritize the most revealing attributes.

	All functions are found in project.py written in Python. The file begins with a database of 20 NBA players, each containing their various attributes. The game’s functions are all under a central NBAGuessingGame class that handles several key responsibilities and function storage. This includes the tracking of the current mystery player, player guesses, attempt count, and difficulty settings.

    First, I generated the player database using ChatGPT to avoid the tedious work of figuring out all the information myself.

    The __init__ method initializes the game state with default values, followed by start_new_game() that resets everything for a fresh game by randomly selecting a player and clearing previous guesses in case the user wants to play again. The self.guesses dictionary within this tracks each attribute’s status (❓ for unknown, ✅ for correct, ❌ for incorrect).

    The clear_screen() method is something that I discovered online through research using the os library, providing a cross-platform screen clearing for a new interface. display_main_menu() presents the difficulty selection screen, while display_game_state() shows the current puzzle state with all guessed attributes and remaining attempts. The select_difficulty() method handles user input for choosing between easy and hard modes, allowing for input validation and error handling.

    parse_guess() method handled the task of interpreting user input. It splits input on colons to separate categories from values, as well as accepting a variety of variations like “mvp”/”mvps” and “year”/”year_drafted”, and returns structured data for further processing.  The check_guess() method contains the main validation logic. For teams, it performs case-insensitive substring matching. For numerical values like MVPs and championships, it handles integer conversion with error checking (ValueError). The position validation was the most complex, using dictionary mapping that converts natural language inputs (“point guard”, “center”) to position codes (“PG”,”C”) to allow for friendly user inputs.

    Finally the update_guess_display() updated the question marks to checkmarks or X if incorrect. all_guessed_correctly() determines the win conditions by checking if all attributes show the checkmark status allowing for the final declaration if the user won the game. The main play_game() method orchestrates the entire game loop, handling everything mentioned previously.

    Design Choices:

    Several important design choices shaped the final implementation of this project. The first decision was figuring out what to do when handling the player data and method of access. From previous experience throughout the course, I concluded that using a list of dictionaries would be the most simple since it provides easy access to the player attributes using keys and values while also keeping the code clean. Another decision that I had to make was the name guessing feature. At the first implementation of the game, I only made it able to guess all the attributes of the mystery player until they were all filled. But that seemed very tedious and didn’t actually make sense for a NBA player guessing game if you weren’t even able to guess the player. When adding this, I also added the possibility to include partial name matching, so the player can also win by only typing in either the players first or last name. The last major decision that I made, similar to the partial name matching, is how to accept the user’s various input formats. The game would be very annoying if it only wanted a specific format so I even allowed the input parser to accept multiple variations of the same information. It prioritizes user experience over code simplicity, and even went to the London spelling of the position center with ‘centre’.

