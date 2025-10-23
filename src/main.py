import tkinter as tk
from game import Game

class ChessApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Chess")
        self.geometry("480x480")
        self.game = Game()
        self.board = self.game.board
        self.canvas = tk.Canvas(self, width=480, height=480)
        self.canvas.pack()
        self.draw_board()
        self.draw_pieces()
        self.selected_piece = None
        self.canvas.bind("<Button-1>", self.on_square_clicked)

    def draw_board(self):
        square_size = 60
        for row in range(8):
            for col in range(8):
                x1 = col * square_size
                y1 = row * square_size
                x2 = x1 + square_size
                y2 = y1 + square_size
                color = "white" if (row + col) % 2 == 0 else "gray"
                self.canvas.create_.rectangle(x1, y1, x2, y2, fill=color)

    def draw_pieces(self):
        self.canvas.delete("pieces")
        square_size = 60
        for row in range(8):
            for col in range(8):
                piece = self.board[row][col]
                if piece:
                    x = col * square_size + square_size // 2
                    y = row * square_size + square_size // 2
                    symbol = self.get_piece_symbol(piece)
                    self.canvas.create_text(x, y, text=symbol, font=("Helvetica", 36), fill=piece.color, tags="pieces")

    def get_piece_symbol(self, piece):
        piece_map = {
            "Pawn": ("♙", "♟"),
            "Rook": ("♖", "♜"),
            "Knight": ("♘", "♞"),
            "Bishop": ("♗", "♝"),
            "Queen": ("♕", "♛"),
            "King": ("♔", "♚"),
        }
        white_symbol, black_symbol = piece_map[type(piece).__name__]
        return white_symbol if piece.color == "white" else black_symbol

    def on_square_clicked(self, event):
        square_size = 60
        col = event.x // square_size
        row = event.y // square_size
        if self.selected_piece:
            self.move_piece(row, col)
        else:
            self.select_piece(row, col)

    def select_piece(self, row, col):
        piece = self.board[row][col]
        if piece:
            self.selected_piece = piece

    def move_piece(self, row, col):
        if self.selected_piece:
            if self.selected_piece.is_valid_move((row, col), self.board):
                old_row, old_col = self.selected_piece.position
                self.board[row][col] = self.selected_piece
                self.board[old_row][old_col] = None
                self.selected_piece.position = (row, col)
                self.selected_piece = None
                self.draw_pieces()
            else:
                self.selected_piece = None

if __name__ == "__main__":
    app = ChessApp()
    app.mainloop()
