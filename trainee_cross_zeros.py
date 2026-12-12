
class HrestyNoliki():


    class Player():


        def __init__(self, symbol: str = '@'):
            self.symbol = symbol


        def player_move(self, board: "HrestyNoliki"):
            raise NotImplementedError

        
    class HumanPlayer(Player):


        def player_move(self, board: "HrestyNoliki"):
                enter = '_' * 50
                
                print(  f'{enter}                         \n'
                        f'                                \n'
                        f'|----Make your gap "{self.symbol}"----|\n')
                
                while True:
                    try:
                        try:
                            x = int(input("|----Input coordinat row: "))
                            if x < 0 or x > board.size - 1: 
                                raise IndexError
                        except ValueError: 
                            print(f"!!! There must be int:) !!! \n")
                            continue  
                        except IndexError:
                            print(f"!!! You can choose only 0-{board.size-1} !!! \n")
                            continue  
                            
                        try:
                            y = int(input("|----Input coordinat col: "))
                            if y < 0 or y > board.size - 1: 
                                raise IndexError
                        except ValueError: 
                            print(f"!!! There must be int:) !!! \n")
                            continue  
                        except IndexError:
                            print(f"!!! You can choose only 0-{board.size-1} !!! \n")
                            continue  
                        
                        if not board.is_free(x, y):
                            raise ValueError
                        
                        break
        
                    except ValueError:
                        print('!!! You can`t do this move (cell occupied) !!!\n')
        
                print(f'{enter} \n')

                return x, y  
        
        
    class AIPlayer(Player):
        def player_move(self, board: "HrestyNoliki"):
            ...
        ...


    def __init__(self, 
                 matrix: list | None = None, 
                 size  : int  | None = None):
        
        self.cross  = '+'
        self.zero   = '0'

        if matrix is not None:
            if not isinstance(matrix, list) or len(matrix) < 3:
                raise ValueError("Matrix must be list and have at least 3 elements")
            
            etalon = len(matrix[0])
            if len(matrix) != etalon:
                raise ValueError("Matrix must be nxn")

            if any(len(i) != etalon for i in matrix):
                raise ValueError("Rows must be identical")
                
            self.matrix = matrix
            self.size   = len(matrix)
        
        elif size is not None:
            if type(size) != int:
                raise ValueError("Size must be int")
            if size < 3:
                raise ValueError("Matrix must be at least 3x3")
            self.matrix = [["*"] * size for _ in range(size)]
            self.size   = size

        else:
            self.matrix = [['*', '*', '*'],
                           ['*', '*', '*'],
                           ['*', '*', '*']]
            self.size   = 3


    def __str__(self):
        return '\n'.join([' | '.join(row) for row in self.matrix])


    def check_winner(self):
        for row in self.matrix:
            if len(set(row)) == 1 and row[0] in (self.zero, self.cross):
                return row[0]
        
        check = [   
                    # cols
                    *[set(self.matrix[j][i] 
                           for j in range(self.size)) 
                                for i in range(self.size)],

                    # diag main 
                    set(self.matrix[i][i] 
                        for i in range(self.size)),

                    # diag other
                    set(self.matrix[i][self.size-1-i] 
                        for i in range(self.size))
                ]

        for s in check:
            if len(s) == 1 and '*' not in s:
                symbol = list(s)[0] 
                return symbol

        return None


    def board_changing(self, x, y, symb):
        self.matrix[x][y] = symb


    def is_free(self, x, y):
        if self.matrix[x][y] != '*':
            return False
        return True


    def game(self):
        player1 = self.HumanPlayer('+')
        player2 = self.HumanPlayer('0')

        current = player1                                  
        while True:
            print(self)
            x, y = current.player_move(self) 
            self.board_changing(x, y, current.symbol)
            result = self.check_winner()
            if result:
                print(self)
                return result 
            
            if not any('*' in row for row in self.matrix):
                print(self)
                print("Game Over")
                return 'Loxi'
            
            current = player2 if current is player1 else player1   # замість рядка з symb_move наприкінці            

    
if __name__ == '__main__':

    test = HrestyNoliki()

    print(f'{'_' * 50}                     \n'
          f'CONGRATULATIONS!!!             \n'
          f'OUR WINNER IS "{test.game()}"!!!')


