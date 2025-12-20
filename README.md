# Slam Dunk Secret

A command-line game where users try to identify a randomly selected NBA player by making structured guesses about their attributes. The game focuses on clear input parsing, flexible interaction, and organized game logic built around a central class.

Players can guess attributes such as team, position, championships, MVPs, height, draft year, and even partial names. The game includes two difficulty modes, visual state tracking for each guessed attribute, and input-friendly parsing that supports multiple natural language formats.

## Video Demonstration
Link: https://youtu.be/lb2wjaR2uNM

---

## Features and Techniques

### Flexible Input Parsing
The game interprets a wide variety of guess formats, such as:

- `team:Lakers`  
- `position:point guard`  
- `mvp:2`  
- `name:lebron`

Inputs are normalized through custom parsing logic that handles synonyms, spacing, pluralization, and natural-language phrasing.

### Dictionary-Based Player Database
NBA players are stored as a list of dictionaries, making attribute access simple and readable.

### Visual Guess Feedback
Each attribute displays a state:

- `❓` — not yet guessed  
- `✅` — correct  
- `❌` — incorrect  

This gives players a quick view of their progress.

### Cross-Platform Screen Clearing
Uses the Python [`os`](https://docs.python.org/3/library/os.html) module to clear the terminal on Windows, macOS, or Linux.

### Randomized Player Selection
Relies on the Python [`random`](https://docs.python.org/3/library/random.html) module for selecting a new mystery player for each game.

### Robust Guess Validation
Techniques include:

- Case-insensitive matching  
- Substring matching for team names  
- Natural-language mapping for positions (e.g., “point guard” → `PG`)  
- Failed-input handling via `try/except`  
- Partial matching for names (first or last name triggers a win)

---

## Non-Obvious Technologies and Concepts

Although intentionally lightweight, the project uses:

- **`os` module** — for terminal clearing and platform checks  
- **`random` module** — for random selection  
- **Unicode symbols** — to provide clean visual state indicators  
- **Custom natural-language mapping** — converts human inputs to normalized codes

No third-party libraries are required.

---

## Project Structure

```txt
.
├── project.py
├── test_project.py
└── README.md
