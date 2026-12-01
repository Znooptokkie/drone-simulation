
import pygame


class Input:
    def __init__(self, screen, font, point, velocity, simulation_running):
        self.screen = screen
        self.font = font

        self.point = point
        self.velocity = velocity
        self.simulation_running = simulation_running

        self.fields = {
            "point_x": {
                "label": "Point X",
                "value": self.point[0],
                "rect": pygame.Rect(20, 50, 150, 40)
            },
            "point_y": {
                "label": "Point Y",
                "value": self.point[1],
                "rect": pygame.Rect(190, 50, 150, 40)
            },
            "velocity_x": {
                "label": "Velocity X",
                "value": self.velocity[0],
                "rect": pygame.Rect(360, 50, 150, 40)
            },
            "velocity_y": {
                "label": "Velocity Y",
                "value": self.velocity[1],
                "rect": pygame.Rect(530, 50, 150, 40)
            }
        }

        self.stop_button = pygame.Rect(20, 130, 120, 40)
        self.start_button = pygame.Rect(150, 130, 120, 40)

        self.active_field = None
        self.input_text = ""

    def handle_event(self, event):

        if event.type == pygame.MOUSEBUTTONDOWN:

            # Stop-knop
            if self.stop_button.collidepoint(event.pos):
                self.simulation_running[0] = False
                self.active_field = None
                return

            # Start-knop
            if self.start_button.collidepoint(event.pos):
                self.simulation_running[0] = True
                self.active_field = None
                return

            self.active_field = None

            # Controleren welk invoerveld is geselecteerd
            for field_name, field in self.fields.items():

                if field["rect"].collidepoint(event.pos):
                    self.active_field = field_name
                    self.input_text = str(field["value"])

        if event.type == pygame.KEYDOWN and self.active_field:

            if event.key == pygame.K_BACKSPACE:
                self.input_text = self.input_text[:-1]

            elif event.key == pygame.K_RETURN:
                self.submit_input()

            elif event.unicode in "0123456789.-":
                self.input_text += event.unicode

    def submit_input(self):

        try:
            value = float(self.input_text)

        except ValueError:
            return

        if self.active_field == "point_x":
            self.point[0] = value

        elif self.active_field == "point_y":
            self.point[1] = value

        elif self.active_field == "velocity_x":
            self.velocity[0] = value

        elif self.active_field == "velocity_y":
            self.velocity[1] = value

        self.fields[self.active_field]["value"] = value

    def draw(self):

        for field_name, field in self.fields.items():

            rect = field["rect"]

            if field_name == self.active_field:
                color = (255, 0, 0)
            else:
                color = (150, 150, 150)

            pygame.draw.rect(self.screen, (255, 255, 255), rect)
            pygame.draw.rect(self.screen, color, rect, 2)

            if field_name == self.active_field:
                text = self.input_text
            else:
                text = str(field["value"])

            rendered_text = self.font.render(
                text, True, (0, 0, 0)
            )

            self.screen.blit(
                rendered_text,
                (rect.x + 5, rect.y + 5)
            )

            label = self.font.render(
                field["label"], True, (255, 255, 255)
            )

            self.screen.blit(
                label,
                (rect.x, rect.y - 30)
            )

        # Stop-knop
        pygame.draw.rect(
            self.screen,
            (180, 50, 50),
            self.stop_button
        )

        stop_text = self.font.render(
            "Stop", True, (255, 255, 255)
        )

        self.screen.blit(
            stop_text,
            (self.stop_button.x + 25, self.stop_button.y + 5)
        )

        # Start-knop
        pygame.draw.rect(
            self.screen,
            (50, 150, 50),
            self.start_button
        )

        start_text = self.font.render(
            "Start", True, (255, 255, 255)
        )

        self.screen.blit(
            start_text,
            (self.start_button.x + 25, self.start_button.y + 5)
        )
