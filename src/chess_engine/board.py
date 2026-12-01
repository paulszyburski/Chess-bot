from pieces import Rook, Bishop, Pawn, Knight, King, Queen

class Board:
    def __init__(self, ):
        self.board = self.initialize_board()

    def initialize_board(self,):
        board = [[[None] for i in range(8)] for _ in range(8)]
        
        for row, color in [(1, "white"), (6, "black")]:
            for column in range(8):
                board[row][column] = Pawn(color)

        for row, color in [(0, "white"), (7, "black")]:
            heavy_piece_setup = [Rook(color), Knight(color), Bishop(color), Queen(color), King(color), Bishop(color), Knight(color), Rook(color)]
            for column in range(8):
                board[row][column] = heavy_piece_setup[column]

        return board

    


board = Board()
print(board.board)
