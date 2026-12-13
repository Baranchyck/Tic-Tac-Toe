from player import HumanPlayer, RandomBot
from board import Board
from game import Game


def ask_mode():
    while True:
        mode = input("Choose mode (hum/bot): ")
        if mode in ("hum", "bot"):
            return mode
        print("You can choose hum or bot")


def ask_size():
    while True:
        try:
            size = int(input("Board size (3-9): "))
        except ValueError:
            print("Must be an integer")
            continue
        if 3 <= size <= 9:
            return size
        print("Size must be from 3 to 9")


def main():
    while True:
        mode = ask_mode()
        size = ask_size()

        player1 = HumanPlayer("+")
        if mode == "hum":
            player2 = HumanPlayer("0")
        else:
            player2 = RandomBot("0")

        game = Game(player1, player2, Board(size=size))
        result = game.game()

        if result == "Loxi":
            print("It's a draw!")
        else:
            print(f'Winner: "{result}"')

        if input("Play again? (y/n): ") != "y":
            break


if __name__ == "__main__":
    main()