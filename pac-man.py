from src.app import GameEngine
import pygame

if __name__ == "__main__":
    pygame.init()
    screen = pygame.display.set_mode((1920, 1080))
    game = GameEngine(screen, "config.json")
    game.running_loop()

