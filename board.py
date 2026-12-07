from cell import Cell
import pygame
from sudoku_generator import *

# Person 3 and Person 4 - Board class

class Board:
    # Person 3 - Board setup and visual structure
    def __init__(self, width, height, screen, difficulty):
        pass
        self.board = generate_sudoku(9, removed_cells)
    def draw(self):
        pass

    def select(self, row, col):
        pass

    def click(self, x, y):
        pass

    def clear(self):
        pass

    def sketch(self, value):
        pass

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
