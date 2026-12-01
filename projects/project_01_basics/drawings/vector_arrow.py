import pygame
import math

class VectorArrow:
    def __init__(self, screen):
        self.screen = screen

    def draw_arrow(self, start, end):
        # De richting waar de pijl naartoe wijst
        delta_x = end[0] - start[0]
        delta_y = end[1] - start[1]
        theta = math.atan2(delta_y, delta_x)

        # Bereken de nieuwe x- en y-coordinaten
        # Ga ietsjes terug de pijl in om te beginnen met de punt te tekenen
        new_x = (end[0]) - 15 * math.cos(theta)
        new_y = (end[1]) - 15 * math.sin(theta)
        
        # Graden omzetten naar radialen (90 = pi / 2)
        haakse_hoek = 90 * (math.pi / 180)
        new_theta_first = theta + haakse_hoek
        new_theta_second = theta - haakse_hoek

        # Eerste uitsparring van de punt van de pijl
        eerste_uitsparring_x = 15 * math.cos(new_theta_first) + new_x
        eerste_uitsparring_y = 15 * math.sin(new_theta_first) + new_y

        # Tweede uitsparring van de punt van de pijl
        tweede_uitsparring_x = 15 * math.cos(new_theta_second) + new_x
        tweede_uitsparring_y = 15 * math.sin(new_theta_second) + new_y
        

        points = [
            (start[0], start[1]),
            (new_x, new_y),
            (eerste_uitsparring_x, eerste_uitsparring_y),
            (end[0], end[1]),
            (tweede_uitsparring_x, tweede_uitsparring_y),
            (new_x, new_y)
        ]

        pygame.draw.polygon(
            self.screen,
            (0, 0, 0),
            points,
             6
        )