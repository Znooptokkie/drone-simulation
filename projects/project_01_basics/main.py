import pygame

from projects.project_01_basics.config import (
    COORDS,
    WIDTH,
    HEIGHT,
    OORSPRONG,
    COLOR_BLACK,
    COLOR_BACKGROUND,
    COLOR_GREY,
    RASTER_SPACE,
    RASTER_LINE_SIZE,
    COLOR_LIGHTGREY
)

from projects.project_01_basics.simulation import POINT

from projects.project_01_basics.drawings.raster import Raster

from projects.project_01_basics.drawings.point import Point


class Game:
    def __init__(self):
        pygame.init()
        pygame.font.init()

        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.font = pygame.font.SysFont("Arial", 30, True)

        self.clock = pygame.time.Clock()
        self.running = True

        self.raster = Raster(
            screen=self.screen,
            font=self.font,
            WIDTH=WIDTH,
            HEIGHT=HEIGHT,
            OORSPRONG=OORSPRONG,
            COLOR_BLACK=COLOR_BLACK,
            COLOR_GREY=COLOR_GREY,
            COLOR_LIGHTGREY=COLOR_LIGHTGREY,
            RASTER_SPACE=RASTER_SPACE,
            RASTER_LINE_SIZE=RASTER_LINE_SIZE
        )

        self.point = Point(
            screen=self.screen,
            RASTER_SPACE=RASTER_SPACE,
            OORSPRONG=OORSPRONG,
            font=self.font,
            COLOR_BLACK=COLOR_BLACK
        )

    def handleEvents(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def draw(self):
        self.screen.fill(COLOR_BACKGROUND)

        self.raster.drawRasterLines()
        self.raster.drawRasterNumbers()

        point = {
            "x": 2.5,
            "y": 5.234324
        }
        raster_point = self.point.calcPointOnRaster(point)
        self.point.drawPoint(raster_point, (255, 0, 0))
        self.point.drawNumbersCoords(point, raster_point, (255, 0, 0))

        pygame.display.flip()

    def run(self):
        while self.running:
            self.handleEvents()
            self.draw()

            self.clock.tick(60)

        pygame.quit()


game = Game()
game.run()