import pygame
import random
import sys

pygame.init()
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sami Ullah - Car Race")
clock = pygame.time.Clock()

# Colors
WHITE = (255,255,255)
RED = (255,0,0)
GRAY = (100,100,100)
BLACK = (0,0,0)
ROAD = (50,50,50)

car_x = WIDTH//2 - 20
car_y = HEIGHT - 100
car_speed = 5

enemies = []
score = 0
font = pygame.font.Font(None, 30)

def create_enemy():
    x = random.randint(50, WIDTH-70)
    y = -100
    return [x, y]

# Game Loop
running = True
while running:
    screen.fill(GRAY)
    # Road
    pygame.draw.rect(screen, ROAD, (40, 0, WIDTH-80, HEIGHT))
    pygame.draw.line(screen, WHITE, (WIDTH//2, 0), (WIDTH//2, HEIGHT), 2)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and car_x > 50:
        car_x -= car_speed
    if keys[pygame.K_RIGHT] and car_x < WIDTH-90:
        car_x += car_speed
    if keys[pygame.K_UP] and car_y > 0:
        car_y -= car_speed
    if keys[pygame.K_DOWN] and car_y < HEIGHT-80:
        car_y += car_speed

    # Spawn enemies
    if random.randint(1, 40) == 1:
        enemies.append(create_enemy())

    # Move enemies
    for e in enemies[:]:
        e[1] += 4 + score//10
        pygame.draw.rect(screen, RED, (e[0], e[1], 40, 70))
        if e[1] > HEIGHT:
            enemies.remove(e)
            score += 1
        # Collision
        if car_x < e[0]+40 and car_x+40 > e[0] and car_y < e[1]+70 and car_y+70 > e[1]:
            print(f"Game Over! Score: {score}")
            running = False

    # Draw player car (Blue)
    pygame.draw.rect(screen, (0, 100, 255), (car_x, car_y, 40, 70))

    # Score
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (10, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()