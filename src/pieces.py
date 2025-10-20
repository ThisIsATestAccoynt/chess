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
            # Can capture a piece diagonally
            if new_row == old_row - 1 and abs(new_col - old_col) == 1 and board[new_row][new_col] is not None and board[new_row][new_col].color == "black":
                return True
        else: # black
            # Can move one step forward
            if new_row == old_row + 1 and new_col == old_col and board[new_row][new_col] is None:
                return True
            # Can move two steps forward from the starting position
            if old_row == 1 and new_row == old_row + 2 and new_col == old_col and board[new_row][new_col] is None:
                return True
            # Can capture a piece diagonally
            if new_row == old_row + 1 and abs(new_col - old_col) == 1 and board[new_row][new_col] is not None and board[new_row][new_col].color == "white":
                return True
        return False


class Rook(Piece):
    def is_valid_move(self, new_position, board):
        old_row, old_col = self.position
        new_row, new_col = new_position

        # Rooks can only move in straight lines
        if old_row != new_row and old_col != new_col:
            return False

        # Check for pieces in the way
        if old_row == new_row:
            for c in range(min(old_col, new_col) + 1, max(old_col, new_col)):
                if board[old_row][c] is not None:
                    return False
        else:
            for r in range(min(old_row, new_row) + 1, max(old_row, new_row)):
                if board[r][old_col] is not None:
                    return False

        # Check if the destination square is occupied by a friendly piece
        dest_piece = board[new_row][new_col]
        if dest_piece is not None and dest_piece.color == self.color:
            return False

        return True


class Knight(Piece):
    def is_valid_move(self, new_position, board):
        old_row, old_col = self.position
        new_row, new_col = new_position

        # Knights move in an L-shape
        row_diff = abs(old_row - new_row)
        col_diff = abs(old_col - new_col)
        if not ((row_diff == 2 and col_diff == 1) or (row_diff == 1 and col_diff == 2)):
            return False

        # Check if the destination square is occupied by a friendly piece
        dest_piece = board[new_row][new_col]
        if dest_piece is not None and dest_piece.color == self.color:
            return False

        return True


class Bishop(Piece):
    def is_valid_move(self, new_position, board):
        old_row, old_col = self.position
        new_row, new_col = new_position

        # Bishops can only move diagonally
        if abs(old_row - new_row) != abs(old_col - new_col):
            return False

        # Check for pieces in the way
        row_step = 1 if new_row > old_row else -1
        col_step = 1 if new_col > old_col else -1
        r, c = old_row + row_step, old_col + col_step
        while r != new_row:
            if board[r][c] is not None:
                return False
            r += row_step
            c += col_step

        # Check if the destination square is occupied by a friendly piece
        dest_piece = board[new_row][new_col]
        if dest_piece is not None and dest_piece.color == self.color:
            return False

        return True


class Queen(Piece):
    def is_valid_move(self, new_position, board):
        old_row, old_col = self.position
        new_row, new_col = new_position

        # Check if it's a valid straight move
        is_straight = old_row == new_row or old_col == new_col
        # Check if it's a valid diagonal move
        is_diagonal = abs(old_row - new_row) == abs(old_col - new_col)

        if not (is_straight or is_diagonal):
            return False

        if is_straight:
            # Check for pieces in the way (rook logic)
            if old_row == new_row:
                for c in range(min(old_col, new_col) + 1, max(old_col, new_col)):
                    if board[old_row][c] is not None:
                        return False
            else:
                for r in range(min(old_row, new_row) + 1, max(old_row, new_row)):
                    if board[r][old_col] is not None:
                        return False
        else: # is_diagonal
            # Check for pieces in the way (bishop logic)
            row_step = 1 if new_row > old_row else -1
            col_step = 1 if new_col > old_col else -1
            r, c = old_row + row_step, old_col + col_step
            while r != new_row:
                if board[r][c] is not None:
                    return False
                r += row_step
                c += col_step

        # Check if the destination square is occupied by a friendly piece
        dest_piece = board[new_row][new_col]
        if dest_piece is not None and dest_piece.color == self.color:
            return False

        return True

class King(Piece):
    def is_valid_move(self, new_position, board):
        old_row, old_col = self.position
        new_row, new_col = new_position

        # Kings can move one square in any direction
        row_diff = abs(old_row - new_row)
        col_diff = abs(old_col - new_col)
        if row_diff > 1 or col_diff > 1:
            return False

        # Check if the destination square is occupied by a friendly piece
        dest_piece = board[new_row][new_col]
        if dest_piece is not None and dest_piece.color == self.color:
            return False

        return True
