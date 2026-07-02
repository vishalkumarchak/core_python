import pygame
import math
import random

# Initialize pygame
pygame.init()

# Set screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Solar System Simulation")

# Define colors
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)
BLUE = (100, 149, 237)
RED = (188, 39, 50)
GRAY = (169, 169, 169)

# Font for planet names
font = pygame.font.SysFont(None, 16)

# Generate stars
stars = [(random.randint(0, WIDTH), random.randint(0, HEIGHT)) for _ in range(200)]

# Zoom slider variables
zoom_factor = 1.0
slider_x = 100
slider_y = HEIGHT - 40
slider_width = 200
slider_height = 10
knob_radius = 8
knob_x = slider_x + int(zoom_factor * slider_width)
dragging = False

# Planet class
class Planet:
    def __init__(self, x, y, radius, color, distance, speed, angle=0):
        self.x = x
        self.y = y
        self.radius = radius
        self.color = color
        self.distance = distance
        self.speed = speed
        self.angle = angle

    def update_position(self):
        self.x = WIDTH // 2 + self.distance * zoom_factor * math.cos(self.angle)
        self.y = HEIGHT // 2 + self.distance * zoom_factor * math.sin(self.angle)
        self.angle += self.speed

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.radius)

    def draw_orbit(self, screen):
        if self.distance > 0:
            pygame.draw.circle(screen, WHITE, (WIDTH // 2, HEIGHT // 2), int(self.distance * zoom_factor), 1)

    def draw_name(self, screen, name):
        label = font.render(name, True, WHITE)
        screen.blit(label, (int(self.x + self.radius + 5), int(self.y)))

# Moon class
class Moon:
    def __init__(self, planet, radius, distance, speed):
        self.planet = planet
        self.radius = radius
        self.distance = distance
        self.speed = speed
        self.angle = 0
        self.x = 0
        self.y = 0

    def update_position(self):
        self.x = self.planet.x + self.distance * math.cos(self.angle)
        self.y = self.planet.y + self.distance * math.sin(self.angle)
        self.angle += self.speed

    def draw(self, screen):
        pygame.draw.circle(screen, WHITE, (int(self.x), int(self.y)), self.radius)

# Create Sun and planets
sun = Planet(WIDTH // 2, HEIGHT // 2, 30, YELLOW, 0, 0)
mercury = Planet(0, 0, 5, GRAY, 50, 0.05, angle=0)
venus = Planet(0, 0, 8, WHITE, 80, 0.03, angle=math.pi/4)
earth = Planet(0, 0, 10, BLUE, 120, 0.02, angle=math.pi/2)
mars = Planet(0, 0, 7, RED, 160, 0.015, angle=math.pi)

# Add Earth's Moon
moon = Moon(earth, radius=3, distance=20, speed=0.08)

planets = [
    (mercury, "Mercury"),
    (venus, "Venus"),
    (earth, "Earth"),
    (mars, "Mars")
]

# Game loop
running = True
clock = pygame.time.Clock()

while running:
    screen.fill(BLACK)

    # Draw stars
    for star in stars:
        pygame.draw.circle(screen, WHITE, star, 1)

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if abs(event.pos[0] - knob_x) <= knob_radius and abs(event.pos[1] - slider_y) <= knob_radius:
                dragging = True
        elif event.type == pygame.MOUSEBUTTONUP:
            dragging = False
        elif event.type == pygame.MOUSEMOTION and dragging:
            knob_x = min(max(event.pos[0], slider_x), slider_x + slider_width)
            zoom_factor = (knob_x - slider_x) / slider_width
            zoom_factor = max(0.2, min(zoom_factor, 2.0))  # Clamp zoom between 0.2 and 2.0

    # Draw Sun
    sun.draw(screen)

    # Update and draw planets
    for planet, name in planets:
        planet.draw_orbit(screen)
        planet.update_position()
        planet.draw(screen)
        planet.draw_name(screen, name)

    # Update and draw moon
    moon.update_position()
    moon.draw(screen)

    # Draw zoom slider
    pygame.draw.rect(screen, WHITE, (slider_x, slider_y, slider_width, slider_height), 2)
    pygame.draw.circle(screen, RED, (knob_x, slider_y + slider_height // 2), knob_radius)
    label = font.render("Zoom", True, WHITE)
    screen.blit(label, (slider_x + slider_width + 10, slider_y - 5))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
