from src.core import GhostCore


class GhostUI(GhostCore):
    def __init__(self, cell_spcae):
        super().__init__(cell_spcae)
        self.ghosts = []
        self.screen = None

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

    def move_ghosts(self, image_id, pacman_position, pacman_pixels, freez):
        """This is function who keeps moving the ghosts each time"""
        for ghost in self.ghosts:
            if freez == True:
                ghost.freez = True
            elif freez == False:
                ghost.freez = False

            direction = ghost.direction
            if ghost.died:
                self.screen.blit(ghost.died1, ghost.next_frame)

            else:
                if direction == 'top':
                    self.screen.blit(ghost.ghost_img['top'][image_id], ghost.next_frame)

                elif direction == 'right':
                    self.screen.blit(ghost.ghost_img['right'][image_id], ghost.next_frame)

                elif direction == 'bottom':
                    self.screen.blit(ghost.ghost_img['bottom'][image_id], ghost.next_frame)

                elif direction == 'left':
                    self.screen.blit(ghost.ghost_img['left'][image_id], ghost.next_frame)

        self.assign_move(self.ghosts, pacman_position, pacman_pixels)
