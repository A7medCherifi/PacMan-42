import pygame
import sys

from src.app import GameEngine


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(
            "\nYou should add config file as parameter! "
            "example: config.json")
        sys.exit(1)
    try:
        pygame.init()
        screen = pygame.display.set_mode((1920, 1080))
        game = GameEngine(screen, sys.argv[1])
        game.game_loop()
    except Exception as e:
        print(f"Error: {e}")
        pygame.quit()
        sys.exit(1)
