import pygame
import math
import sys

# Initialize Pygame
pygame.init()

# Screen parameters
WIDTH, HEIGHT = 600, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Blooming Flower Animation")

# Colors
BLACK = (0, 0, 0)
GREEN = (40, 180, 60)
PETAL_COLORS = [
    (255, 70, 70),     # Red
    (255, 200, 0),     # Yellow
    (80, 160, 255),    # Blue
    (255, 100, 200),   # Pink
    (160, 255, 80),    # Light Green
    (180, 70, 255),    # Purple
    (255, 160, 80),    # Orange
    (90, 255, 220),    # Cyan
]

CENTER_COLOR = (255, 255, 120)

# Flower parameters
NUM_PETALS = 8
STEM_HEIGHT = 180
STEM_WIDTH = 16
CENTER_RADIUS = 30
PETAL_LENGTH = 100
PETAL_WIDTH = 50

FPS = 60
clock = pygame.time.Clock()

# Animation parameters
bloom_duration = 3.0  # seconds to fully bloom
rotate_speed = 20     # degrees per second

def draw_flower(surface, center, scale, rotation):
    """Draw the flower at given scale and rotation."""
    # Draw stem
    stem_top = (center[0], center[1] + int(CENTER_RADIUS * scale))
    stem_bottom = (center[0], center[1] + int(STEM_HEIGHT * scale))
    pygame.draw.line(surface, GREEN, stem_top, stem_bottom, int(STEM_WIDTH * scale))

    # Draw petals
    for i in range(NUM_PETALS):
        angle = rotation + (360 / NUM_PETALS) * i
        rad = math.radians(angle)
        x = center[0] + math.cos(rad) * CENTER_RADIUS * scale * 0.5
        y = center[1] + math.sin(rad) * CENTER_RADIUS * scale * 0.5

        petal_rad = math.radians(angle)
        petal_center = (
            center[0] + math.cos(petal_rad) * (CENTER_RADIUS * scale + PETAL_LENGTH * 0.6 * scale),
            center[1] + math.sin(petal_rad) * (CENTER_RADIUS * scale + PETAL_LENGTH * 0.6 * scale),
        )

        # Petal shape as ellipse
        petal_rect = pygame.Rect(0, 0, PETAL_WIDTH * scale, PETAL_LENGTH * scale)
        petal_rect.center = petal_center

        # Rotate petal ellipse
        petal_surf = pygame.Surface((PETAL_WIDTH * scale, PETAL_LENGTH * scale), pygame.SRCALPHA)
        pygame.draw.ellipse(petal_surf, PETAL_COLORS[i % len(PETAL_COLORS)], petal_surf.get_rect())
        rotated_petal = pygame.transform.rotate(petal_surf, -angle)
        rot_rect = rotated_petal.get_rect(center=petal_center)
        surface.blit(rotated_petal, rot_rect)

    # Draw center
    pygame.draw.circle(surface, CENTER_COLOR, center, int(CENTER_RADIUS * scale))

def main():
    start_time = pygame.time.get_ticks()
    running = True
    while running:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        elapsed = (pygame.time.get_ticks() - start_time) / 1000.0
        # Bloom from scale 0.2 to 1.0
        scale = min(0.2 + (elapsed / bloom_duration) * 0.8, 1.0)
        # Petal rotation angle
        rotation = (elapsed * rotate_speed) % 360

        SCREEN.fill(BLACK)
        draw_flower(SCREEN, (WIDTH // 2, HEIGHT // 2 - 50), scale, rotation)
        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()