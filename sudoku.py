from cell import *
from board import *
from sudoku_generator import *
import pygame

def start_screen(screen):
    font = pygame.font.Font(None, 60)
    button_font = pygame.font.Font(None, 40)

    # Title
    title = font.render("Sudoku", True, (0, 0, 0))
    screen.fill((255, 255, 255))
    screen.blit(title, (250, 70))

    # Difficulty buttons
    easy_button = pygame.Rect(200, 200, 240, 60)
    medium_button = pygame.Rect(200, 290, 240, 60)
    hard_button = pygame.Rect(200, 380, 240, 60)

    pygame.draw.rect(screen, (100, 200, 100), easy_button)
    pygame.draw.rect(screen, (200, 200, 100), medium_button)
    pygame.draw.rect(screen, (200, 100, 100), hard_button)

    screen.blit(button_font.render("Easy", True, (0, 0, 0)), (285, 215))
    screen.blit(button_font.render("Medium", True, (0, 0, 0)), (270, 305))
    screen.blit(button_font.render("Hard", True, (0, 0, 0)), (285, 395))

    pygame.display.update()

    # Wait for user input
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None

            if event.type == pygame.MOUSEBUTTONDOWN:
                if easy_button.collidepoint(event.pos):
                    return "easy"
                elif medium_button.collidepoint(event.pos):
                    return "medium"
                elif hard_button.collidepoint(event.pos):
                    return "hard"


def main():
    pygame.init()
    width = 600
    height = 600
    screen = pygame.display.set_mode((width,height))

    difficulty = start_screen(screen)

    if difficulty is None:
        pygame.quit()
        return

    board = Board(width,height, screen, difficulty)






if __name__ == "__main__":
    main()

