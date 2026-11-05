from datetime import datetime
from typing import List

from src.core.ghosts.ghost import Ghost
from src.core.ghosts.pathfinder import PathFinder


class GhostCore(Ghost):
    def __init__(self, cell_space):
        self.cell_space = cell_space
        self.path_finder = PathFinder()
        self.grid = []

    def ghost_died_time(self, ghost):
        now = datetime.now()
        seconds = now.second
        died_time = ghost.died_time
        if (now - died_time).total_seconds() >= 1:
            return 1
        return 0

    def assign_move(self, ghosts: List[Ghost], pacman_position, pacman_pixels):
        """
            Assign next cell or next frame to ghosts each time you called 
            this function
        """
        for ghost in ghosts:
            if ghost.died:
                if self.ghost_died_time(ghost):
                    self.respown_ghost(ghost)
                continue

            if ghost.freez:
                continue

            elif self.check_if_died(ghost, pacman_pixels):  # if the ghost in the target position
                ghost.died = True
                ghost.died_time = datetime.now()
                continue

            if not ghost.target_frame :
                if ghost.id in [1, 4]:
                    path = self.path_finder.get_shortest_path(ghost, pacman_position, self.grid)

                elif ghost.id in [2, 3]:
                    path = self.path_finder.get_random_path(ghost, pacman_position)

                if not path:
                    continue

                next_cell = path[0]
                ghost.direction = self._get_direction(ghost.current_position, next_cell)
                ghost.current_position = next_cell
                ghost.target_frame = self.__get_target_frame(next_cell)

            elif ghost.next_frame == ghost.target_frame:
                ghost.target_frame = tuple()    # So it can searach for the next target
                continue

            # This so the ghost can move by frames, Adds animation 
            ghost.next_frame = self.__get_next_frame(ghost)

    def create_ghosts(self, grid) -> List[Ghost]:
        """Create 4 Ghosts on the corners of the maze"""
        self.grid = grid
        ghost1 = Ghost()
        ghost2 = Ghost()
        ghost3 = Ghost()
        ghost4 = Ghost()

        ghost1.start_position = ghost1.current_position = self.grid[0][0]
        ghost1.id = 1
        ghost1.speed = self.cell_space // 18
        ghost2.start_position = ghost2.current_position = self.grid[0][-1]
        ghost2.id = 2
        ghost2.speed = self.cell_space // 16
        ghost3.start_position = ghost3.current_position = self.grid[-1][0]
        ghost3.id = 3
        ghost3.speed = self.cell_space // 18
        ghost4.start_position = ghost4.current_position = self.grid[-1][-1]
        ghost4.id = 4
        ghost4.speed = self.cell_space // 14

        return [ghost1, ghost2, ghost3, ghost4]

    def get_pacman_position(self):
        """Keep getting the position of pacman here"""
        return self.grid[7][7]

    def check_if_died(self, ghost, pacman_pixels):
        # current_x, current_y = ghost.next_frame
        # pacman_x, pacman_y = pacman_pixels
        # size = 10   # ghost and pacman images are both 36x36

        # touch_x = current_x < pacman_x + size and pacman_x < current_x + size
        # touch_y = current_y < pacman_y + size and pacman_y < current_y + size
        # if touch_x and touch_y:
        # if next_y < current_y < end_y - ghost.size and next_x < current_x < end_x - ghost.size:
        
        current_x, current_y = ghost.next_frame
        pacman_x, pacman_y = pacman_pixels
        pacman_end_x = pacman_x + 36
        pacman_end_y = pacman_y + 36
        offset = 10

        start_x = pacman_x - 36 + 10
        end_x = pacman_x + 36 - 10
        start_y = pacman_y - 36 + 10
        end_y = pacman_y + 36 - 10

        touch_x = start_x < current_x < end_x
        touch_y = start_y < current_y < end_y

        if touch_x and touch_y:
            return 1

        return 0

    def respown_ghost(self, ghost: Ghost):
        """If ghost died, it goes back the start position"""
        ghost.died = False
        ghost.current_position = ghost.start_position
        ghost.next_frame = ghost.start_position.center_item(36)
        ghost.target_frame = tuple()
        ghost.direction = 'bottom'

    def get_current_position(self, ghost):
        """Function to track the ghost when following the pacman"""
        position_x, position_y = ghost.current_position.center_item(36)
        return (position_x, position_y)

    def _get_direction(self, current_position, next_position):
        """Get the direction of next move of the ghost"""
        start_x, start_y = current_position.coordinates
        next_x, next_y = next_position.coordinates

        if start_x > next_x:
            return 'left'
        if start_x < next_x:
            return 'right'
        if start_y > next_y:
            return 'top'
        if start_y < next_y:
            return 'bottom'

    def __get_target_frame(self, cell):
        """Get the target cell position on the maze as Pixel"""
        position_x, position_y = cell.center_item(36)
        return (position_x, position_y)

    def __get_next_frame(self, ghost):
        """
            To add the animation, we move (speed frames) each time
            so the animation movements can be added
        """
        position_x, position_y = ghost.next_frame
        target_x, target_y = ghost.target_frame

        if ghost.direction == 'top':
            position_y = self.__move_negative_frames(ghost, position_y, target_y)
            return (position_x, position_y)

        if ghost.direction == 'right':
            position_x = self.__move_positive_frames(ghost, position_x, target_x)
            return (position_x, position_y)

        if ghost.direction == 'bottom':
            position_y = self.__move_positive_frames(ghost, position_y, target_y)
            return (position_x, position_y)

        if ghost.direction == 'left':
            position_x = self.__move_negative_frames(ghost, position_x, target_x)
            return (position_x, position_y)

    def __move_positive_frames(self, ghost, position, target):
        """Move from cell by adding (speed frames) to forward cell"""
        if position + ghost.speed > target:
            position = target
        else:
            position += ghost.speed
        return position

    def __move_negative_frames(self, ghost, position, target):
        """Move from cell by minus (speed frames) to backward cell"""
        if position - ghost.speed < target:
            position = target
        else:
            position -= ghost.speed
        return position
