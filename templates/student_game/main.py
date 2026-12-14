import pygame
import random

pygame.init()

width, height = 480, 640

screen = pygame.display.set_mode(
    (width, height),
    pygame.FULLSCREEN | pygame.SCALED,
    display=min(2, pygame.display.get_num_displays() - 1)
)

pygame.mouse.set_visible(False)

clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

player = pygame.Rect(220, 300, 30, 30)
coin = pygame.Rect(100, 100, 20, 20)

score = 0
speed = 5
running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_w]:
        player.y -= speed

    if keys[pygame.K_s]:
        player.y += speed

    if keys[pygame.K_a]:
        player.x -= speed

    if keys[pygame.K_d]:
        player.x += speed

    player.clamp_ip(screen.get_rect())

    if player.colliderect(coin):
        score += 1
        coin.x = random.randint(0, width - coin.width)
        coin.y = random.randint(50, height - coin.height)

    screen.fill((18, 12, 29))

    pygame.draw.rect(screen, (150, 90, 220), player)
    pygame.draw.circle(screen, (255, 207, 75), coin.center, 10)

    text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(text, (15, 15))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
