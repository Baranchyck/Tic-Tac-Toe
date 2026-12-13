import random
from board import Board


class Player:

    def __init__(self, symbol: str = "@"):
        self.symbol = symbol

    def player_move(self, board: "Board"):
        raise NotImplementedError


class HumanPlayer(Player):

    def player_move(self, board: "Board"):

        x = self.input_coordinate("row", board.size)
        y = self.input_coordinate("col", board.size)

        return x, y

    def input_coordinate(self, label: str, size: int) -> int:
        while True:
            coordinate = input(f"|----Input coordinat 1-{size} {label}: ")
            try:
                result = int(coordinate)
                return result - 1
            except ValueError:
                print("!!! Wrong type. Must be integer !!!\n")


class AIPlayer(Player):
    def player_move(self, board: "Board"): ...


class RandomBot(AIPlayer):

    def player_move(self, board: "Board"):
        free = board.get_free()
        return random.choice(free)
