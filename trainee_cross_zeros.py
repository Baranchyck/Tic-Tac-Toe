class GameError(Exception):
    ...


class OutOfTheBoard(GameError):
    ...


class OccupiedCell(GameError):
    ...


class Player:

    def __init__(self, symbol: str = "@"):
        self.symbol = symbol

    def player_move(self, board: "Board"):
        raise NotImplementedError


class HumanPlayer(Player):

    def player_move(self, board: "Board"):
        enter = "_" * 50

        print(
            f"{enter}                         \n"
            f"                                \n"
            f'|----Make your gap "{self.symbol}"----|\n'
        )

        while True:
            try:
                try:
                    x = int(input("|----Input coordinat row: "))
                    if x < 0 or x > board.size - 1:
                        raise OutOfTheBoard(f"{x}")
                except ValueError:
                    print(f"!!! There must be int:) !!! \n")
                    continue
                except OutOfTheBoard as e:
                    print(f"!!! You can choose only 0-{board.size-1} not {str(e)}!!! \n")
                    continue

                try:
                    y = int(input("|----Input coordinat col: "))
                    if y < 0 or y > board.size - 1:
                        raise OutOfTheBoard(f"{y}")
                except ValueError:
                    print(f"!!! There must be int:) !!! \n")
                    continue
                except IndexError as e:
                    print(f"!!! You can choose only 0-{board.size-1} not {str(e)}!!! \n")
                    continue

                if not board.is_free(x, y):
                    raise OccupiedCell(f"({x}, {y})") 

                break

            except OccupiedCell as e:
                print(f"!!! You can`t do this move (cell occupied) {str(e)} !!!\n")

        print(f"{enter} \n")

        return x, y


class AIPlayer(Player):
    def player_move(self, board: "Board"): ...

    ...


class Board:

    def __init__(self, matrix: list | None = None, size: int | None = None):

        if matrix is not None:
            if not isinstance(matrix, list) or len(matrix) < 3:
                raise ValueError("Matrix must be list and have at least 3 elements")

            etalon = len(matrix[0])
            if len(matrix) != etalon:
                raise ValueError("Matrix must be nxn")

            if any(len(i) != etalon for i in matrix):
                raise ValueError("Rows must be identical")

            self.matrix = matrix
            self.size = len(matrix)

        elif size is not None:
            if type(size) != int:
                raise ValueError("Size must be int")
            if size < 3:
                raise ValueError("Matrix must be at least 3x3")
            self.matrix = [["*"] * size for _ in range(size)]
            self.size = size

        else:
            self.matrix = [["*", "*", "*"], ["*", "*", "*"], ["*", "*", "*"]]
            self.size = 3

    def __str__(self):
        return "\n".join([" | ".join(row) for row in self.matrix])

    def board_changing(self, x, y, symb):

        if x < 0 or x > board.size - 1:
            raise OutOfTheBoard(f"{x}")
        
        if y < 0 or y > board.size - 1:
            raise OutOfTheBoard(f"{y}")
        
        if not self.is_free(x, y):
            raise OccupiedCell(f"({x}, {y})")
        
        self.matrix[x][y] = symb

    def is_free(self, x, y) -> bool:
        return self.matrix[x][y] == "*"

    def check_winner(self) -> str | None:
        for row in self.matrix:
            if len(set(row)) == 1 and row[0] != '*':
                return row[0]

        check = [
            # cols
            *[
                set(self.matrix[j][i] for j in range(self.size))
                for i in range(self.size)
            ],
            # diag main
            set(self.matrix[i][i] for i in range(self.size)),
            # diag other
            set(self.matrix[i][self.size - 1 - i] for i in range(self.size)),
        ]

        for s in check:
            if len(s) == 1 and "*" not in s:
                symbol = list(s)[0]
                return symbol

        return None


class Game:

    def __init__(self, first_player: Player, second_player: Player, board: Board):
        self.first_player  = first_player
        self.second_player = second_player
        self.board         = board

    def game(self):

        current = self.first_player
        while True:
            print(self.board)
            x, y = current.player_move(self.board)
            while True:
                try:
                    self.board.board_changing(x, y, current.symbol)
                except GameError as e:
                    continue
                break
            result = self.board.check_winner()
            if result:
                print(self.board)
                return result

            if not any("*" in row for row in self.board.matrix):
                print(self.board)
                print("Game Over")
                return "Loxi"

            current = (
                self.second_player if current is self.first_player else self.first_player
            ) 


if __name__ == "__main__":

    matrix = [["*", "+", "0"], ["0", "0", "+"], ["+", "0", "+"]]

    player1 = HumanPlayer('+')
    player2 = HumanPlayer('0')
    board   = Board(matrix)

    test = Game(player1, player2, board)

    print(
        f"{'_' * 50}                     \n"
        f"CONGRATULATIONS!!!             \n"
        f'OUR WINNER IS "{test.game()}"!!!'
    )
