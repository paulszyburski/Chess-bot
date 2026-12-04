from pieces import Knight, Pawn, Rook, Bishop
from board import Board


def test_pawn():
    board = [[None for _ in range(8)] for _ in range(8)]
    # Lets test the e2 pawn. we will also place a black pawn diagonally to the right

    test_pawn = Pawn("white")
    black_pawn = Pawn("black")

    board[1][4] = test_pawn
    board[2][5] = black_pawn

    legal_moves = test_pawn.generate_legal_moves(board, (1, 4))
    assert set(legal_moves) == set([(2, 4), (3, 4), (2, 5)]), f"Expected [(2, 4), (3, 4), (2, 5)], but got {legal_moves}"

def test_rook():
    board = [[None for _ in range(8)] for _ in range(8)]

    test_rook = Rook("white")
    black_pawn = Pawn("black")

    board[0][0] = test_rook
    board[0][3] = black_pawn

    legal_moves = test_rook.generate_legal_moves(board, (0, 0))
    expected_moves = [(1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0), (0, 1), (0, 2), (0, 3)]
    assert set(legal_moves) == set(expected_moves), f"Expected {expected_moves}, but got {legal_moves}"


def test_bishop():
    board = [[None for _ in range(8)] for _ in range(8)]

    test_bishop = Bishop("white")
    black_pawn = Pawn("black")

    board[2][2] = test_bishop
    board[3][3] = black_pawn

    legal_moves = test_bishop.generate_legal_moves(board, (2, 2))
    expected_moves = [(3, 3), (1, 1), (0, 0), (3, 1), (1, 3), (4, 0), (0, 4)]
    assert set(legal_moves) == set(expected_moves), f"Expected {expected_moves}, but got {legal_moves}"

def test_knight():
    board = [[None for _ in range(8)] for _ in range(8)]

    test_knight = Knight("white")
    black_pawn = Pawn("black")

    board[4][4] = test_knight
    board[5][6] = black_pawn

    legal_moves = test_knight.generate_legal_moves(board, (4, 4))
    expected_moves = [(6, 5), (6, 3), (2, 5), (2, 3), (5, 6), (5, 2), (3, 6), (3, 2)]
    assert set(legal_moves) == set(expected_moves), f"Expected {expected_moves}, but got {legal_moves}"