import pygame

class Point:
    def __init__(
            self,
            screen,
            RASTER_SPACE,
            OORSPRONG,
            font,
            COLOR_BLACK,
            VELOCITY=0
    ):
        self.screen = screen
        self.RASTER_SPACE = RASTER_SPACE
        self.OORSPRONG = OORSPRONG
        self.font = font
        self.COLOR_BLACK = COLOR_BLACK

    def calcPointOnRaster(self, point):

        # Zorg dat het punt getekend wordt vanuit de oorsprong (0, 0)
        # y is minus, want pygame kijkt coords vanuit linksboven
        # + en - wordt - 
        # - en - wordt +
        return [
            self.OORSPRONG["x"] + point[0] * self.RASTER_SPACE,
            self.OORSPRONG["y"] - point[1] * self.RASTER_SPACE
        ]
    
    def drawPoint(self, raster_point, COLOR=(0, 0, 0)):
        # Teken de punt in de assenstelsel
        pygame.draw.circle(
            self.screen,
            COLOR,
            (raster_point[0], raster_point[1]),
            10,
            0
        )
    
    def drawNumbersCoords(self, point, raster_point, COLOR=(0, 0, 0)):
        # Teken de text waar de coords in staat e.g. (5, 7)
        coords = self.font.render(
            f"({point[0]:.4f}, {point[1]:.4f})", True, COLOR 
        )

        self.screen.blit(
            coords,
            (
                raster_point[0],
                raster_point[1] + 20
            )
        )