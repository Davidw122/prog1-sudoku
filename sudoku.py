
from board import Board
import pygame

def start_screen(screen):
    font = pygame.font.SysFont("arial", 55, bold=True)
    subtitle_font = pygame.font.SysFont("arial", 35, bold=True)
    button_font = pygame.font.SysFont("arial", 25)

    screen.fill((255, 255, 255))

    # Title
    title = font.render("Welcome to Sudoku", True, (0, 0, 0))
    title_rect = title.get_rect(center=(270, 140))
    screen.blit(title, title_rect)

    # Subtitle
    subtitle = subtitle_font.render("Select Game Mode:", True, (0, 0, 0))
    subtitle_rect = subtitle.get_rect(center=(270, 260))
    screen.blit(subtitle, subtitle_rect)

    # Difficulty buttons
    buttons = [
        ("EASY", pygame.Rect(30, 350, 145, 60)),
        ("MEDIUM", pygame.Rect(197, 350, 145, 60)),
        ("HARD", pygame.Rect(365, 350, 145, 60))
    ]

    for label, button in buttons:
        # Brown outer border
        pygame.draw.rect(screen, (120, 55, 20), button)

        # Orange button
        inner_button = button.inflate(-12, -12)
        pygame.draw.rect(screen, (240, 105, 0), inner_button)


        # Button text
        text = button_font.render(label, True, (255, 255, 255))
        text_rect = text.get_rect(center=inner_button.center)
        screen.blit(text, text_rect)

    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None

            if event.type == pygame.MOUSEBUTTONDOWN:
                for label, button in buttons:
                    if button.collidepoint(event.pos):
                        return label.lower()


def end_screen(screen, won):
    font = pygame.font.SysFont("arial", 60, bold=True)
    button_font = pygame.font.SysFont("arial", 25)

    screen.fill((255, 255, 255))

    if won:
        title = font.render("Game Won!", True, (0, 0, 0))
        button_text = "EXIT"
    else:
        title = font.render("Game Over :(", True, (0, 0, 0))
        button_text = "RESTART"

    # Title
    title_rect = title.get_rect(center=(270, 200))
    screen.blit(title, title_rect)

    # Button
    button = pygame.Rect(185, 300, 170, 75)

    # Brown outer border
    pygame.draw.rect(screen, (120, 55, 20), button)

    # Orange button
    inner_button = pygame.Rect(195, 310, 150, 55)
    pygame.draw.rect(screen, (240, 105, 0), inner_button)

    # White inner border
    pygame.draw.rect(screen, (255, 255, 255), inner_button, 4)

    # Button text
    text = button_font.render(button_text, True, (255, 255, 255))
    text_rect = text.get_rect(center=inner_button.center)
    screen.blit(text, text_rect)

    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "exit"

            if event.type == pygame.MOUSEBUTTONDOWN:
                if button.collidepoint(event.pos):
                    if won:
                        return "exit"
                    else:
                        return "restart"


def main():
    pygame.init()

    width = 540
    height = 540
    screen = pygame.display.set_mode((540, 600))
    pygame.display.set_caption("Sudoku")

    app_running = True

    while app_running:
        difficulty = start_screen(screen)

        if difficulty is None:
            break

        board = Board(width, height, screen, difficulty)

        game_running = True
        restart = False

        while game_running:
            board.draw()
            pygame.display.update()

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    app_running = False
                    game_running = False

                elif event.type == pygame.MOUSEBUTTONDOWN:

                    x, y = event.pos

                    # Reset button
                    if pygame.Rect(90, 550, 100, 40).collidepoint(x, y):
                        board.reset_to_original()

                    # Restart button
                    elif pygame.Rect(250, 550, 100, 40).collidepoint(x, y):
                        restart = True
                        game_running = False

                    # Exit button
                    elif pygame.Rect(410, 550, 100, 40).collidepoint(x, y):
                        app_running = False
                        game_running = False

                    else:
                        clicked_cell = board.click(x, y)

                        if clicked_cell is not None:
                            row, col = clicked_cell
                            board.select(row, col)

                elif event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_UP:
                        if board.selected_cell is not None:
                            row, col = board.selected_cell
                            if row > 0:
                                board.select(row - 1, col)

                    elif event.key == pygame.K_DOWN:
                        if board.selected_cell is not None:
                            row, col = board.selected_cell
                            if row < 8:
                                board.select(row + 1, col)

                    elif event.key == pygame.K_LEFT:
                        if board.selected_cell is not None:
                            row, col = board.selected_cell
                            if col > 0:
                                board.select(row, col - 1)

                    elif event.key == pygame.K_RIGHT:
                        if board.selected_cell is not None:
                            row, col = board.selected_cell
                            if col < 8:
                                board.select(row, col + 1)

                    elif event.key == pygame.K_BACKSPACE:
                        board.clear()

                    elif event.key == pygame.K_RETURN:
                        if board.selected_cell is not None:
                            row, col = board.selected_cell
                            cell = board.cells[row][col]

                            if cell.sketched_value != 0:
                                board.place_number(cell.sketched_value)

                    elif pygame.K_1 <= event.key <= pygame.K_9:
                        value = event.key - pygame.K_0
                        board.sketch(value)

            if board.is_full():
                won = board.check_board()
                result = end_screen(screen, won)

                if result == "exit":
                    app_running = False

                game_running = False

    pygame.quit()


if __name__ == "__main__":
    main()
