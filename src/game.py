from pieces import Pawn, Rook, Knight, Bishop, Queen, King

class Game:
    def __init__(self):
        self.board = self.setup_board()

    def setup_board(self):
        board = [[None for _ in range(8)] for _ in range(8)]
        # Pawns
        for i in range(8):
            board[1][i] = Pawn("black", (1, i))
            board[6][i] = Pawn("white", (6, i))
        # Rooks
        board[0][0] = Rook("black", (0, 0))
        board[0][7] = Rook("black", (0, 7))
        board[7][0] = Rook("white", (7, 0))
        board[7][7] = Rook("white", (7, 7))
        # Knights
        board[0][1] = Knight("black", (0, 1))
        board[0][6] = Knight("black", (0, 6))
        board[7][1] = Knight("white", (7, 1))
        board[7][6] = Knight("white", (7, 6))
        # Bishops
        board[0][2] = Bishop("black", (0, 2))
        board[0][5] = Bishop("black", (0, 5))
        board[7][2] = Bishop("white", (7, 2))
        board[7][5] = Bishop("white", (7, 5))
        # Queens
        board[0][3] = Queen("black", (0, 3))
        board[7][3] = Queen("white", (7, 3))
        # Kings
        board[0][4] = King("black", (0, 4))
        board[7][4] = King("white", (7, 4))
        return board
