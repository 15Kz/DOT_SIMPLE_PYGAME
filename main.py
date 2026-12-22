import pygame
import random
from sys import exit

GAME_WIDTH = 512
GAME_HEIGHT = 512

pygame.init()
pygame.mixer.init()
window = pygame.display.set_mode((GAME_WIDTH, GAME_HEIGHT))
pygame.display.set_caption("DOT")
clock = pygame.time.Clock()

DOT_WIDTH = 10
DOT_HEIGHT = 10

FOOD_WIDTH = 10
FOOD_HEIGHT = 10

DOT_SPEED = 5
CELL = 32
SCORE = 0

BAD_DOT_WIDTH = 12
BAD_DOT_HEIGHT = 12

EAT_SOUND = pygame.mixer.Sound("pickupCoin.wav")
EAT_SOUND.set_volume(1)
BAD_DOT_SOUND = pygame.mixer.Sound("hitHurt.wav")
BAD_DOT_SOUND.set_volume(1)
DEATH_SOUND = pygame.mixer.Sound("explosion.wav")
DEATH_SOUND.set_volume(1)

pygame.mixer.music.load("bombinsound-retro-funky-groove-version-7-lightwight-funk-622856.mp3")
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)

FONT = pygame.font.SysFont("arial", 24)

DOT = pygame.Rect(256 - 12, 256 - 12, DOT_WIDTH, DOT_HEIGHT)
FOOD = pygame.Rect(256, 256, FOOD_WIDTH, FOOD_HEIGHT)
BAD_DOT = pygame.Rect(random.randint(0, 15) * CELL, random.randint(0, 15) * CELL, BAD_DOT_WIDTH, BAD_DOT_HEIGHT)

def Draw():
    window.fill((0, 0, 0))
    pygame.draw.rect(window, ("BLUE"), DOT)
    pygame.draw.rect(window, ("GREEN"), FOOD)
    pygame.draw.rect(window, ("RED"), BAD_DOT)
    SCORE_BOARD = FONT.render(f"Score: {SCORE}", True, "White")
    window.blit(SCORE_BOARD, (10, GAME_HEIGHT - 30))
    start = pygame.Rect(256, 256, CELL, CELL)


def PlaceFood():
    FOOD.x = random.randint(0, 15) * CELL
    FOOD.y = random.randint(0, 15) * CELL

def PlaceBadDot():
    BAD_DOT.x = random.randint(0, 15) * CELL
    BAD_DOT.y = random.randint(0, 15) * CELL



while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit
            exit()

    keys = pygame.key.get_pressed()

    if keys[pygame.K_UP] or keys[pygame.K_w]:
        DOT.y -= DOT_SPEED
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        DOT.y += DOT_SPEED
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        DOT.x -= DOT_SPEED
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        DOT.x += DOT_SPEED


    if DOT.colliderect(FOOD):
        DOT_SPEED += 1
        SCORE += 1
        EAT_SOUND.play()
        PlaceFood()

    if DOT.colliderect(BAD_DOT):
        DOT_SPEED -= 1
        SCORE -= 1
        BAD_DOT_SOUND.play()
        PlaceBadDot()

    if DOT_SPEED <= 0:
        pygame.quit()
        DEATH_SOUND.play()
        pygame.time.wait(1000)
        exit()
        print("GAMEOVER!")


    Draw()
    pygame.display.update()
    clock.tick(30)  
                
