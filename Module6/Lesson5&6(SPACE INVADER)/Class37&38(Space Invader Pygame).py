import pygame
import math
import random
pygame.init()
SCREEN_WIDTH   = 800
SCREEN_HEIGHT  = 500
PLAYER_START_X = 370
PLAYER_START_Y = 380
SCREEN = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
ENEMY_START_Y_MIN = 50
ENEMY_START_Y_MAX = 150
ENEMY_SPEED_X     = 4
ENEMY_SPEED_Y     = 40
BULLET_SPEED_Y    = 10
COLLISION_DISTANCE = 27
BACKGROUND = pygame.image.load("Spaceship_Background.png")
pygame.display.set_caption("SPACE INVADER(VRISHANK GARG'S VERSION)")
ICON = pygame.image.load("ICON.png")
pygame.display.set_icon(ICON)
PLAYER_SPACESHIP = pygame.image.load("MY_SPACESHIP.png")
PLAYER_X = PLAYER_START_X
PLAYER_Y = PLAYER_START_Y
PLAYER_X_CHANGE = 0
ENEMY_IMAGE = []
ENEMY_X = []
ENEMY_Y = []
ENEMY_X_CHANGE = []
ENEMY_Y_CHANGE = []
ENEMY_COUNT = 6
for _i in range(ENEMY_COUNT):
    ENEMY_IMAGE.append(pygame.image.load("ENEMY_SPACESHIP.png"))
    ENEMY_X.append(random.randint(0,SCREEN_WIDTH-64))
    ENEMY_Y.append(random.randint(ENEMY_START_Y_MIN,ENEMY_START_Y_MAX))
    ENEMY_X_CHANGE.append(ENEMY_SPEED_X)
    ENEMY_Y_CHANGE.append(ENEMY_SPEED_Y)
