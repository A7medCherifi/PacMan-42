import pygame
import random

class Gum:
    def __init__(self, screen: pygame.Surface, rows, colomn):
        self.gum_photo = pygame.image.load("assets/gum/pacgum_12.png")
        self.super_gum_photo = pygame.image.load("assets/gum/superpacgum_24.png")
        self.screen = screen
        self.rows = rows
        self.colomns = colomn
        self.selected_cells = []
        self.how_many_gums = 80


    def putting_gums(self, grid):

        
        for cell in self.selected_cells:
            if cell.has_gum:
                px_x, px_y = cell.center_item(12)
                self.screen.blit(self.gum_photo, (px_x, px_y))

    
    
    
    def valid_cells(self, grid):

        valid_cells = []
        for row in range(0, self.rows):
            for colomn  in range(0, self.colomns):
                cell =  grid[row][colomn]
                if cell.is_42:
                    continue
                else:
                    valid_cells.append(cell)
        number_of_gums = min(len(valid_cells), self.how_many_gums)
        self.selected_cells = random.sample(valid_cells, number_of_gums)
 