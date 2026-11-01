import pygame

from typing import List

from src.core import MazeCore, Cell
from src.errors import MazeError
from src.ui.ghosts.ghost_ui import GhostUI


class MazeUI(MazeCore):
    def __init__(self, width, height, screen):
        super().__init__(width, height)

        self.screen = screen
        self.width, self.height = self._get_maze_size()
        self.pac_size = self._get_pacman_size() 
        self.offset = self._get_pacman_offset(self.pac_size) 
        self.background = self._load_game_background()
        self.px_x, self.px_y = self._get_start_maze_position(      #px = pixel
            self.width,
            self.height
        )
        self.wall_color = (108, 76, 113)
        self.grid: List[List[Cell]] = []
        self.ghosts = GhostUI(self.cell_space)

    def build_maze(self):
        """
            The function who builds the maze and create ghosts
            so the maze after that can be run with its ghosts
        """
        self.screen.blit(self.background, (0, 0))
        self.draw_maze()
        self.ghosts.add_ghosts(self.screen, self.grid)

    def run_maze(self, image_id):
        """
            This is the finall function that runs the maze logic
            with the ghosts
        """
        self.screen.blit(self.background, (0, 0))
        self.draw_maze()
        self.ghosts.move_ghosts(image_id)

    def draw_maze(self):
        """Draw the maze"""
        self.grid = []
        with pygame.PixelArray(self.screen) as px:
            self.__draw_background(px)   # Color the background of the maze

            for y in range(len(self.maze)):
                row = self.maze[y]
                grid_row = []
                for x in range(len(row)):
                    cell_hex = self.maze[y][x]
                    cell_obj = self.__draw_cell_walls(px, cell_hex, x, y)
                    grid_row.append(cell_obj)
                self.grid.append(grid_row)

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
        cell_obj = Cell()
        
        thick = self.wall_size
        x_start = (x * self.cell_size) + self.px_x    # Start X position of Wall
        y_start = (y * self.cell_size) + self.px_y    # Start Y position of Wall
        x_end = x_start + self.cell_size              # End X position of Wall
        y_end = y_start + self.cell_size              # End y position of Wall

        cell_obj.y = y
        cell_obj.x = x
        cell_obj.start_x = x_start
        cell_obj.start_y = y_start
        cell_obj.coordinates = (x, y)
        if cell == 15:
            px[x_start+thick:x_end+thick, y_start+thick:y_end+thick] = (61, 28, 55)
            cell_obj.walls = {
                'top': False,
                'right': False,
                'bottom': False,
                'left': False
            }
            
            return cell_obj

        if cell & 1:
            px[x_start:x_end, y_start:y_start+thick] = self.wall_color        # Top Wall
            cell_obj.walls['top'] = False

        if cell & 2:
            px[x_end:x_end+thick, y_start:y_end+thick] = self.wall_color      # Right Wall
            cell_obj.walls['right'] = False

        if cell & 4:
            px[x_start:x_end, y_end:y_end+thick] = self.wall_color            # Bottom Wall
            cell_obj.walls['bottom'] = False

        if cell & 8:
            px[x_start:x_start+thick, y_start:y_end+thick] = self.wall_color  # Left Wall
            cell_obj.walls['left'] = False

        return cell_obj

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
