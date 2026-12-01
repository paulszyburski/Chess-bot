
class Piece:
    def __init__(self,):
        pass

class Pawn:
    def __init__(self, color):
        self.color = color
        self.representation = "P" if color == "white" else "p"
        self.first_move = True

    def generate_legal_moves(self, board, position):
        # THIS CODE IS UNFINISHED: ITG ONLY HANDLES THE REGULAR MOVES AND NOT THE ATTACKING MOVES
        row, column = position[0], position[1]
        legal_moves = []

        move_offsets = [(1,0), (2,0) if self.first_move else (1,0)]
        for offset in move_offsets:
            if board[row + offset[0]][column + offset[1]] == None:
                legal_moves = (row + offset[0], column + offset[1])
            else:
                break


    
class Rook:
    def __init__(self, color):
        self.color = color
        self.representation = "R" if color == "white" else "r"

    def generate_legal_moves(self, board, position):
        pass

class Bishop:
    def __init__(self, color):
        self.color = color
        self.representation = "B" if color == "white" else "b"

    def generate_legal_moves(self, board, position):
        pass

class Knight:
    def __init__(self, color):
        self.color = color
        self.representation = "N" if color == "white" else "n"
    
    def generate_legal_moves(self, board, position):
        pass

class King:
    def __init__(self, color):
        self.color = color
        self.representation = "K" if color == "white" else "k"
    
    def generate_legal_moves(self, board, position):
        pass

class Queen:
    def __init__(self, color):
        self.color = color
        self.representation = "Q" if color == "white" else "q"
    
    def generate_legal_moves(self, board, position):
        pass

