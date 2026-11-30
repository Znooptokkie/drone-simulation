import pygame


class Raster:
    def __init__(
        self,
        screen,
        font,
        WIDTH,
        HEIGHT,
        OORSPRONG,
        COLOR_BLACK,
        COLOR_GREY,
        COLOR_LIGHTGREY,
        RASTER_SPACE,
        RASTER_LINE_SIZE
    ):
        self.screen = screen
        self.font = font
        self.WIDTH = WIDTH
        self.HEIGHT = HEIGHT
        self.OORSPRONG = OORSPRONG
        self.COLOR_BLACK = COLOR_BLACK
        self.COLOR_GREY = COLOR_GREY
        self.COLOR_LIGHTGREY = COLOR_LIGHTGREY
        self.RASTER_SPACE = RASTER_SPACE
        self.RASTER_LINE_SIZE = RASTER_LINE_SIZE

    def drawRasterLines(self):
        pygame.draw.line(
            self.screen,
            self.COLOR_BLACK,
            (self.WIDTH / 2, 0),
            (self.WIDTH / 2, self.HEIGHT),
            4
        )

        pygame.draw.line(
            self.screen,
            self.COLOR_BLACK,
            (0, self.HEIGHT / 2),
            (self.WIDTH, self.HEIGHT / 2),
            4
        )

        space = self.RASTER_SPACE
        while space != self.WIDTH:
            # Kleine raster uitsparringen (x-as)
            pygame.draw.line(
                self.screen,
                self.COLOR_GREY,
                (space, self.HEIGHT / 2 - self.RASTER_LINE_SIZE),
                (space, self.HEIGHT / 2 + self.RASTER_LINE_SIZE),
                4
            )

            # Kleine raster uitsparringen (y-as)
            pygame.draw.line(
                self.screen,
                self.COLOR_GREY,
                (self.WIDTH / 2 - self.RASTER_LINE_SIZE, space),
                (self.WIDTH / 2 + self.RASTER_LINE_SIZE, space),
                4
            )

            # Volledige raster lijnen achtergrond (verticaal)
            pygame.draw.line(
                self.screen,
                self.COLOR_LIGHTGREY,
                (space, 0),
                (space, self.HEIGHT),
            )

            # Volledige raster lijnen achtergrond (horizontaal)
            pygame.draw.line(
                self.screen,
                self.COLOR_LIGHTGREY,
                (0, space),
                (self.WIDTH, space),
            )

            space += self.RASTER_SPACE

    def drawRasterNumbers(self):
        for n in range(4):
            raster_space = self.RASTER_SPACE
            raster_number = 1

            while raster_number != 20:
                # Teken alle positieve nummers op de x-as
                if n == 0:
                    text_numbers = self.font.render(
                        f"{raster_number}", True, self.COLOR_BLACK
                    )
                    self.screen.blit(
                        text_numbers,
                        (
                            self.OORSPRONG["x"] + raster_space - 10,
                            self.OORSPRONG["y"] - 50
                        )
                    )

                # Teken alle negatieve nummers op de x-as
                elif n == 1:
                    text_numbers = self.font.render(
                        f"-{raster_number}", True, self.COLOR_BLACK
                    )
                    self.screen.blit(
                        text_numbers,
                        (
                            self.OORSPRONG["x"] - raster_space - 20,
                            self.OORSPRONG["y"] - 50
                        )
                    )

                # Teken alle positieve nummers op de y-as
                elif n == 2:
                    text_numbers = self.font.render(
                        f"{raster_number}", True, self.COLOR_BLACK
                    )
                    self.screen.blit(
                        text_numbers,
                        (
                            self.OORSPRONG["x"] + 20,
                            self.OORSPRONG["y"] - raster_space - 20
                        )
                    )

                # Teken alle negatieve nummers op de y-as
                else:
                    text_numbers = self.font.render(
                        f"-{raster_number}", True, self.COLOR_BLACK
                    )
                    self.screen.blit(
                        text_numbers,
                        (
                            self.OORSPRONG["x"] + 20,
                            self.OORSPRONG["y"] + raster_space - 20
                        )
                    )

                raster_number += 1
                raster_space += self.RASTER_SPACE