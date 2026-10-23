from src.app import GameEngine

game_engine = GameEngine()
game_engine.running_loop()


















# from src.ui.menu import MainMenu
# from src.ui.buttons import Buttons
# from src.states  import State
# from src.ui.mazeui import MazeUi
# import pygame


# menu = MainMenu()
# buttons = Buttons()
# maze_window = MazeUi()
# pygame.init()

# clock = pygame.time.Clock()
# screen = pygame.display.set_mode((1920, 1080))
# running = True
# state = State.BACKGROUND
# background_menu = True
# maze_menu = False
# while running:

#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             pygame.quit()
#         if background_menu: 
#             screen.blit(menu.background, (0, 0))
#             if event.type == pygame.MOUSEBUTTONDOWN:
#                 x, y = pygame.mouse.get_pos()
#                 print(x, y)
#             if event.type == pygame.MOUSEMOTION:
#                 x, y = pygame.mouse.get_pos()
#                 if 403 <= y <= 460 and  820 <= x <= 1100:
#                     state = State.START_HOVER
#                 elif 497 <= y <= 554 and 820 <= x <= 1100:
#                     state = State.SCORES_HOVER
#                 elif 586 <= y <= 635 and 820 <= x <= 1100:
#                     state = State.HELP_HOVER
#                 elif 678 <= y <= 733 and 820 <= x <= 1100:
#                     state = State.EXIT_HOVER
#                 else:
#                     state = State.BACKGROUND

#             buttons.blitting_buttoms(state, screen, 288)
#             menu.centering_title(screen)

#             if state == State.START_HOVER:
#                 if event.type == pygame.MOUSEBUTTONDOWN:
#                     state = State.MAZEWINDOW
#                     background_menu = False
#                     maze_menu = True 
#             elif state == State.EXIT_HOVER:
#                 if event.type == pygame.MOUSEBUTTONDOWN:
#                     pygame.quit()
#             elif state == State.SCORES_HOVER:
#                 if event.type == pygame.MOUSEBUTTONDOWN:
#                     screen.blit(menu.background, (0, 0))
#                     background_menu = False
#             elif state == State.HELP_HOVER:
#                 if event.type == pygame.MOUSEBUTTONDOWN:
#                     screen.blit(menu.background, (0 ,0))
#                     background_menu = False
#         if maze_menu:
#             maze_window.blit_maze_background(screen, state)
#             if event.type == pygame.KEYDOWN:
#                 if event.key == pygame.K_ESCAPE and state == State.MAZEWINDOW:
#                     state = State.BACKGROUND
#                     background_menu = True
#                     maze_menu = False
#             pass #maze_Ui_logic_is here 
#     pygame.display.update()
#     clock.tick(60)

