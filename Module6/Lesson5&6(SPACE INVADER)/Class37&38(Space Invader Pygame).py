import pygame
import math
import random
pygame.init()
SCREEN_WIDTH  = 800
SCREEN_HEIGHT = 500
PLAYER_START_X = 370
PLAYER_START_Y = 380
SCREEN = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
ENEMY_START_Y_MIN = 50
ENEMY_START_Y_MAX = 150
ENEMY_SPEED_X = 4
ENEMY_SPEED_Y = 40
BULLET_SPEED_Y = 10
COLLISION_DISTANCE = 27
BACKGROUND = pygame.image.load("Spaceship_Background.png")
pygame.display.set_caption("SPACE INVADER (VRISHANK GARG'S VERSION)")
