import unittest
from src.game import Game

class TestGame(unittest.TestCase):
    def test_board_setup(self):
        game = Game()
        self.assertIsNotNone(game.board)

    def test_pawn_movement(self):
        game = Game()
        white_pawn = game.board[6][0]
        self.assertTrue(white_pawn.is_valid_move((5, 0), game.board))
        self.assertTrue(white_pawn.is_valid_move((4, 0), game.board))
        self.assertFalse(white_pawn.is_valid_move((3, 0), game.board))
        self.assertFalse(white_pawn.is_valid_move((5, 1), game.board))

if __name__ == "__main__":
    unittest.main()
