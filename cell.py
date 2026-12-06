## Import anything if you need
import pygame
# Person 3 - Cell class
class Cell:
    def __init__(self, value, row, col, screen):
        self.value = value
        self.row = row
        self.col = col
        self.screen = screen

    def set_cell_value(self, value):
        self.value = value

    def set_sketched_value(self, value):
        self.sketched_value = value

    def draw(self):
        font = "arialrounded"
        system_font = pygame.font.SysFont(font, 50)
        pygame.draw.line(self.screen, "black", ((self.row * 60), self.col * 60), ((self.row + 1) * 60, self.col * 60), 2)
        pygame.draw.line(self.screen, "black", ((self.row * 60), self.col * 60), (self.row * 60, (self.col + 1) * 60), 2)
        pygame.draw.line(self.screen, "black", (((self.row + 1) * 60), self.col * 60), ((self.row + 1) * 60, (self.col + 1) * 60), 2)
        pygame.draw.line(self.screen, "black", ((self.row * 60), (self.col + 1) * 60), ((self.row + 1) * 60, (self.col + 1) * 60), 2)
        number = system_font.render(str(self.value), True, (0, 0, 0))