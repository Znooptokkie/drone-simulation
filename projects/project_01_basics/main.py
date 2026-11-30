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
    COLOR_LIGHTGREY,
    FPS
)

from projects.project_01_basics.simulation import (
    POINT,
    VELOCITY
)

from projects.project_01_basics.drawings.raster import Raster

from projects.project_01_basics.drawings.point import Point

from projects.project_01_basics.math import VectorMath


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

        self.vector_math = VectorMath(
            POINT,
            VELOCITY
        )

    def handleEvents(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def draw(self):
        self.screen.fill(COLOR_BACKGROUND)

        self.raster.drawRasterLines()
        self.raster.drawRasterNumbers()

        raster_point = self.point.calcPointOnRaster(POINT)
        self.point.drawPoint(raster_point, (255, 0, 0))
        self.point.drawNumbersCoords(POINT, raster_point, (255, 0, 0))

        pygame.display.flip()

    def run(self):
        while self.running:
            self.handleEvents()

            # Laat de vector onafhankelijk bewegen van de FPS
            self.delta_time = self.clock.tick(FPS) / 1000

            self.draw()
            self.vector_math.speed(self.delta_time)

        pygame.quit()


game = Game()
game.run()