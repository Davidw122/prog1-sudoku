from cell import Cell
import pygame
from sudoku_generator import *
pygame.init()
# Person 3 and Person 4 - Board class

class Board:
    # Person 3 - Board setup and visual structure
    def __init__(self, width, height, screen, difficulty):
        self.width = width
        self.height = height
        self.screen = screen
        self.difficulty = difficulty

    def draw(self):
        running = True
        while running:
            self.screen.fill("white")
            pygame.draw.line(self.screen, "black", (0, 0), (0, 540), 3)
            pygame.draw.line(self.screen, "black", (0, 0), (540, 0), 3)
            pygame.draw.line(self.screen, "black", (540, 0), (540, 540), 3)
            pygame.draw.line(self.screen, "black", (0, 540), (540, 540), 3)

            for i in range(2):
                pygame.draw.line(self.screen, "black", (180 * (i + 1), 0), (180 * (i + 1), 540), 5)
                pygame.draw.line(self.screen, "black", (0, 180 * (i + 1)), (540, 180 * (i + 1)), 5)

            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    x, y = event.pos
                    # "Exit" button functionality.
                    if 320 <= x <= 400 and 550 <= y <= 590:
                        running = False
                    else:
                        self.click(x, y)
            for row in range(9):
                for col in range(9):
                    cell = Cell(3, row, col, self.screen)
                    cell.draw()

            # for i in range(8):
            #     pygame.draw.line(self.screen, "black", (60 * (i + 1), 0), (60 * (i + 1), 540), 2)
            #     pygame.draw.line(self.screen, "black", (0, 60 * (i + 1)), (540, 60 * (i + 1)), 2)

            font = "arialrounded"
            system_font = pygame.font.SysFont(font, 50)
            # "Reset" button (reset the board to its initial state).
            pygame.draw.polygon(self.screen, "gold", ((140, 550), (220, 550), (220, 590), (140, 590)), 0)
            pygame.draw.polygon(self.screen, "black", ((140, 550), (220, 550), (220, 590), (140, 590)), 2)
            reset_button = "RESTART"
            pygame.display.set_caption(reset_button)

            # "Restart" button (take the user back to the Game Start screen).
            pygame.draw.polygon(self.screen, "gold", ((230, 550), (310, 550), (310, 590), (230, 590)), 0)
            pygame.draw.polygon(self.screen, "black", ((230, 550), (310, 550), (310, 590), (230, 590)), 2)
            restart_button = "RESTART"

            # "Exit" button (end the program).
            pygame.draw.polygon(self.screen, "gold", ((320, 550), (400, 550), (400, 590), (320, 590)), 0)
            pygame.draw.polygon(self.screen, "black", ((320, 550), (400, 550), (400, 590), (320, 590)), 2)
            exit_button = "EXIT"

            pygame.display.flip()
        if running == False:
            pygame.quit()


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
        if 0 <= x <= 540 and 0 <= y <= 540:
            row = x // 60
            col = y // 60
            return (row, col)
        else:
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
            cell = self.cells[self.selected_cell[0]][self.selected_cell[1]]

            cell.set_cell_value(value)


    def reset_to_original(self):
        for row in self.cells:
            for cell in row:
                cell.set_cell_value(cell.original_value)
                cell.set_sketched_value(0)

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

test = Board(100, 100, pygame.display.set_mode((540, 600)), "easy")
test.draw()