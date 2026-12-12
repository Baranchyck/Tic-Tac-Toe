# Dynamic Console Tic-Tac-Toe (OOP Style)

Console tic-tac-toe on an n×n board, built as an OOP training project.
Currently playable as human vs human; an AI opponent is in progress.

## Requirements

Python 3.12+

## Run

```bash
python trainee_cross_zeros.py
```

## Rules

- Board is n×n, minimum 3×3. Empty cell is `*`, players use `+` and `0`.
- Moves are entered as 0-based `row` and `col` coordinates.
- Invalid input (not a number, out of range, occupied cell) is rejected and re-requested.
- A player wins by filling a whole row, column or diagonal with their symbol.
- If the board is full and nobody has won, the game ends in a draw.

## Usage

```python
# Default 3x3 board
game = HrestyNoliki()

# Custom size
game = HrestyNoliki(size=5)

# Custom matrix (must be n×n, at least 3×3)
game = HrestyNoliki(matrix=[['*', '*', '*'],
                            ['*', '*', '*'],
                            ['*', '*', '*']])

game.game()
```

## Structure

```text
HrestyNoliki
├── Player              — base class for players, holds the symbol
│   ├── HumanPlayer     — console input with validation, returns (row, col)
│   └── AIPlayer        — computer opponent (placeholder, not implemented yet)
├── __init__            — board initialization and validation
├── __str__             — board as a printable string
├── check_winner        — checks rows, columns and both diagonals
├──