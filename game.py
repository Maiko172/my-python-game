import pygame
import random

# Initialize pygame
pygame.init()

# Create game window
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Catch the Ball!")

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Player (rectangle at bottom)
player_x = 350
player_y = 550
player_width = 100
player_height = 20

# Ball
ball_x = random.randint(0, 800)
ball_y = 0
ball_radius = 15
ball_speed = 5

# Score
score = 0
font = pygame.font.Font(None, 36)

# Game loop
clock = pygame.time.Clock()
running = True

while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    # Move player with arrow keys
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= 8
    if keys[pygame.K_RIGHT] and player_x < 700:
        player_x += 8
    
    # Move ball down
    ball_y += ball_speed
    
    # Check if ball is caught
    if (ball_y + ball_radius >= player_y and 
        ball_x >= player_x and 
        ball_x <= player_x + player_width):
        score += 1
        ball_x = random.randint(0, 800)
        ball_y = 0
    
    # Reset ball if missed
    if ball_y > 600:
        ball_x = random.randint(0, 800)
        ball_y = 0
    
    # Draw everything
    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, (player_x, player_y, player_width, player_height))
    pygame.draw.circle(screen, RED, (ball_x, ball_y), ball_radius)
    
    # Draw score
    score_text = font.render(f"Score: {score}", True, (0, 0, 0))
    screen.blit(score_text, (10, 10))
    
    # Update display
    pygame.display.flip()
    clock.tick(60)

pygame.quit()