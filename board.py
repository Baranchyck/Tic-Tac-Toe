from exceptions import OutOfTheBoard, OccupiedCell


class Board:

    def __init__(
        self,
        matrix: list | None = None,
        size: int | None = None,
        empty: str | None = None,
    ):

        if empty is not None:
            self.empty = empty
        else:
            self.empty = "*"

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
            self.matrix = [[self.empty] * size for _ in range(size)]
            self.size = size

        else:
            default_size = 3
            self.matrix = [[self.empty] * default_size for _ in range(default_size)]
            self.size = default_size

    def __str__(self):
        return "\n".join([" | ".join(row) for row in self.matrix])

    def board_changing(self, x, y, symb):

        if x < 0 or x > self.size - 1:
            raise OutOfTheBoard("X must be on board")

        if y < 0 or y > self.size - 1:
            raise OutOfTheBoard("Y must be on board")

        if not self.is_free(x, y):
            raise OccupiedCell("Cell is occupied")

        self.matrix[x][y] = symb

    def is_free(self, x, y) -> bool:
        return self.matrix[x][y] == self.empty

    def is_full(self) -> bool:
        return not any(self.empty in row for row in self.matrix)

    def get_free(self) -> list[tuple[int, int]]:
        return [
            (row, col)
            for row in range(self.size)
            for col in range(self.size)
            if self.is_free(row, col)
        ]

    def check_winner(self) -> str | None:
        for row in self.matrix:
            if len(set(row)) == 1 and row[0] != self.empty:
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
            if len(s) == 1 and self.empty not in s:
                symbol = list(s)[0]
                return symbol

        return None
