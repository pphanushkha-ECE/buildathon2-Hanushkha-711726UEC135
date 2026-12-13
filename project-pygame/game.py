"""
My Buildathon 2 project (Pygame)
TODO: Puzzle paradise


Run (terminal inside the project-pygame folder):
    python game.py

This boilerplate already works: a start screen, a player you move with the arrow keys,
and a game-over screen. Fill in the TODOs to turn it into YOUR game.

Game states:  "start"  ->  SPACE  ->  "playing"  ->  (your rule)  ->  "game_over"  ->  SPACE  ->  "playing"
"""
import pygame
import random
import time
import sys

pygame.init()

# Screen settings
WIDTH = 600
HEIGHT = 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Puzzle Paradise")

# Colors
WHITE = (255, 255, 255)
BLACK = (30, 30, 30)
PURPLE = (105, 80, 200)
BLUE = (80, 130, 230)
LIGHT = (220, 220, 255)
GREEN = (50, 180, 100)
YELLOW = (255, 220, 80)

# Fonts
title_font = pygame.font.SysFont("Arial", 45, bold=True)
font = pygame.font.SysFont("Arial", 35, bold=True)
small_font = pygame.font.SysFont("Arial", 25)

# Game variables
TILE_SIZE = 120
GAP = 10
START_X = 105
START_Y = 200

numbers = []
moves = 0
start_time = 0
game_won = False


def draw_text(text, font_style, color, x, y):
    image = font_style.render(text, True, color)
    rect = image.get_rect(center=(x, y))
    screen.blit(image, rect)


def start_game():
    global numbers, moves, start_time, game_won

    numbers = list(range(1, 9)) + [0]

    # Shuffle through valid moves
    for _ in range(150):
        empty = numbers.index(0)
        possible = []

        if empty % 3 > 0:
            possible.append(empty - 1)
        if empty % 3 < 2:
            possible.append(empty + 1)
        if empty >= 3:
            possible.append(empty - 3)
        if empty < 6:
            possible.append(empty + 3)

        choice = random.choice(possible)
        numbers[empty], numbers[choice] = (
            numbers[choice], numbers[empty]
        )

    moves = 0
    start_time = time.time()
    game_won = False


def draw_board():
    for i, num in enumerate(numbers):

        row = i // 3
        col = i % 3

        x = START_X + col * (TILE_SIZE + GAP)
        y = START_Y + row * (TILE_SIZE + GAP)

        if num != 0:
            pygame.draw.rect(
                screen, BLUE,
                (x, y, TILE_SIZE, TILE_SIZE),
                border_radius=15
            )

            draw_text(
                str(num), font, WHITE,
                x + TILE_SIZE // 2,
                y + TILE_SIZE // 2
            )
        else:
            pygame.draw.rect(
                screen, LIGHT,
                (x, y, TILE_SIZE, TILE_SIZE),
                border_radius=15
            )


def move_tile(index):
    global moves

    empty = numbers.index(0)

    valid = (
        (abs(index - empty) == 1 and
         index // 3 == empty // 3)
        or abs(index - empty) == 3
    )

    if valid and not game_won:
        numbers[index], numbers[empty] = (
            numbers[empty], numbers[index]
        )

        moves += 1


def check_win():
    return numbers == [1, 2, 3, 4, 5, 6, 7, 8, 0]


def draw_button(text, x, y, width, height):
    pygame.draw.rect(
        screen, GREEN,
        (x, y, width, height),
        border_radius=12
    )
    draw_text(
        text, small_font, WHITE,
        x + width // 2,
        y + height // 2
    )


# Start game
start_game()

clock = pygame.time.Clock()
running = True

while running:

    screen.fill(WHITE)

    # Title
    draw_text(
        "PUZZLE PARADISE",
        title_font, PURPLE, WIDTH // 2, 65
    )

    draw_text(
        "Arrange numbers in correct order!",
        small_font, BLACK, WIDTH // 2, 125
    )

    # Timer
    elapsed = int(time.time() - start_time)

    draw_text(
        f"Moves: {moves}",
        small_font, BLACK, 170, 170
    )

    draw_text(
        f"Time: {elapsed}s",
        small_font, BLACK, 430, 170
    )

    # Puzzle board
    draw_board()

    # Restart button
    draw_button("RESTART", 210, 600, 180, 50)

    if check_win():
        game_won = True
        draw_text(
            "CONGRATULATIONS! YOU WON!",
            small_font, GREEN, WIDTH // 2, 550
        )

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            mx, my = pygame.mouse.get_pos()

            # Restart
            if 210 <= mx <= 390 and 600 <= my <= 650:
                start_game()

            # Tile selection
            elif not game_won:
                for i in range(9):

                    row = i // 3
                    col = i % 3

                    x = START_X + col * (TILE_SIZE + GAP)
                    y = START_Y + row * (TILE_SIZE + GAP)

                    if (x <= mx <= x + TILE_SIZE and
                        y <= my <= y + TILE_SIZE):
                        move_tile(i)

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()