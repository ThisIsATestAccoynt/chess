import unittest
from src.game import Game
from src.pieces import Rook, Knight, Bishop, Queen, King, Pawn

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
        # Test capture
        game.board[5][1] = Pawn("black", (5, 1))
        self.assertTrue(white_pawn.is_valid_move((5, 1), game.board))

    def test_rook_movement(self):
        game = Game()
        white_rook = game.board[7][0]
        game.board[6][0] = None # Clear path
        # Test valid moves
        self.assertTrue(white_rook.is_valid_move((6, 0), game.board))
        self.assertTrue(white_rook.is_valid_move((5, 0), game.board))
        # Test invalid moves
        self.assertFalse(white_rook.is_valid_move((6, 1), game.board))
        # Test moving through a piece
        game.board[5][0] = Pawn("white", (5, 0))
        self.assertFalse(white_rook.is_valid_move((4, 0), game.board))

    def test_knight_movement(self):
        game = Game()
        white_knight = game.board[7][1]
        # Test valid moves
        self.assertTrue(white_knight.is_valid_move((5, 0), game.board))
        self.assertTrue(white_knight.is_valid_move((5, 2), game.board))
        # Test invalid moves
        self.assertFalse(white_knight.is_valid_move((6, 1), game.board))

    def test_bishop_movement(self):
        game = Game()
        white_bishop = game.board[7][2]
        game.board[6][1] = None # Clear path
        game.board[6][3] = None # Clear path
        # Test valid moves
        self.assertTrue(white_bishop.is_valid_move((6, 1), game.board))
        self.assertTrue(white_bishop.is_valid_move((5, 0), game.board))
        self.assertTrue(white_bishop.is_valid_move((6, 3), game.board))
        # Test invalid moves
        self.assertFalse(white_bishop.is_valid_move((6, 2), game.board))
        # Test moving through a piece
        game.board[5][0] = Pawn("white", (5, 0))
        self.assertFalse(white_bishop.is_valid_move((4, -1), game.board))

    def test_queen_movement(self):
        game = Game()
        white_queen = game.board[7][3]
        game.board[6][3] = None # Clear path for rook move
        game.board[6][2] = None # Clear path for bishop move
        # Test valid moves
        self.assertTrue(white_queen.is_valid_move((6, 3), game.board)) # Rook move
        self.assertTrue(white_queen.is_valid_move((5, 3), game.board)) # Rook move
        self.assertTrue(white_queen.is_valid_move((6, 2), game.board)) # Bishop move
        self.assertTrue(white_queen.is_valid_move((5, 1), game.board)) # Bishop move
        # Test invalid moves
        self.assertFalse(white_queen.is_valid_move((5, 2), game.board))

    def test_king_movement(self):
        game = Game()
        white_king = game.board[7][4]
        game.board[6][4] = None # Clear path
        game.board[6][3] = None # Clear path
        game.board[6][5] = None # Clear path
        # Test valid moves
        self.assertTrue(white_king.is_valid_move((6, 4), game.board))
        self.assertTrue(white_king.is_valid_move((6, 3), game.board))
        self.assertTrue(white_king.is_valid_move((6, 5), game.board))
        # Test invalid moves
        self.assertFalse(white_king.is_valid_move((5, 4), game.board))

if __name__ == "__main__":
    unittest.main()
