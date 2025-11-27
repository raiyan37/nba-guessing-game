import random
import os

NBA_PLAYERS = [
    {
        "name": "LeBron James",
        "team": "Los Angeles Lakers",
        "height": "6'9\"",
        "mvps": 4,
        "championships": 4,
        "position": "SF",
        "year_drafted": 2003
    },
    {
        "name": "Stephen Curry",
        "team": "Golden State Warriors",
        "height": "6'2\"",
        "mvps": 2,
        "championships": 4,
        "position": "PG",
        "year_drafted": 2009
    },
    {
        "name": "Kevin Durant",
        "team": "Phoenix Suns",
        "height": "6'10\"",
        "mvps": 1,
        "championships": 2,
        "position": "SF",
        "year_drafted": 2007
    },
    {
        "name": "Giannis Antetokounmpo",
        "team": "Milwaukee Bucks",
        "height": "6'11\"",
        "mvps": 2,
        "championships": 1,
        "position": "PF",
        "year_drafted": 2013
    },
    {
        "name": "Kawhi Leonard",
        "team": "Los Angeles Clippers",
        "height": "6'7\"",
        "mvps": 0,
        "championships": 2,
        "position": "SF",
        "year_drafted": 2011
    },
    {
        "name": "Luka Doncic",
        "team": "Dallas Mavericks",
        "height": "6'7\"",
        "mvps": 0,
        "championships": 0,
        "position": "PG",
        "year_drafted": 2018
    },
    {
        "name": "Nikola Jokic",
        "team": "Denver Nuggets",
        "height": "6'11\"",
        "mvps": 3,
        "championships": 1,
        "position": "C",
        "year_drafted": 2014
    },
    {
        "name": "Joel Embiid",
        "team": "Philadelphia 76ers",
        "height": "7'0\"",
        "mvps": 1,
        "championships": 0,
        "position": "C",
        "year_drafted": 2014
    },
    {
        "name": "Jayson Tatum",
        "team": "Boston Celtics",
        "height": "6'8\"",
        "mvps": 0,
        "championships": 1,
        "position": "SF",
        "year_drafted": 2017
    },
    {
        "name": "Anthony Davis",
        "team": "Los Angeles Lakers",
        "height": "6'10\"",
        "mvps": 0,
        "championships": 1,
        "position": "PF",
        "year_drafted": 2012
    },
    {
        "name": "Damian Lillard",
        "team": "Milwaukee Bucks",
        "height": "6'2\"",
        "mvps": 0,
        "championships": 0,
        "position": "PG",
        "year_drafted": 2012
    },
    {
        "name": "Jimmy Butler",
        "team": "Miami Heat",
        "height": "6'7\"",
        "mvps": 0,
        "championships": 0,
        "position": "SF",
        "year_drafted": 2011
    },
    {
        "name": "Devin Booker",
        "team": "Phoenix Suns",
        "height": "6'5\"",
        "mvps": 0,
        "championships": 0,
        "position": "SG",
        "year_drafted": 2015
    },
    {
        "name": "Donovan Mitchell",
        "team": "Cleveland Cavaliers",
        "height": "6'1\"",
        "mvps": 0,
        "championships": 0,
        "position": "SG",
        "year_drafted": 2017
    },
    {
        "name": "Shai Gilgeous-Alexander",
        "team": "Oklahoma City Thunder",
        "height": "6'6\"",
        "mvps": 0,
        "championships": 0,
        "position": "PG",
        "year_drafted": 2018
    },
    {
        "name": "Victor Wembanyama",
        "team": "San Antonio Spurs",
        "height": "7'4\"",
        "mvps": 0,
        "championships": 0,
        "position": "C",
        "year_drafted": 2023
    },
    {
        "name": "Paolo Banchero",
        "team": "Orlando Magic",
        "height": "6'10\"",
        "mvps": 0,
        "championships": 0,
        "position": "PF",
        "year_drafted": 2022
    },
    {
        "name": "Scottie Barnes",
        "team": "Toronto Raptors",
        "height": "6'7\"",
        "mvps": 0,
        "championships": 0,
        "position": "SF",
        "year_drafted": 2021
    },
    {
        "name": "Ja Morant",
        "team": "Memphis Grizzlies",
        "height": "6'3\"",
        "mvps": 0,
        "championships": 0,
        "position": "PG",
        "year_drafted": 2019
    },
    {
        "name": "Zion Williamson",
        "team": "New Orleans Pelicans",
        "height": "6'6\"",
        "mvps": 0,
        "championships": 0,
        "position": "PF",
        "year_drafted": 2019
    }
]

class NBAGuessingGame:
    def __init__(self):
        self.player = None
        self.guesses = {
            "team": "❓",
            "height": "❓",
            "mvps": "❓",
            "championships": "❓",
            "position": "❓",
            "year_drafted": "❓"
        }
        self.attempts = 0
        self.max_attempts = 0
        self.difficulty = ""

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def display_main_menu(self):
        self.clear_screen()
        print("🏀 NBA PLAYER GUESSING GAME 🏀")
        print("=" * 40)
        print("1. Easy (Unlimited attempts)")
        print("2. Hard (Limited attempts)")
        print("=" * 40)

    def select_difficulty(self):
        while True:
            self.display_main_menu()
            try:
                selection = input("Select difficulty (1-2) or type 'exit' to quit: ").strip()

                if selection == '1':
                    self.difficulty = 'easy'
                    self.max_attempts = float('inf')
                    break
                elif selection == '2':
                    self.difficulty = "hard"
                    self.max_attempts = 15
                    break
                elif selection.lower() == 'exit':
                    print("Thanks for playing!")
                    return False
                else:
                    raise ValueError

            except ValueError:
                print("Invalid input, please read instructions carefully and try again")
                input("Press Enter to continue...")
                continue

        return True

    def start_new_game(self):
        self.player = random.choice(NBA_PLAYERS)
        self.guesses = {
            "team": "❓",
            "height": "❓",
            "mvps": "❓",
            "championships": "❓",
            "position": "❓",
            "year_drafted": "❓"
        }
        self.attempts = 0

    def display_game_state(self):
        self.clear_screen()

        print(f"🏀 NBA PLAYER GUESSING GAME - {self.difficulty.upper()} MODE 🏀")
        print("=" * 50)

        if self.difficulty == 'hard':
            remaining = self.max_attempts - self.attempts
            print(f"Attempts remaining: {remaining}")
            print("=" * 50)

        print(f"Team: {self.guesses['team']}")
        print(f"Height: {self.guesses['height']}")
        print(f"MVPs: {self.guesses['mvps']}")
        print(f"Championships: {self.guesses['championships']}")
        print(f"Position: {self.guesses['position']}")
        print(f"Year Drafted: {self.guesses['year_drafted']}")
        print("=" * 50)

    def parse_guess(self, user_input):
        guess = user_input.lower().strip()

        if ":" not in guess:
            return None, None

        parts = guess.split(":", 1)

        if len(parts) != 2:
            return None, None

        category = parts[0].strip()
        value = parts[1].strip()

        if category in ['team', 'teams']:
            category = 'team'
        elif category == 'height':
            category = 'height'
        elif category in ['mvp', 'mvps']:
            category = 'mvps'
        elif category in ['championship', 'championships']:
            category = 'championships'
        elif category == 'position':
            category = 'position'
        elif category in ['year_drafted', 'year', 'year drafted']:
            category = 'year_drafted'
        else:
            return None, None

        return category, value

    def check_guess(self, category, value):
        if category == 'team':
            return value.lower() in self.player['team'].lower()
        elif category == 'height':
            return value in self.player['height'].lower()
        elif category == 'mvps':
            try:
                return int(value) == self.player['mvps']
            except ValueError:
                return False
        elif category == "championships":
            try:
                return int(value) == self.player['championships']
            except ValueError:
                return False
        elif category == "position":
            position_map = {
                'point guard': 'PG',
                'pointguard': 'PG',
                'shooting guard': 'SG',
                'shootingguard': 'SG',
                'power forward': 'PF',
                'powerforward': 'PF',
                'small forward': 'SF',
                'smallforward': 'SF',
                'center': 'C',
                'centre': 'C',
                'pg': 'PG',
                'sg': 'SG',
                'pf': 'PF',
                'sf': 'SF',
                'c': 'C'
            }
            parsed_guess = position_map.get(value.lower())

            if parsed_guess is None:
                return False

            return parsed_guess == self.player['position']

        elif category == 'year_drafted':
            try:
                return int(value) == self.player['year_drafted']
            except ValueError:
                return False

        return False

    def update_guess_display(self, category, correct):
        if correct:
            self.guesses[category] = '✅'
        else:
            self.guesses[category] = '❌'

    def all_guessed_correctly(self):
        for status in self.guesses.values():
            if status != '✅':
                return False
        return True

    def play_game(self):
        self.start_new_game()

        while True:
            self.display_game_state()

            if self.all_guessed_correctly():
                print("\n🎉 CONGRATULATIONS! YOU WON! 🎉")
                print(f"The player was: {self.player['name']}")
                break

            if self.difficulty == 'hard' and self.attempts >= self.max_attempts:
                print("\n💀 GAME OVER! 💀")
                print(f"You've run out of attempts. The player was: {self.player['name']}")
                break

            print("\nFormat: category: value")
            print("Categories: team, height, mvps, championships, position, year drafted")
            print("Example: championships: 4")
            print("Positions: PG/Point Guard, SG/Shooting Guard, SF/Small Forward, PF/Power Forward, C/Center")
            print("Or guess the player's name directly (e.g., 'LeBron James')")
            print("Type 'exit' to quit the program at any time")

            guess = input("\nEnter your guess: ").strip()

            if guess.lower() in ['exit', 'quit']:
                print("Thank you for playing!")
                return

            if guess.lower() == self.player['name'].lower():
                print("\n🎉 CONGRATULATIONS! YOU WON! 🎉")
                print(f"You correctly guessed: {self.player['name']}")
                break

            player_parts = self.player['name'].lower().split()
            guess_parts = guess.lower().split()

            if len(guess_parts) == 1 and guess.lower() in [part for part in player_parts]:
                print("\n🎉 CONGRATULATIONS! YOU WON! 🎉")
                print(f"You correctly guessed: {self.player['name']}")
                break

            category, value = self.parse_guess(guess)

            if category is None:
                all_player_names = [player['name'].lower() for player in NBA_PLAYERS]
                if any(guess.lower() in name or name in guess.lower() for name in all_player_names):
                    self.attempts += 1
                    print("That's not the correct player. Try again!")
                    input("Press Enter to continue...")
                    continue
                else:
                    print("Invalid format. Please try again.")
                    input("Press Enter to continue...")
                    continue

            self.attempts += 1
            correct = self.check_guess(category, value)
            self.update_guess_display(category, correct)

            if not correct:
                print(f"Incorrect guess for {category}")
                input("Press Enter to continue...")

    def run(self):
        while True:
            if not self.select_difficulty():
                break

            self.play_game()

            while True:
                play_again = input("\nPlay again? (y/n) or type 'exit' to quit: ").strip().lower()
                if play_again in ['y', 'yes']:
                    break
                elif play_again in ['n', 'no']:
                    print("Thanks for playing!")
                    return
                elif play_again == 'exit':
                    print("Thanks for playing!")
                    return
                else:
                    print("Please enter 'y' or 'n'")

if __name__ == "__main__":
    game = NBAGuessingGame()
    game.run()
