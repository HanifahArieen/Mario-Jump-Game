import pygame
import random

pygame.init()

# Layar
WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mario Jump Game")

GROUND_Y = 350

# Load gambar
player_img = pygame.image.load("mario.png").convert_alpha()
player_img = pygame.transform.scale(player_img, (80, 80))

obstacle_img = pygame.image.load("batu.png").convert_alpha()
obstacle_img = pygame.transform.scale(obstacle_img, (90, 90))

# Mask
player_mask = pygame.mask.from_surface(player_img)
obstacle_mask = pygame.mask.from_surface(obstacle_img)

# Player
player = pygame.Rect(100, GROUND_Y - 110, 80, 80)
velocity_y = 0
gravity = 1
jump_power = -15
is_jumping = False

# Obstacle
obstacle = pygame.Rect(800, GROUND_Y - 60, 90, 90)
speed = 6

# Score & Font
score = 0
font = pygame.font.SysFont(None, 40)
big_font = pygame.font.SysFont(None, 60)

clock = pygame.time.Clock()
running = True
game_started = False
game_over = False

bg_img = pygame.image.load("background.png").convert()
bg_img = pygame.transform.scale(bg_img, (WIDTH, HEIGHT))

while running:

    screen.blit(bg_img, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if not game_started:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    game_started = True

        elif not game_over:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not is_jumping:
                    velocity_y = jump_power
                    is_jumping = True

        else:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    player.y = GROUND_Y - 80
                    obstacle.x = WIDTH
                    score = 0
                    speed = 6
                    game_over = False

    if not game_started:
        title = big_font.render("MARIO JUMP GAME", True, (255, 255, 255))
        start_text = font.render("Press ENTER to Start", True, (255, 255, 0))

        screen.blit(title, (WIDTH//2 - 200, HEIGHT//2 - 50))
        screen.blit(start_text, (WIDTH//2 - 150, HEIGHT//2))

    else:
        if not game_over:
            velocity_y += gravity
            player.y += velocity_y

            if player.y >= GROUND_Y - 80:
                player.y = GROUND_Y - 80
                is_jumping = False

            obstacle.x -= speed

            if obstacle.x < -60:
                obstacle.x = WIDTH
                score += 1
                speed += 0.2

            offset = (obstacle.x - player.x, obstacle.y - player.y)
            if player_mask.overlap(obstacle_mask, offset):
                game_over = True

        screen.blit(player_img, (player.x, player.y))
        screen.blit(obstacle_img, (obstacle.x, obstacle.y))

        text = font.render(f"Score: {score}", True, (0, 0, 0))
        screen.blit(text, (WIDTH//2 - 60, 20))

        if game_over:
            over_text = big_font.render("GAME OVER", True, (255, 0, 0))
            screen.blit(over_text, (WIDTH//2 - 150, HEIGHT//2 - 50))

    pygame.display.update()
    clock.tick(60)

pygame.quit()