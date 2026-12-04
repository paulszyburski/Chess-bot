from pieces import Pawn, Rook
from board import Board


def test_pawn():
    board = [[None for _ in range(8)] for _ in range(8)]
    # Lets test the e2 pawn. we will also place a black pawn diagonally to the right

    test_pawn = Pawn("white")
    black_pawn = Pawn("black")

    board[1][4] = test_pawn
    board[2][5] = black_pawn

    legal_moves = test_pawn.generate_legal_moves(board, (1, 4))
    assert legal_moves == [(2, 4), (3, 4), (2, 5)], f"Expected [(2, 4), (3, 4), (2, 5)], but got {legal_moves}"

def test_rook():
    board = [[None for _ in range(8)] for _ in range(8)]

    test_rook = Rook("white")
    black_pawn = Pawn("black")

    board[0][0] = test_rook
    board[0][3] = black_pawn

    legal_moves = test_rook.generate_legal_moves(board, (0, 0))
    expected_moves = [(1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0), (0, 1), (0, 2), (0, 3)]
    assert legal_moves == expected_moves, f"Expected {expected_moves}, but got {legal_moves}"