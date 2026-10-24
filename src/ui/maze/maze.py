import pygame
from enum import Enum
from pathlib import Path
from mazegenerator import MazeGenerator


class Controler(Enum):
    QUIT = 'quit'
    HOME = 'home'


class Maze:
    def __init__(self):
        self.background_img = 'assets/maze/maze_background.png'
        self.height = 15
        self.width = 15 
        self.maze = MazeGenerator().maze
        self.cell_size = 50      # size of the whole cell
        self.cell_space = 45     # Size of the inside cell
        self.wall_size = 5       # size of the wall

    def load_game_window(self):
        pygame.init()
        window = pygame.display.set_mode((1920, 1080))
        pygame.display.set_caption('pygame_window')
        return window

    def run_game(self):
        window = self.load_game_window()
        path = Path(self.background_img)
        background = pygame.image.load(path)

        width = self.width * self.cell_size    # Width of the whole maze in pixels
        height = self.height * self.cell_size  # Height of the whole maze in pixels
        px_x = (1920 - width) // 2             # Start of the maze (Prosition X)
        px_y = (1080 - height) // 2            # Start of the maze (Prosition Y)

        pac_size = int(self.cell_space * 0.7)                         # Pac-Man size to match the cell size
        offset = self.wall_size + (self.cell_space - pac_size) // 2   # Offeset of the pacman between walls

        run = True
        while run:
            pygame.time.delay(60)
            for event in pygame.event.get():
                # print(event)
                if event.type == pygame.QUIT:
                    run = False

            window.fill((0, 0, 0))
            window.blit(background, (0, 0))
            with pygame.PixelArray(window) as px:
                px[px_x:width+px_x, px_y:height+px_y] = (31, 18, 35)   # Color the background of the maze
                color = (108, 76, 113)                                 # Color of walls
                thick = self.wall_size

                for y in range(len(self.maze)):
                    row = self.maze[y]
                    for x in range(len(row)):
                        cell = self.maze[y][x]

                        x_start = (x * self.cell_size) + px_x    # Start X position of Wall
                        y_start = (y * self.cell_size) + px_y    # Start Y position of Wall
                        x_end = x_start + self.cell_size         # End X position of Wall
                        y_end = y_start + self.cell_size         # End y position of Wall

                        pac_x_start = x_start + offset
                        pac_y_start = y_start + offset
                        pac_x_end = pac_x_start + pac_size
                        pac_y_end = pac_y_start + pac_size
    
                        if cell == 15:
                            px[x_start+thick:x_end+thick, y_start+thick:y_end+thick] = (61, 28, 55)
                            # px[pac_x_start:pac_x_end, pac_y_start:pac_y_end] = (255, 255, 255)
                            continue

                        if cell & 1:
                            px[x_start:x_end, y_start:y_start+thick] = color        # North Wall
                        if cell & 2:
                            px[x_end:x_end+thick, y_start:y_end+thick] = color      # Right Wall
                        if cell & 4:
                            px[x_start:x_end, y_end:y_end+thick] = color            # Bottom Wall
                        if cell & 8:
                            px[x_start:x_start+thick, y_start:y_end+thick] = color  # Left Wall

            pygame.display.flip()

        pygame.quit()


if __name__ == '__main__':
    maze = Maze()
    maze.run_game()
