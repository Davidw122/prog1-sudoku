from cell import Cell
import pygame
from sudoku_generator import generate_sudoku
pygame.init()
# Person 3 and Person 4 - Board class

class Board:
    # Person 3 - Board setup and visual structure
    def __init__(self, width, height, screen, difficulty):
        self.width = width
        self.height = height
        self.screen = screen
        self.difficulty = difficulty
        self.selected_cell = None

        self.cell_width = width // 9
        self.cell_height = height // 9

        if difficulty == "easy":
            removed_cells = 30
        elif difficulty == "medium":
            removed_cells = 40
        elif difficulty == "hard":
            removed_cells = 50
        else:
            raise ValueError("Invalid difficulty")

        self.board = generate_sudoku(9, removed_cells)

        self.cells = []

        for row in range(9):
            cell_row = []

            for col in range(9):
                cell = Cell(self.board[row][col],
                            row, col, self.screen)

                cell.cell_width = self.cell_width
                cell.cell_height = self.cell_height

                cell_row.append(cell)

            self.cells.append(cell_row)

    def draw(self):
        self.screen.fill("white")

        # Draw the Sudoku grid
        for i in range(10):
            if i % 3 == 0:
                thickness = 5
            else:
                thickness = 2

            pygame.draw.line(
                self.screen, "black",
                (i * self.cell_width, 0),
                (i * self.cell_width, self.height),
                thickness
            )

            pygame.draw.line(
                self.screen, "black",
                (0, i * self.cell_height),
                (self.width, i * self.cell_height),
                thickness
            )

        # Draw all existing Cell objects
        for row in self.cells:
            for cell in row:
                cell.draw()

        # Draw the three buttons
        font = pygame.font.SysFont("arialrounded", 16)

        buttons = [
            ("RESET", 90),
            ("RESTART", 250),
            ("EXIT", 410)
        ]

        for label, x in buttons:
            rect = pygame.Rect(x - 30, 550, 100, 40)

            pygame.draw.rect(self.screen, "gold", rect)
            pygame.draw.rect(self.screen, "black", rect, 2)

            text = font.render(label, True, "black")
            text_rect = text.get_rect(center=rect.center)

            self.screen.blit(text, text_rect)


    def select(self, row, col):
        if 0 <= row < 9 and 0 <= col < 9:

            # Deselect the previously selected cell
            if self.selected_cell is not None:
                old_row, old_col = self.selected_cell
                self.cells[old_row][old_col].selected = False

            # Select the new cell
            self.selected_cell = (row, col)
            self.cells[row][col].selected = True

    def click(self, x, y):
        if (0 <= x < self.cell_width * 9
                and 0 <= y < self.cell_height * 9):
            row = y // self.cell_height
            col = x // self.cell_width

            return row, col

        return None

    def clear(self):
        if self.selected_cell is not None:
            row, col = self.selected_cell
            cell = self.cells[row][col]

            # Only clear cells that were originally empty
            if cell.original_value == 0:
                cell.set_cell_value(0)
                cell.set_sketched_value(0)
                self.update_board()

    def sketch(self, value):
        if self.selected_cell is not None:
            row, col = self.selected_cell
            cell = self.cells[row][col]

            # Only sketch into editable cells
            if cell.original_value == 0 and 1 <= value <= 9:
                cell.set_sketched_value(value)
    # Person 4 - Gameplay and board functionality
    def place_number(self, value):
        if self.selected_cell is not None:
            row, col = self.selected_cell
            cell = self.cells[row][col]

            if cell.original_value == 0 and 1 <= value <= 9:
                cell.set_cell_value(value)
                cell.set_sketched_value(0)
                self.update_board()


    def reset_to_original(self):
        for row in self.cells:
            for cell in row:
                cell.set_cell_value(cell.original_value)
                cell.set_sketched_value(0)

        self.update_board()

    def is_full(self):
        for row in self.cells:
            for cell in row:
                if cell.value == 0:
                    return False
        return True

    def update_board(self):
        for row in range(9):
            for col in range(9):
                self.board[row][col] = self.cells[row][col].value

    def find_empty(self):
        for row in range(9):
            for col in range(9):
                if self.board[row][col] == 0:
                    return (row, col)

        return None

    def check_board(self):
        self.update_board()

        for row in range(9):
            if set(self.board[row]) != set(range(1, 10)):
                return False

        for col in range(9):
            column = []

            for row in range(9):
                column.append(self.board[row][col])

            if set(column) != set(range(1, 10)):
                return False

        for row in range(0, 9, 3):
            for col in range(0, 9, 3):
                box = []

                for r in range(row, row + 3):
                    for c in range(col, col + 3):
                        box.append(self.board[r][c])

                if set(box) != set(range(1, 10)):
                    return False

        return True

