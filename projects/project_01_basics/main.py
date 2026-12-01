
import pygame

from projects.project_01_basics.config import (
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
from projects.project_01_basics.drawings.vector_arrow import VectorArrow
from projects.project_01_basics.drawings.input import Input


class Game:
    def __init__(self):
        pygame.init()
        pygame.font.init()

        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.font = pygame.font.SysFont("Arial", 30, True)

        self.clock = pygame.time.Clock()
        self.running = True

        # Dynamische waarden voor de simulatie
        self.point_position = [float(POINT[0]), float(POINT[1])]
        self.velocity = [float(VELOCITY[0]), float(VELOCITY[1])]

        self.simulation_running = [True]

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
            self.point_position,
            self.velocity
        )

        self.vector_arrow = VectorArrow(
            screen=self.screen
        )

        self.input_field = Input(
            screen=self.screen,
            font=self.font,
            point=self.point_position,
            velocity=self.velocity,
            simulation_running=self.simulation_running
        )

    def handleEvents(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            self.input_field.handle_event(event)

    def draw(self):
        self.screen.fill(COLOR_BACKGROUND)

        # Teken het raster
        self.raster.drawRasterLines()
        self.raster.drawRasterNumbers()

        # Teken het startpunt
        raster_point = self.point.calcPointOnRaster(
            self.point_position
        )

        self.point.drawPoint(raster_point, (255, 0, 0))

        self.point.drawNumbersCoords(
            self.point_position,
            raster_point,
            (255, 0, 0)
        )

        # Bereken en teken de velocity vector
        velocity_destination = (
            self.point_position[0] + self.velocity[0],
            self.point_position[1] + self.velocity[1]
        )

        velocity_point = self.point.calcPointOnRaster(
            velocity_destination
        )

        self.vector_arrow.draw_arrow(
            raster_point,
            velocity_point
        )

        # Teken de invoervelden
        self.input_field.draw()

        pygame.display.flip()

    def run(self):
        while self.running:
            self.handleEvents()
    
            self.delta_time = self.clock.tick(FPS) / 1000
    
            self.draw()
    
            if self.simulation_running[0]:
                self.vector_math.speed(self.delta_time)
    
        pygame.quit()


game = Game()
game.run()
