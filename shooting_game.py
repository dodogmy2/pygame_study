import pygame
import random
import sys

pygame.init()

# 화면 설정
WIDTH = 600
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("우주선 슈팅 게임")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

# 색상
WHITE = (255, 255, 255)
BLUE = (0, 150, 255)
RED = (255, 50, 50)
BLACK = (0, 0, 0)

# 우주선
player = pygame.Rect(275, 600, 50, 50)
player_speed = 6

# 총알
bullets = []

# 적
enemies = []

for i in range(5):
    enemy = pygame.Rect(
        random.randint(0, 550),
        random.randint(-700, -50),
        40, 40
    )
    enemies.append(enemy)

score = 0
running = True

while running:

    clock.tick(60)

    # 이벤트
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bullet = pygame.Rect(
                    player.centerx - 5,
                    player.top,
                    10, 20
                )
                bullets.append(bullet)

    # 키보드 이동
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player.x -= player_speed

    if keys[pygame.K_RIGHT]:
        player.x += player_speed

    if keys[pygame.K_UP]:
        player.y -= player_speed

    if keys[pygame.K_DOWN]:
        player.y += player_speed

    # 화면 밖으로 나가지 않기
    player.clamp_ip(screen.get_rect())

    # 총알 이동
    for bullet in bullets[:]:
        bullet.y -= 10

        if bullet.bottom < 0:
            bullets.remove(bullet)

    # 적 이동
    for enemy in enemies:
        enemy.y += 3

        if enemy.top > HEIGHT:
            enemy.x = random.randint(0, 560)
            enemy.y = random.randint(-200, -40)

    # 충돌 검사
    for bullet in bullets[:]:
        for enemy in enemies[:]:
            if bullet.colliderect(enemy):
                bullets.remove(bullet)
                enemy.x = random.randint(0, 560)
                enemy.y = random.randint(-300, -50)
                score += 10
                break

    # 화면 그리기
    screen.fill(BLACK)

    # 우주선
    pygame.draw.rect(screen, BLUE, player)

    # 총알
    for bullet in bullets:
        pygame.draw.rect(screen, WHITE, bullet)

    # 적
    for enemy in enemies:
        pygame.draw.rect(screen, RED, enemy)

    # 점수
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (10, 10))

    pygame.display.update()

pygame.quit()
sys.exit()