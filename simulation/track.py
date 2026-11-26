
import pygame


class Track:

    def __init__(self, screen):

        self.screen = screen

        self.track_color = (0, 0, 0)
        self.background_color = (255, 255, 255)

        # Same thickness for every track section
        self.track_width = 25
        self.track_radius = self.track_width // 2

        # Create track surface
        self.track_surface = pygame.Surface(
            self.screen.get_size()
        )

        self.track_surface.fill(self.background_color)

        # Generate track points
        self.points = self.create_track_points()

        # Draw complete track
        self.draw_track_surface()

    # ---------------------------------
    # BEZIER CURVE FOR SMOOTH CORNER
    # ---------------------------------

    def bezier_curve(self, p0, p1, p2, p3, steps=60):

        points = []

        for i in range(steps + 1):

            t = i / steps
            u = 1 - t

            x = (
                u**3 * p0[0]
                + 3 * u**2 * t * p1[0]
                + 3 * u * t**2 * p2[0]
                + t**3 * p3[0]
            )

            y = (
                u**3 * p0[1]
                + 3 * u**2 * t * p1[1]
                + 3 * u * t**2 * p2[1]
                + t**3 * p3[1]
            )

            points.append(
                (round(x), round(y))
            )

        return points

    # ---------------------------------
    # CREATE TRACK POINTS
    # ---------------------------------

    def create_track_points(self):

        points = [
            (260, 680),
            (260, 370)
        ]

        # Smooth upper-left curved section
        curve = self.bezier_curve(
            (260, 370),
            (260, 300),
            (300, 260),
            (370, 260)
        )

        points.extend(curve[1:])

        # Top straight section
        points.append((1000, 280))

        # Right diagonal section
        points.append((600, 680))

        # Bottom straight section
        points.append((260, 680))

        return points

    # ---------------------------------
    # DRAW COMPLETE TRACK
    # ---------------------------------

    def draw_track_surface(self):

        # Draw all straight and curved segments
        for i in range(len(self.points) - 1):

            pygame.draw.line(
                self.track_surface,
                self.track_color,
                self.points[i],
                self.points[i + 1],
                self.track_width
            )

        # Fill every joining point
        for point in self.points:

            pygame.draw.circle(
                self.track_surface,
                self.track_color,
                point,
                self.track_radius
            )

        # Close the track
        pygame.draw.line(
            self.track_surface,
            self.track_color,
            self.points[-1],
            self.points[0],
            self.track_width
        )

        pygame.draw.circle(
            self.track_surface,
            self.track_color,
            self.points[0],
            self.track_radius
        )

    # ---------------------------------
    # DISPLAY TRACK
    # ---------------------------------

    def draw(self):

        self.screen.blit(
            self.track_surface,
            (0, 0)
        )

    # ---------------------------------
    # DETECT BLACK TRACK
    # ---------------------------------

    def is_black(self, x, y):

        if not (
            0 <= x < self.track_surface.get_width()
            and 0 <= y < self.track_surface.get_height()
        ):
            return False

        color = self.track_surface.get_at(
            (int(x), int(y))
        )

        return max(color[:3]) < 80
