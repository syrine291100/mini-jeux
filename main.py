import sys
import pygame

from mini_games.pong import PongGame
from mini_games.guess_number import GuessNumberGame
from mini_games.memory import MemoryGame
from mini_games.high_scores import HighScores
from mini_games.snake import SnakeGame
from mini_games.tic_tac_toe import TicTacToeGame
from mini_games.breackout import BreakoutGame
from mini_games.whack_a_mole import WhackAMoleGame
from mini_games.slidding_puzzle import SlidingPuzzleGame
from mini_games.simon_says import SimonSaysGame
from mini_games.reaction_timer import ReactionTimerGame
from mini_games.math_quiz import MathQuizGame
from mini_games.pendu import HangmanGame
from mini_games.sudoku import SudokuGame
from mini_games.game_2048 import Game2048
from mini_games.flappy import FlappyGame

BG_COLOR = (30, 30, 60)
HIGHLIGHT = (100, 200, 255)
TEXT_COLOR = (240, 240, 240)
TITLE_SIZE = 34
ITEM_SIZE = 22

MENU_OPTIONS = [
    ("Pong", PongGame),
    ("Snake", SnakeGame),
    ("Casse-briques", BreakoutGame),
    ("Morpion", TicTacToeGame),
    ("Devinez le nombre", GuessNumberGame),
    ("Jeu de mémoire", MemoryGame),
    ("Taquin", SlidingPuzzleGame),
    ("La taupe", WhackAMoleGame),
    ("Flappy", FlappyGame),
    ("Simon Says", SimonSaysGame),
    ("Reaction Timer", ReactionTimerGame),
    ("Math Quiz", MathQuizGame),
    ("Pendu", HangmanGame),
    ("Sudoku", SudokuGame),
    ("2048", Game2048),
    ("Meilleurs scores", HighScores),
]


def draw_menu(screen, title_font, item_font, selected_index):
    screen.fill(BG_COLOR)

    title = title_font.render("Collection de Mini-Jeux", True, TEXT_COLOR)
    screen.blit(title, title.get_rect(center=(320, 42)))

    start_y = 82
    spacing = 23
    for idx, (name, _) in enumerate(MENU_OPTIONS):
        color = HIGHLIGHT if idx == selected_index else TEXT_COLOR
        text = item_font.render(name, True, color)
        screen.blit(text, text.get_rect(center=(320, start_y + idx * spacing)))

    info = item_font.render("Q : quitter | ↑↓ : naviguer | Entrée : lancer", True, TEXT_COLOR)
    screen.blit(info, info.get_rect(center=(320, 462)))
    pygame.display.flip()


def main():
    pygame.init()
    screen = pygame.display.set_mode((640, 480))
    pygame.display.set_caption("Collection de Mini-Jeux")

    title_font = pygame.font.Font(None, TITLE_SIZE)
    item_font = pygame.font.Font(None, ITEM_SIZE)
    selected = 0

    while True:
        draw_menu(screen, title_font, item_font, selected)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type != pygame.KEYDOWN:
                continue

            if event.key == pygame.K_q:
                pygame.quit()
                sys.exit()
            if event.key in (pygame.K_DOWN, pygame.K_s):
                selected = (selected + 1) % len(MENU_OPTIONS)
            elif event.key in (pygame.K_UP, pygame.K_w):
                selected = (selected - 1) % len(MENU_OPTIONS)
            elif event.key == pygame.K_RETURN:
                MENU_OPTIONS[selected][1](screen).run()


if __name__ == "__main__":
    main()
