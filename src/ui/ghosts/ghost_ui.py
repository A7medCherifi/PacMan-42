from src.core import GhostCore
from datetime import datetime


class GhostUI(GhostCore):
    def __init__(self, cell_spcae):
        super().__init__(cell_spcae)
        self.ghosts = []
        self.screen = None

    def __get_ghost_image_id(self):
        """Get the ghost animation frame based on the current second.

        Returns:
            int: 0 on even seconds, 1 on odd seconds.
        """
        now = datetime.now()
        seconds = now.second
        if seconds % 2 == 0:
            return 0
        return 1

    def add_ghosts(self, screen, grid):
        """This function creates Ghost and add them to corners of the maze, called only once"""
        self.screen = screen
        self.ghosts = self.create_ghosts(grid)
        self.add_ghosts_to_maze()
        # self.assign_move(self.ghosts, pacman_position)

    def add_ghosts_to_maze(self):
        """Draw the ghosts on the corners of the maze"""
        for ghost in self.ghosts:
            position_x, position_y = ghost.current_position.center_item(36)
            ghost.next_frame = (position_x, position_y)
            self.screen.blit(ghost.ghost_img['bottom'][0], (position_x, position_y))

    def move_ghosts(self, pacman_position, pacman_pixels):
        """This is function who keeps moving the ghosts each time"""
        image_id = self.__get_ghost_image_id()
        for ghost in self.ghosts:

            direction = ghost.direction
            if ghost.died_animation and ghost.runaway:
                self.screen.blit(ghost.died_img, ghost.next_frame)

            elif ghost.freeze and ghost.freeze_anm:
                self.screen.blit(ghost.freeze_img, ghost.next_frame)

            else:
                if direction:
                    self.screen.blit(ghost.ghost_img[direction][image_id], ghost.next_frame)

        self.assign_move(self.ghosts, pacman_position, pacman_pixels)
