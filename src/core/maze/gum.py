import pygame
import random

class Gum:
    def __init__(self, screen: pygame.Surface, maze):
        self.gum_photo = pygame.image.load("assets/gum/pacgum_12.png")
        self.super_gum_photo = pygame.image.load("assets/gum/superpacgum_24.png")
        self.screen = screen
        self.rows = maze.h
        self.colomns = maze.w
        self.selected_cells = []
        self.corner_cells = []
        self.how_many_gums = 80
        self.still_gums = False

    def putting_gums(self, grid):
        self.still_gums = False
        for cell in self.selected_cells:
            if cell.has_gum:
                px_x, px_y = cell.center_item(12)
                self.screen.blit(self.gum_photo, (px_x, px_y))
                self.still_gums = True
                
            # elif cell.has_superpacgum:
            #     px_x, px_y = cell.center_item(24)
            #     self.screen.blit(self.super_gum_photo, (px_x, px_y))
            #     self.still_gums = True           
        for ce in self.corner_cells:
            if ce.has_superpacgum:
                px_x, px_y = ce.center_item(26)
                self.screen.blit(self.super_gum_photo, (px_x, px_y))
                #self.still_gums = True
                 

    def valid_cells(self, grid, count_gums):
        self.how_many_gums = count_gums
        valid_cells = []
        corner_cells = []
        for row in range(0, self.rows):
            for colomn  in range(0, self.colomns):
                cell =  grid[row][colomn]
                if (row == 0 and colomn == 0) or \
                    (row == 0 and colomn  == self.colomns - 1) or \
                    (colomn == 0 and row == self.rows - 1) or \
                    (colomn == self.colomns - 1 and row == self.rows - 1):
                    # print("c")
                    cell.has_superpacgum = True
                    corner_cells.append(cell)
                elif cell.is_42:
                    continue
                else:
                    valid_cells.append(cell)
        number_of_gums = self.how_many_gums
        self.corner_cells = corner_cells
        self.selected_cells = random.sample(valid_cells, number_of_gums)
        for row in range(0, self.rows):
            for colomn  in range(0, self.colomns):
                cell =  grid[row][colomn]

                if cell not in self.selected_cells or (row == self.rows //2 or colomn == self.colomns //2 ):
                    cell.has_gum = False
