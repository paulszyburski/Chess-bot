from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy

import pygame

from bot.nn_bot import NNBot
from bot.search import search
from chess_engine.board import Board

from .illustrate_board import BoardRenderer
from .input_handler import InputHandler
from .settings import BOARD_SIZE, FPS


def main():
    bot = NNBot("black", temperature=0.0)
    pygame.init()
    try:
        screen = pygame.display.set_mode((BOARD_SIZE, BOARD_SIZE))
        board = Board()
        board_renderer = BoardRenderer(screen, board.board)
        input_handler = InputHandler()
        clock = pygame.time.Clock()
        game_over = False
        bot_turn = None
        update_caption(board)

        with ThreadPoolExecutor(max_workers=1) as executor:
            while True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return
                    if not game_over and input_handler.handle_event(event, board):
                        game_over = update_caption(board)
                        if not game_over:
                            bot_turn = executor.submit(search, bot, deepcopy(board))

                if bot_turn is not None and bot_turn.done():
                    move, _ = bot_turn.result()
                    bot_turn = None
                    if move is None:
                        game_over = True
                        pygame.display.set_caption("Chess | Black bot could not move")
                    else:
                        board.make_move(*move)
                        game_over = update_caption(board)

                board_renderer.draw(
                    input_handler.selected_position, input_handler.legal_moves
                )
                pygame.display.flip()
                clock.tick(FPS)
    finally:
        pygame.quit()


def update_caption(board):
    state = board.get_game_state()
    if state == "checkmate":
        winner = board.opposite_color(board.side_to_move).capitalize()
        caption = f"Checkmate. {winner} wins."
    elif state == "stalemate":
        caption = "Stalemate. Draw."
    else:
        caption = (
            "Your turn (White)"
            if board.side_to_move == "white"
            else "Black bot is thinking"
        )
        if state == "check":
            caption += " · Check"
    pygame.display.set_caption(f"Chess | {caption}")
    return state in ("checkmate", "stalemate")


if __name__ == "__main__":
    main()
