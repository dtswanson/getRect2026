import pygame

#Define some colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
PURPLE = (255, 0, 255)
BROWN = (139, 69, 19)
ORANGE = (255, 165, 0)
DARK_BLUE = (0, 0, 139)
TRANSPARENT_BLUE = (0, 0, 255, 128)

# Initialize Pygame
pygame.init()

# Set up display
screen = pygame.display.set_mode((800, 600))

# Var for Rect Start, Size, and Drawing
start = (0,0)
size = (0,0)
drawing = False
rect_list = []

# Main loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            start = event.pos
            drawing = True
        elif event.type == pygame.MOUSEBUTTONUP:
            end = event.pos
            size = (end[0] - start[0], end[1] - start[1])
            rect_list.append((start, size))
            drawing = False
        elif event.type == pygame.MOUSEMOTION and drawing:
            end = event.pos
            size = (end[0] - start[0], end[1] - start[1])
#Draw the screen
    screen.fill(GREEN)
    for rect in rect_list:
        pygame.draw.rect(screen, TRANSPARENT_BLUE, pygame.Rect(rect[0], rect[1]), 2)
    if drawing:
        pygame.draw.rect(screen, TRANSPARENT_BLUE, pygame.Rect(start, size), 2)
    pygame.display.update()
# Quit Pygame
pygame.quit()