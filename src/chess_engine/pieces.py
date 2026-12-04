
class Piece:
    def __init__(self,):
        pass

class Pawn:
    def __init__(self, color):
        self.color = color
        self.representation = "P" if color == "white" else "p"
        self.first_move = True

    def generate_legal_moves(self, board, position):
        legal_moves = []
        row, column = position[0], position[1]

        direction = 1 if self.color == "white" else -1

        move_offsets = [(direction, 0)]
        if self.first_move:
            move_offsets.append((2 * direction, 0))

        attack_offsets = [(direction, -1), (direction, 1)]

        for offset in move_offsets:
            if board[row + offset[0]][column + offset[1]] == None:
                legal_moves.append((row + offset[0], column + offset[1]))
            else:
                break
            
        for offset in attack_offsets:
            target_row, target_col = [position[0] + offset[0], position[1] + offset[1]]
            target_square = board[target_row][target_col]

            if target_square is not None:
                print(target_square)
                if target_square.color != self.color:
                    legal_moves.append((target_row, target_col))

        return legal_moves

    
class Rook:
    def __init__(self, color):
        self.color = color
        self.representation = "R" if color == "white" else "r"

    def generate_legal_moves(self, board, position):
        legal_moves = []

        offsets = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for offset in offsets:
            target_row, target_col = position[0] + offset[0], position[1] + offset[1]
            while True:
                if 0 <= target_row < 8 and 0 <= target_col < 8:
                    target_square = board[target_row][target_col]

                    if target_square is None:
                        legal_moves.append((target_row, target_col))
                    elif target_square.color != self.color:
                        legal_moves.append((target_row, target_col))
                        break
                    else:
                        break
                else:
                    break
                target_row += offset[0]
                target_col += offset[1]


        return legal_moves

class Bishop:
    def __init__(self, color):
        self.color = color
        self.representation = "B" if color == "white" else "b"

    def generate_legal_moves(self, board, position):
        legal_moves = []

        offsets = [(1, 1), (1, -1), (-1, 1), (-1, -1)]

        for offset in offsets:
            target_row, target_col = position[0] + offset[0], position[1] + offset[1]
            while True:
                if 0 <= target_row < 8 and 0 <= target_col < 8:
                    target_square = board[target_row][target_col]

                    if target_square is None:
                        legal_moves.append((target_row, target_col))
                    elif target_square.color != self.color:
                        legal_moves.append((target_row, target_col))
                        break
                    else:
                        break
                else:
                    break
                target_row += offset[0]
                target_col += offset[1]
        return legal_moves

class Knight:
    def __init__(self, color):
        self.color = color
        self.representation = "N" if color == "white" else "n"
    
    def generate_legal_moves(self, board, position):
        legal_moves = []

        offsets = [(2, 1), (2, -1), (-2, 1), (-2, -1), (1, 2), (1, -2), (-1, 2), (-1, -2)]

        for offset in offsets:
            target_row, target_col = position[0] + offset[0], position[1] + offset[1]
            if 0 <= target_row < 8 and 0 <= target_col < 8:
                target_square = board[target_row][target_col]

                if target_square is None or target_square.color != self.color:
                    legal_moves.append((target_row, target_col))

        return legal_moves

class King:
    def __init__(self, color):
        self.color = color
        self.representation = "K" if color == "white" else "k"
    
    def generate_legal_moves(self, board, position):
        legal_moves = []

        offsets = [(1,1),(1,0),(1,-1),(0,1),(0,-1),(-1,1),(-1,0),(-1,-1)]

        for offset in offsets:
            target_row, target_col = position[0] + offset[0], position[1] + offset[1]
            if 0 <= target_row < 8 and 0 <= target_col < 8:
                target_square = board[target_row][target_col]

                if target_square is None or target_square.color != self.color:
                    legal_moves.append((target_row, target_col))

        return legal_moves

    def is_checked(self, board, position):
        row, col = position
        knight_offsets = [(2, 1), (2, -1), (-2, 1), (-2, -1),
                          (1, 2), (1, -2), (-1, 2), (-1, -2)]
        for row_step, col_step in knight_offsets:
            target_row, target_col = row + row_step, col + col_step
            if 0 <= target_row < 8 and 0 <= target_col < 8:
                piece = board[target_row][target_col]
                if isinstance(piece, Knight) and piece.color != self.color:
                    return True

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1),
                      (1, 1), (1, -1), (-1, 1), (-1, -1)]
        pawn_row_step = 1 if self.color == "white" else -1
        for row_step, col_step in directions:
            diagonal = row_step != 0 and col_step != 0
            sliding_piece = Bishop if diagonal else Rook
            target_row, target_col = row + row_step, col + col_step
            distance = 1
            while 0 <= target_row < 8 and 0 <= target_col < 8:
                piece = board[target_row][target_col]
                if piece is not None:
                    if piece.color == self.color:
                        break
                    if isinstance(piece, (sliding_piece, Queen)):
                        return True
                    if distance == 1:
                        if isinstance(piece, King):
                            return True
                        if diagonal and row_step == pawn_row_step and isinstance(piece, Pawn):
                            return True
                    break

                target_row += row_step
                target_col += col_step
                distance += 1

        return False

class Queen:
    def __init__(self, color):
        self.color = color
        self.representation = "Q" if color == "white" else "q"
    
    def generate_legal_moves(self, board, position):
        pass

