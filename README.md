## Chess Game

A simple chess game featuring a Tkinter login system, a Pygame GUI, a chess engine, and a basic leaderboard stored in CSV. Originally created in 2021, refactored in 2025 for sharing.

### Features
- Login system (Tkinter)
- Chess engine and game loop (Pygame)
- OOP design with `Board`, `Piece` classes, and `Game` state
- Leaderboard stored in CSV

### Installation
1. Python 3.8+
2. Install dependencies:
```bash
pip install pygame pygame-menu
```

### Run
```bash
python -m chess_game
```

### Project Structure
```
chess_game/
  __init__.py
  __main__.py
  login.py
  game_loop.py
  board.py
  pieces.py
  game.py
  constants.py
  ai.py

data/
  users.txt
  new.csv

assests/
  Chess_* images
```

### Notes
- Assets are loaded from `assests/` as in the original project.
- Data files are kept under `data/` and referenced by the code.

### Credit
- Originally created in 2021 by the author; refactored in 2025 for packaging and sharing.


