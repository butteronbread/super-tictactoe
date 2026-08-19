# SUPER TIC TAC TOE

**Super Tic-Tac-Toe** (also known as *Ultimate Tic-Tac-Toe*) is a strategic board game played on a 3x3 grid composed of 9 smaller 3x3 Tic-Tac-Toe boards.

## How to play

1. **Objective:** Win 3 local boards in a row (horizontally, vertically, or diagonally) on the main 3x3 grid.
2. **First Move:** The first player (**X**) places a mark in any square.
3. **The Steering Rule:** The position of your move in the small board determines which board your opponent must play in the large grids. *(For example, playing in the top-right square of any small board forces your opponent to make their next move in the top-right large board.)*
4. **Winning a Board:** Line up 3-in-a-row inside a small board to claim that entire board on the main grid.
5. **Free Moves:** If you are sent to a large board that has already been won or is completely full or tied, you get a **free move** and can play in any available square on the entire grid.

---

## Modes

Before proceeding to play, the player is prompted to pick between 2 modes: PvP and CPU

### PvP

This is where 2 human players go up against each other  

- Symbols *"O"* or *"X"* will be displayed behind the boards to signify who's turn it is
- The next large board to be played will be shaded in grey
- A *free move* will be signified with the shaded grey jumping between all the large boards

### CPU

This is where a human player goes up against a robot  

- Player can choose between 3 difficulties - easy, medium, and hard. This determines how many moves ahead the robot will look into.
- This robot uses the `minimax` algorithm
  - It finds all future possibilities from looking ahead a set number of moves, then gains *rewards* or *penalties* in a **point** system based on how successful those moves were. 
  - A small board win changes the points by *1*, while a big board win changes the points by *10*
  - The bot then picks the move with the largest amount of points
  - *Easy* mode looks at the next move only, *medium* mode looks *2* moves ahead, and *hard* mode looks *6* moves ahead

## Development Setup

### Prerequisites
Make sure you have Python installed on your system.

### Installation
```bash
pip install -r requirements.txt
```

### Running the game
```bash
python main.py
```