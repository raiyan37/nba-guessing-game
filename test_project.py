import pytest
from project import NBAGuessingGame

@pytest.fixture
def game():
    # Creates a game instance with test player data. (found method online)
    game = NBAGuessingGame()
    game.player = {
        "name": "LeBron James",
        "team": "Los Angeles Lakers",
        "height": "6'9\"",
        "mvps": 4,
        "championships": 4,
        "position": "SF",
        "year_drafted": 2003
    }
    return game

def test_parse_guess(game):

    # Valid cases
    assert game.parse_guess("team: Lakers") == ("team", "lakers")
    assert game.parse_guess("mvps: 4") == ("mvps", "4")
    assert game.parse_guess("position: SF") == ("position", "sf")

    # Invalid cases
    assert game.parse_guess("invalid input") == (None, None)
    assert game.parse_guess("team") == (None, None)
    assert game.parse_guess("") == (None, None)


def test_check_guess(game):
    # Correct guesses
    assert game.check_guess("team", "lakers") == True
    assert game.check_guess("mvps", "4") == True
    assert game.check_guess("position", "small forward") == True

    # Incorrect guesses
    assert game.check_guess("team", "warriors") == False
    assert game.check_guess("mvps", "3") == False
    assert game.check_guess("position", "center") == False


def test_all_guessed_correctly(game):
    # Initial state - not all correct
    assert game.all_guessed_correctly() == False

    # All correct
    game.guesses = {k: "✅" for k in game.guesses}
    assert game.all_guessed_correctly() == True

    # One incorrect
    game.guesses["team"] = "❌"
    assert game.all_guessed_correctly() == False
