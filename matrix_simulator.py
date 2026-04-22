import pygame
import requests
from io import BytesIO
from espn_api import GSW_LOGO, get_warriors_name

response = requests.get(GSW_LOGO)
print(response)


class MatrixSimulator:
    def __init__(self, width=64, height=32, scale=10):
        """"Create a display simulator"""
        self.width = width
        self.height = height
        self.scale = scale


        # Initialize the display
        pygame.init()

        # Create a window scaled up for visibility
        self.screen = pygame.display.set_mode(
            (width * scale, height * scale)
        )

        pygame.display.set_caption("MatrixPortal M4 - 64x32 Simulator")

    def update(self):
        """Refresh the window to show the drawn pixels."""
        pygame.display.flip()

    def clear(self, color=(0, 0, 0)):
        """Clear the screen."""
        self.screen.fill(color)

    def draw_logo_from_url(self, url: str):
        """Download an image and draw it scaled to the matrix size."""
        try:
            response = requests.get(url, timeout=5)
            response.raise_for_status()

            # Load image into pygame
            image_file = BytesIO(response.content)
            logo = pygame.image.load(image_file).convert_alpha()

            # Scale logo to the matrix pixel size * scale (window size)
            size = min(self.width * self.scale, self.height * self.scale) // 2
            target_size = (size, size)
            logo = pygame.transform.smoothscale(logo, target_size)

            # Draw it
            self.screen.blit(logo, (250, 100))
            return True

        except Exception as e:
            print("Failed to load logo:", e)
            return False


def no_game_right_now() -> bool:
    """
    Placeholder:
    Replace this with your ESPN logic.
    Return True if there is NO live/upcoming game you want to show.
    """
    return True




if __name__ == "__main__":
    matrix = MatrixSimulator()
    # matrix.draw_pixel(10, 5, (255, 0, 0))  # Draw one red pixel

    matrix.clear()
    matrix.draw_logo_from_url(GSW_LOGO)
    matrix.update()

    # Keep the window open until closed
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False




