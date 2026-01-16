"""
Ninja Frog Jump Minigame
Name: YOUR NAME
Date: YYYY-MM-DD
Description: Simple Pygame minigame with menu, frog, and saw
"""

import pygame
import random

# Initialize pygame
pygame.init()

# Create window
screen = pygame.display.set_mode((1000, 667))
pygame.display.set_caption("Ninja Frog")

clock = pygame.time.Clock()
running = True

# Game state variable
game_state = "menu"

# Load images
background_img = pygame.image.load("images/Background.jpg")
frog_img = pygame.image.load("images/idle.png")
saw_img = pygame.image.load("images/saw01.png")

# Resize frog
frog_img = pygame.transform.scale(frog_img, (96, 96))

# Frog position
frog_x = 200
frog_y = 500

# Random saw size and position
saw_size = random.randint(32, 50)
saw_img = pygame.transform.scale(saw_img, (saw_size, saw_size))
saw_x = random.randint(0, 950)
saw_y = 520

# Load font
game_font = pygame.font.Font("fonts/minecraft.ttf", 40)

# Menu text
title_text = game_font.render("NINJA FROG", True, (255, 255, 255))
start_text = game_font.render("Press SPACE to Start", True, (255, 255, 255))

while running:
    clock.tick(60)

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Start game from menu
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                game_state = "game"

    # Draw menu
    if game_state == "menu":
        screen.blit(background_img, (0, 0))
        screen.blit(title_text, (380, 200))
        screen.blit(start_text, (300, 300))

    # Draw game screen
    if game_state == "game":
        screen.blit(background_img, (0, 0))
        screen.blit(frog_img, (frog_x, frog_y))
        screen.blit(saw_img, (saw_x, saw_y))

    pygame.display.update()

pygame.quit()
