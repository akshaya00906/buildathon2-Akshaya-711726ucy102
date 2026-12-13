import pygame
import random
import sys

# ---------- Setup ----------
pygame.init()
WIDTH, HEIGHT = 640, 480
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Treasure Hunt")
clock = pygame.time.Clock()

BG_COLOR = (20, 30, 50)
PLAYER_COLOR = (0, 200, 100)
GOLD = (255, 215, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

font = pygame.font.SysFont(None, 30)
big_font = pygame.font.SysFont(None, 60)

PLAYER_SPEED = 5

# ---------- Game Variables ----------
player = pygame.Rect(WIDTH // 2 - 25, HEIGHT - 80, 50, 50)
score = 0
treasures = []
lives = 3
timer = 0
treasures_found = 0

def reset_game():
    """Set every game variable back to its starting value."""
    global player, score, treasures, lives, timer, treasures_found

    player = pygame.Rect(WIDTH // 2 - 25, HEIGHT - 80, 50, 50)
    score = 0
    treasures = []
    lives = 3
    timer = 0
    treasures_found = 0

    # Spawn 5 treasures at random places
    for _ in range(5):
        x = random.randint(0, WIDTH - 30)
        y = random.randint(0, HEIGHT - 100)
        treasures.append(pygame.Rect(x, y, 30, 30))

def draw_text(text, font, color, center):
    surface = font.render(text, True, color)
    rect = surface.get_rect(center=center)
    screen.blit(surface, rect)

reset_game()
state = "start"
running = True

# ---------- Game Loop ----------
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if state == "start":
                reset_game()
                state = "playing"
            elif state == "game_over":
                reset_game()
                state = "playing"

    # ---------- Update ----------
    if state == "playing":
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player.x += PLAYER_SPEED
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            player.y -= PLAYER_SPEED
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            player.y += PLAYER_SPEED

        # Stay inside window
        player.x = max(0, min(WIDTH - player.width, player.x))
        player.y = max(0, min(HEIGHT - player.height, player.y))

        # CHANGE 1: Collision - collect treasure
        for t in treasures[:]:
            if player.colliderect(t):
                treasures.remove(t)
                score += 10
                treasures_found += 1

        # CHANGE 2: Win rule
        if treasures_found == 5:
            state = "game_over"

    # ---------- Draw ----------
    screen.fill(BG_COLOR)

    if state == "start":
        draw_text("Treasure Hunt", big_font, GOLD, (WIDTH // 2, HEIGHT // 2 - 40))
        draw_text("Use Arrow Keys / WASD to move", font, WHITE, (WIDTH // 2, HEIGHT // 2 + 20))
        draw_text("Find all 5 treasures!", font, WHITE, (WIDTH // 2, HEIGHT // 2 + 50))
        draw_text("Press SPACE to start", font, WHITE, (WIDTH // 2, HEIGHT // 2 + 90))

    elif state == "playing":
        pygame.draw.rect(screen, PLAYER_COLOR, player, border_radius=8)
        # CHANGE 3: Draw treasures
        for t in treasures:
            pygame.draw.rect(screen, GOLD, t, border_radius=5)
        screen.blit(font.render(f"Score: {score}  Treasures: {treasures_found}/5", True, WHITE), (10, 10))

    elif state == "game_over":
        if treasures_found == 5:
            draw_text("YOU FOUND ALL TREASURES!", big_font, GOLD, (WIDTH // 2, HEIGHT // 2 - 20))
        else:
            draw_text("Game Over", big_font, WHITE, (WIDTH // 2, HEIGHT // 2 - 20))
        draw_text(f"Final Score: {score}", font, WHITE, (WIDTH // 2, HEIGHT // 2 + 30))
        draw_text("Press SPACE to play again", font, WHITE, (WIDTH // 2, HEIGHT // 2 + 70))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()