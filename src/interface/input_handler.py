import pygame

from .settings import SQUARE_SIZE


class InputHandler:
    def __init__(self):
        self.selected_position = None
        self.legal_moves = []

    def mouse_to_board_position(self, mouse_position):
        mouse_x, mouse_y = mouse_position

        col = mouse_x // SQUARE_SIZE
        displayed_row = mouse_y // SQUARE_SIZE

        row = 7 - displayed_row

        return row, col

    def handle_event(self, event, chess_board):
        if event.type != pygame.MOUSEBUTTONDOWN or event.button != 1:
            return False
        if chess_board.side_to_move != "white":
            return False

        position = self.mouse_to_board_position(event.pos)
        row, col = position
        if not (0 <= row < 8 and 0 <= col < 8):
            return False

        if position in self.legal_moves:
            chess_board.make_move(self.selected_position, position)
            self.selected_position = None
            self.legal_moves = []
            return True

        piece = chess_board.get_piece(position)
        if (
            piece is not None
            and piece.color == "white"
            and position != self.selected_position
        ):
            self.selected_position = position
            self.legal_moves = chess_board.get_legal_moves(piece)
        else:
            self.selected_position = None
            self.legal_moves = []
        return False
