import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 640, 480
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Two Rectangles - One Moves")

WHITE = (255, 255, 255)
BLUE = (0, 100, 255)
RED = (255, 50, 50)

player = pygame.Rect(100, 100, 60, 60)
PLAYER_SPEED = 5

static_rect = pygame.Rect(300, 200, 100, 80)

clock = pygame.time.Clock()

def main():
    while True:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT]:
            player.x += PLAYER_SPEED
        if keys[pygame.K_UP]:
            player.y -= PLAYER_SPEED
        if keys[pygame.K_DOWN]:
            player.y += PLAYER_SPEED

        WIN.fill(WHITE)
        pygame.draw.rect(WIN, BLUE, player)
        pygame.draw.rect(WIN, RED, static_rect)

        pygame.display.update()

if __name__ == "__main__":
    main()
