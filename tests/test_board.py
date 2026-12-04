import unittest

from board import Board
from pieces import King


class TestChess(unittest.TestCase):
    def test_starting_board(self):
        squares = Board().board

        self.assertEqual(len(squares), 8)
        self.assertEqual([len(row) for row in squares], [8] * 8)
        self.assertIsInstance(squares[0][4], King)
        self.assertIsInstance(squares[7][4], King)
