import pygame
from src.ui.maze.maze_ui import MazeUI
from src.ui.gamestats.gamestats_ui import StatsImages

from src.paths import asset
from src.core.config.parsing import ValidConfig
import time


class GameStats:
    def __init__(self, maze: MazeUI, screen: pygame.Surface,
                 parsing: ValidConfig) -> None:

        self.stats_images = StatsImages()
        self.screen = screen
        self.numbe_width = pygame.image.load(
            asset("hud/hud_text/big/0.png")
        ).get_width()
        self.panel_lives_width_height = (190, 118)
        self.panel_scores_width_height = (190, 250)
        self.score_px_x = 0
        self.score_px_y = 0
        self.live_px_x = 0
        self.live_px_y = 0
        self.maze = maze
        self.parsing = parsing
        self.start_time = 0.0
        self.tim = 1
        self.nb_center_y = 0

    def get_start_score(self, levels: int, scores: int) -> None:

        self.score_px_x, self.score_px_y = (
            self.maze.px_x - self.panel_scores_width_height[0]
        ) // 2, self.maze.px_y + self.maze.h * 50 // 2

        self.score_px_y = self.score_px_y - (
            self.panel_scores_width_height[1] // 2
        )
        self.screen.blit(
            self.stats_images.panel_score, (self.score_px_x, self.score_px_y)
        )
        self.score_px_x = (
            self.score_px_x + self.panel_scores_width_height[0] // 2 - 66 // 2
        )

        self.screen.blit(
            self.stats_images.scor_img, (self.score_px_x, self.score_px_y + 15)
        )
        self.screen.blit(
            self.stats_images.level, (self.score_px_x, self.score_px_y + 95)
        )
        if levels < 10:
            self.screen.blit(
                self.stats_images.numbers[levels],
                (self.score_px_x + 20, self.score_px_y + 120),
            )
        elif levels == 10:
            self.screen.blit(
                self.stats_images.numbers[1],
                (self.score_px_x + 10, self.score_px_y + 120),
            )
            self.screen.blit(
                self.stats_images.numbers[0],
                (self.score_px_x + 30, self.score_px_y + 120),
            )
        d = 0
        for i in str(scores):
            if len(str(scores)) == 1:
                self.screen.blit(
                    self.stats_images.numbers[int(i)],
                    ((self.score_px_x + 20) + d, self.score_px_y + 45),
                )
            elif len(str(scores)) == 2:
                self.screen.blit(
                    self.stats_images.numbers[int(i)],
                    ((self.score_px_x + 10) + d, self.score_px_y + 45),
                )
            elif len(str(scores)) == 4:
                self.screen.blit(
                    self.stats_images.numbers[int(i)],
                    ((self.score_px_x - 15) + d, self.score_px_y + 45),
                )
            elif len(str(scores)) == 5:

                self.screen.blit(
                    self.stats_images.numbers[int(i)],
                    ((self.score_px_x - 25) + d, self.score_px_y + 45),
                )
            elif len(str(scores)) == 6:
                self.screen.blit(
                    self.stats_images.numbers[int(i)],
                    ((self.score_px_x - 40) + d, self.score_px_y + 45),
                )
            else:
                self.screen.blit(
                    self.stats_images.numbers[int(i)],
                    ((self.score_px_x - 5) + d, self.score_px_y + 45),
                )
            d += 25

        self.screen.blit(
            self.stats_images.time_image,
            (self.score_px_x, self.score_px_y + 175),
        )

    def get_live_score(self) -> None:
        end_maze_x = self.maze.px_x + (self.maze.w * 50)

        end_maze_y = self.maze.px_y + self.maze.h * 50 // 2

        (
            self.live_px_x,
            self.live_px_y,
        ) = end_maze_x + self.panel_lives_width_height[0], end_maze_y - (
            self.panel_scores_width_height[1] // 2
        )
        lives_x = (
            self.live_px_x + self.panel_lives_width_height[0] // 2 - 66 // 2
        )

        self.screen.blit(
            self.stats_images.panel_lives, (self.live_px_x, self.live_px_y)
        )
        self.screen.blit(
            self.stats_images.lives_img, (lives_x, self.live_px_y + 20)
        )

    def get_power_time(self) -> None:
        p_y = self.live_px_y + 110
        center_y = (p_y + self.stats_images.panel_power.get_height() // 2) - (
            self.stats_images.superpacgum.get_height() // 2
        )
        self.nb_center_y = (
            p_y + self.stats_images.panel_power.get_height() // 2
        ) - (self.stats_images.numbers[0].get_height() // 2)
        self.screen.blit(self.stats_images.panel_power, (self.live_px_x, p_y))
        self.screen.blit(
            self.stats_images.superpacgum, (self.live_px_x + 17, center_y)
        )

    def super_pacgum_timer(self, start_superpacgum: float,
                           has_superpacgum: bool) -> None:
        if has_superpacgum:
            remain = time.time() - start_superpacgum
            time_now = f"{max(0.0, 10 - remain):.1f}"
            second, ms = time_now.split(".")
            if int(second) == 10:
                self.screen.blit(
                    self.stats_images.numbers[1],
                    (self.live_px_x + 90, self.nb_center_y - 1),
                )
                self.screen.blit(
                    self.stats_images.numbers[0],
                    (self.live_px_x + 105, self.nb_center_y - 1),
                )
                self.screen.blit(
                    self.stats_images.numbers[0],
                    (self.live_px_x + 138, self.nb_center_y - 1),
                )
            else:
                self.screen.blit(
                    self.stats_images.numbers[int(second)],
                    (self.live_px_x + 105, self.nb_center_y - 1),
                )
                self.screen.blit(
                    self.stats_images.dot,
                    (self.live_px_x + 130, self.nb_center_y - 2),
                )
                self.screen.blit(
                    self.stats_images.numbers[int(ms)],
                    (self.live_px_x + 138, self.nb_center_y - 1),
                )
        else:
            self.screen.blit(
                self.stats_images.numbers[0],
                (self.live_px_x + 105, self.nb_center_y - 1),
            )
            self.screen.blit(
                self.stats_images.dot,
                (self.live_px_x + 130, self.nb_center_y - 2),
            )
            self.screen.blit(
                self.stats_images.numbers[0],
                (self.live_px_x + 138, self.nb_center_y - 1),
            )

    def blitting_hearts(self, lives: int | float) -> None:
        if lives == 3:
            self.screen.blit(
                self.stats_images.heart,
                (self.live_px_x + 30, self.live_px_y + 30),
            )
            self.screen.blit(
                self.stats_images.heart,
                (self.live_px_x + 70, self.live_px_y + 30),
            )
            self.screen.blit(
                self.stats_images.heart,
                (self.live_px_x + 110, self.live_px_y + 30),
            )
        elif lives == 2:

            self.screen.blit(
                self.stats_images.heart,
                (self.live_px_x + 30, self.live_px_y + 30),
            )
            self.screen.blit(
                self.stats_images.heart,
                (self.live_px_x + 70, self.live_px_y + 30),
            )
            self.screen.blit(
                self.stats_images.heart_death,
                (self.live_px_x + 110, self.live_px_y + 30),
            )
        elif lives == 1:
            self.screen.blit(
                self.stats_images.heart,
                (self.live_px_x + 30, self.live_px_y + 30),
            )
            self.screen.blit(
                self.stats_images.heart_death,
                (self.live_px_x + 70, self.live_px_y + 30),
            )
            self.screen.blit(
                self.stats_images.heart_death,
                (self.live_px_x + 110, self.live_px_y + 30),
            )
        elif lives == 0:
            self.screen.blit(
                self.stats_images.heart_death,
                (self.live_px_x + 30, self.live_px_y + 30),
            )
            self.screen.blit(
                self.stats_images.heart_death,
                (self.live_px_x + 70, self.live_px_y + 30),
            )
            self.screen.blit(
                self.stats_images.heart_death,
                (self.live_px_x + 110, self.live_px_y + 30),
            )
        else:
            self.screen.blit(
                self.stats_images.infinity,
                (self.live_px_x + 65, self.live_px_y + 50),
            )

    def timer(self) -> None:

        t = time.time() - self.start_time
        self.tim = self.parsing.level_max_time - int(t)
        minute = self.tim // 60
        second = self.tim % 60

        for j in str(minute):

            self.screen.blit(
                self.stats_images.numbers[int(j)],
                ((self.score_px_x - 10), self.score_px_y + 200),
            )
            self.screen.blit(
                self.stats_images.colon,
                ((self.score_px_x + 18), self.score_px_y + 205),
            )
            d = 0
            for i in str(second):
                if len(str(second)) == 1:
                    self.screen.blit(
                        self.stats_images.numbers[0],
                        ((self.score_px_x + 33), self.score_px_y + 200),
                    )
                    self.screen.blit(
                        self.stats_images.numbers[int(i)],
                        (
                            (self.score_px_x + 33) + 25,
                            self.score_px_y + 200,
                        ),
                    )
                else:
                    self.screen.blit(
                        self.stats_images.numbers[int(i)],
                        (
                            (self.score_px_x + 33) + d,
                            self.score_px_y + 200,
                        ),
                    )

                d += 25

    def blitting_score_live(
        self,
        lives: int | float,
        levels: int,
        scores: int,
        start_super_pacgum: float,
        has_superpacgum: bool,
    ) -> None:
        self.get_start_score(levels, scores)
        self.get_live_score()
        self.get_power_time()
        self.blitting_hearts(lives)
        self.super_pacgum_timer(start_super_pacgum, has_superpacgum)
        self.timer()
