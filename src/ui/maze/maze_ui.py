import pygame

from src.core import MazeCore
from src.errors import MazeError


class MazeUI(MazeCore):
    def __init__(self, width, height, screen:pygame.Surface):
        super().__init__(width, height)
        self.width, self.height = self._get_maze_size()
        self.px_x, self.px_y = self._get_start_maze_position(      #px = pixel
            self.width,
            self.height
        )
        self.pac_size = self._get_pacman_size() 
        self.offset = self._get_pacman_offset(self.pac_size) 
        self.background = self._load_game_background()
        self.screen = screen
        #self.window = self._load_game_window()
        self.wall_color = (108, 76, 113)

    def run_maze(self):
        """
        The main function who runs the maze and call 
        all other functions to draw the maze
        """
        self.screen.fill((0, 0, 0))
        self.screen.blit(self.background, (0, 0))
        with pygame.PixelArray(self.screen) as px:
            self.__draw_background(px)   # Color the background of the maze

            for y in range(len(self.maze)):
                row = self.maze[y]
                for x in range(len(row)):
                    cell = self.maze[y][x]
                    self.__draw_cell_walls(px, cell, x, y)

        # pygame.display.flip()
        # pygame.time.delay(60)
    
    # =========== Private Methods ===========

    def __draw_background(self, px):
        """Draw the background of the maze only"""
        dark_background_color = (31, 18, 35)
        px[
            self.px_x:self.width + self.px_x, 
            self.px_y:self.height + self.px_y
        ] = dark_background_color
        
    def __draw_cell_walls(self, px, cell, x, y):
        """Draw walls of each Cell"""
        thick = self.wall_size
        x_start = (x * self.cell_size) + self.px_x    # Start X position of Wall
        y_start = (y * self.cell_size) + self.px_y    # Start Y position of Wall
        x_end = x_start + self.cell_size              # End X position of Wall
        y_end = y_start + self.cell_size              # End y position of Wall

        if cell == 15:
            px[x_start+thick:x_end+thick, y_start+thick:y_end+thick] = (61, 28, 55)
            return 

        if cell & 1:
            px[x_start:x_end, y_start:y_start+thick] = self.wall_color        # North Wall
        if cell & 2:
            px[x_end:x_end+thick, y_start:y_end+thick] = self.wall_color      # Right Wall
        if cell & 4:
            px[x_start:x_end, y_end:y_end+thick] = self.wall_color            # Bottom Wall
        if cell & 8:
            px[x_start:x_start+thick, y_start:y_end+thick] = self.wall_color  # Left Wall

    def _packman_positions(self, x_start, y_start):
        """
        Give you the exact pixel position of where the pac-man should be
        and return its coordinates
        """
        pac_x_start = x_start + self.offset
        pac_y_start = y_start + self.offset
        pac_x_end = pac_x_start + self.pac_size
        pac_y_end = pac_y_start + self.pac_size
        
        return [(pac_x_start, pac_y_start), (pac_x_end, pac_y_end)]   # Return Cordinits of the pacman position on each cell
