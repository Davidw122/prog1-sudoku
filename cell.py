import pygame


class Cell:
    def __init__(self, value, row, col, screen):
        self.value = value
        self.original_value = value
        self.sketched_value = 0
        self.row = row
        self.col = col
        self.screen = screen
        self.selected = False

        self.cell_width = 60
        self.cell_height = 60

    def set_cell_value(self, value):
        self.value = value

    def set_sketched_value(self, value):
        self.sketched_value = value

    def draw(self):
        x = self.col * self.cell_width
        y = self.row * self.cell_height

        font = pygame.font.SysFont("arialrounded", 40)
        sketch_font = pygame.font.SysFont("arialrounded", 20)

        if self.value != 0:
            number = font.render(str(self.value), True, "black")

            number_rect = number.get_rect(
                center=(x + self.cell_width // 2,
                        y + self.cell_height // 2)
            )

            self.screen.blit(number, number_rect)

        if self.sketched_value != 0:
            number = sketch_font.render(
                str(self.sketched_value), True, "gray"
            )

            self.screen.blit(number, (x + 5, y + 5))

        if self.selected:
            pygame.draw.rect(
                self.screen, "red",
                (x + 2, y + 2,
                 self.cell_width - 4, self.cell_height - 4),
                3
            )