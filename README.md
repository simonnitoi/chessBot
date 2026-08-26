# Simple Chess Engine
A simple materialistic chess algorithm and tkinter GUI. The program is single-threaded, so the window will be frozen while the bot calculates.

## How it Works
- Uses the python chess library for all board logic and chess rules.
- Sends board state to `GreedFish.py` which looks only at material, draws, and checkmates. Uses minimax, alpha-beta pruning, move ordering, quiescence search, iterative deepening, and transposition table via Zobrist hashing.
- Allows for play via a simple tkinter GUI.
- When requesting a move from the algorithm, you must specify a time limit (seconds).
- Pay attention to the terminal. It will print the live calculation depth reached each move, and when the game is done it will print the final board position (in ascii) and the PGN.

## Setup
1. Clone the repository.
2. Install dependencies listed in requirements.txt.
3. Run python `main.py`.