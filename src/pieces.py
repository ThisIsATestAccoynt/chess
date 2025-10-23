class Piece:
    def __init__(self, color, position):
        self.color = color
        self.position = position

    def is_valid_move(self, new_position, board):
        raise NotImplementedError

class Pawn(Piece):
    def is_valid_move(self, new_position, board):
        old_row, old_col = self.position
        new_row, new_col = new_position

        if self.color == "white":
            # Can move one step forward
            if new_row == old_row - 1 and new_col == old_col and board[new_row][new_col] is None:
                return True
            # Can move two steps forward from the starting position
            if old_row == 6 and new_row == old_row - 2 and new_col == old_col and board[new_row][new_col] is None:
                return True
        else: # black
            # Can move one step forward
            if new_row == old_row + 1 and new_col == old_col and board[new_row][new_col] is None:
                return True
            # Can move two steps forward from the starting position
            if old_row == 1 and new_row == old_row + 2 and new_col == old_col and board[new_row][new_col] is None:
                return True
        return False


class Rook(Piece):
    def is_valid_move(self, new_position, board):
        # Rook movement logic
        pass

class Knight(Piece):
    def is_valid_move(self, new_position, board):
        # Knight movement logic
        pass

class Bishop(Piece):
    def is_valid_move(self, new_position, board):
        # Bishop movement logic
        pass

class Queen(Piece):
    def is_valid_move(self, new_position, board):
        # Queen movement logic
        pass

class King(Piece):
    def is_valid_move(self, new_position, board):
        # King movement logic
        pass
