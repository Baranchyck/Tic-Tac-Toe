from player import Player
from board import Board
from exceptions import GameError


class Game:

    def __init__(self, first_player: Player, second_player: Player, board: Board):
        self.first_player = first_player
        self.second_player = second_player
        self.board = board

    def game(self):

        current = self.first_player
        while True:
            while True:
                try:
                    print(self.board)

                    enter = "_" * 50
                    print(
                        f"{enter}                         \n"
                        f"                                \n"
                        f'|----Next Gap "{current.symbol}"----|\n'
                    )

                    x, y = current.player_move(self.board)
                    self.board.board_changing(x, y, current.symbol)
                    print(f"{enter} \n")
                except GameError as e:
                    print(f"Something went wrong - {e}")
                    continue
                break
            result = self.board.check_winner()
            if result:
                print(self.board)
                return result

            if self.board.is_full():
                print(self.board)
                print("Game Over")
                return "Loxi"

            current = (
                self.second_player
                if current is self.first_player
                else self.first_player
            )
