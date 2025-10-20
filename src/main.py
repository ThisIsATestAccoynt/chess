import tkinter as tk
from game import Game
from PIL import Image, ImageTk

class ChessApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Chess")
        self.geometry("480x480")
        self.game = Game()
        self.board = self.game.board
        self.images = {}
        self.load_images()
        self.canvas = tk.Canvas(self, width=480, height=480)
        self.canvas.pack()
        self.draw_board()
        self.draw_pieces()
        self.selected_piece = None
        self.canvas.bind("<Button-1>", self.on_square_clicked)

    def load_images(self):
        pieces = ["Pawn", "Rook", "Knight", "Bishop", "Queen", "King"]
        for piece in pieces:
            for color in ["w", "b"]:
                filename = f"assets/images/{color}_{piece.lower()}.png"
                image = Image.open(filename)
                self.images[f"{color}_{piece}"] = ImageTk.PhotoImage(image)

    def draw_board(self):
        square_size = 60
        light_color = "#D2B48C"  # Tan
        dark_color = "#8B4513"   # SaddleBrown
        for row in range(8):
            for col in range(8):
                x1 = col * square_size
                y1 = row * square_size
                x2 = x1 + square_size
                y2 = y1 + square_size
                color = light_color if (row + col) % 2 == 0 else dark_color
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, tags="board")

    def draw_pieces(self):
        self.canvas.delete("pieces")
        square_size = 60
        for row in range(8):
            for col in range(8):
                piece = self.board[row][col]
                if piece:
                    x = col * square_size + square_size // 2
                    y = row * square_size + square_size // 2
                    color_char = "w" if piece.color == "white" else "b"
                    image = self.images[f"{color_char}_{type(piece).__name__}"]
                    self.canvas.create_image(x, y, image=image, tags="pieces")

    def on_square_clicked(self, event):
        square_size = 60
        col = event.x // square_size
        row = event.y // square_size
        if self.selected_piece:
            self.move_piece(row, col)
        else:
            self.select_piece(row, col)

    def select_piece(self, row, col):
        self.canvas.delete("highlight")
        self.canvas.delete("valid_move")
        piece = self.board[row][col]
        if piece:
            self.selected_piece = piece
            square_size = 60
            x1 = col * square_size
            y1 = row * square_size
            x2 = x1 + square_size
            y2 = y1 + square_size
            self.canvas.create_rectangle(x1, y1, x2, y2, outline="yellow", width=3, tags="highlight")
            self.highlight_valid_moves()

    def highlight_valid_moves(self):
        if self.selected_piece:
            square_size = 60
            for r in range(8):
                for c in range(8):
                    if self.selected_piece.is_valid_move((r, c), self.board):
                        x = c * square_size + square_size // 2
                        y = r * square_size + square_size // 2
                        self.canvas.create_oval(x - 10, y - 10, x + 10, y + 10, fill="green", tags="valid_move")

    def move_piece(self, row, col):
        if self.selected_piece:
            if self.selected_piece.is_valid_move((row, col), self.board):
                old_row, old_col = self.selected_piece.position
                self.board[row][col] = self.selected_piece
                self.board[old_row][old_col] = None
                self.selected_piece.position = (row, col)
                self.selected_piece = None
                self.draw_pieces()
                self.canvas.delete("highlight")
                self.canvas.delete("valid_move")
            else:
                self.selected_piece = None
                self.canvas.delete("highlight")
                self.canvas.delete("valid_move")

if __name__ == "__main__":
    app = ChessApp()
    app.mainloop()
