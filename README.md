# Console Tic-Tac-Toe (OOP)

Console tic-tac-toe on an n×n board, built as an OOP training project.
Play human vs human or human vs a bot.

## Requirements

Python 3.10+

## Run

```bash
python main.py
```

The menu asks for:
- mode: `hum` (two humans) or `bot` (human vs random bot)
- board size: from 3 to 9
- "Play again?" after every game

## Rules

- Players use `+` (first move) and `0`; an empty cell is `*`.
- Coordinates are entered from 1 to N: first the row, then the column.
- Invalid input (not a number, outside the board, occupied cell) is rejected and asked again.
- A player wins by filling a whole row, column or diagonal.
- If the board is full and nobody has won, the game ends in a draw.

## Structure

```text
main.py      — menu: mode and size selection, game launch, replay
game.py      — Game: game loop, turn switching, error handling
board.py     — Board: matrix, move validation, winner check
player.py    — Player, HumanPlayer, AIPlayer, RandomBot
```

### Classes

- `Board` knows the rules: it validates a move (`OutOfTheBoard`, `OccupiedCell`),
  finds free cells (`get_free`), checks `is_full` and `check_winner`.
- `Player` is the common interface: `player_move(board)` returns the chosen
  coordinates `(row, col)` (0-based inside the program) and never changes the board.
  - `HumanPlayer` reads the coordinates from the console (1-based for the user).
  - `AIPlayer` is the base class for bots.
  - `RandomBot` picks a random free cell.
- `Game` takes two players and a board, asks the current player for a move,
  applies it through the board and catches `GameError` to ask again.
- Custom exceptions: `GameError` → `OutOfTheBoard`, `OccupiedCell`.

Because every player follows the same interface, humans and bots are interchangeable.

## Roadmap

- [x] Player / Board / Game split with a common player interface
- [x] Custom exceptions for invalid moves
- [x] Game mode menu (human vs human / human vs bot)
- [x] `RandomBot` (easy)
- [ ] Rule-based bot (medium)
- [ ] Minimax bot (hard)
- [ ] Nicer board rendering (separators, row/column numbers, colors)
- [ ] Configurable win length for larger boards