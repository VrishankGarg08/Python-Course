import pygame
import math
import random
pygame.init()
SCREEN_WIDTH   = 1000
SCREEN_HEIGHT  = 800 
PLAYER_START_X = 370
PLAYER_START_Y = 380
SCREEN = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
ENEMY_START_Y_MIN  = 50
ENEMY_START_Y_MAX  = 150
ENEMY_SPEED_X      = 4
ENEMY_SPEED_Y      = 40
BULLET_SPEED_Y     = 10
COLLISION_DISTANCE = 27
BACKGROUND = pygame.transform.scale(pygame.image.load("SPACESHIP_BACKGROUND.png"),(SCREEN_WIDTH,SCREEN_HEIGHT))
pygame.display.set_caption("SPACE INVADER")
ICON = pygame.image.load("ICON.png")
pygame.display.set_icon(ICON)
PLAYER_SPACESHIP = pygame.transform.scale(pygame.image.load("MY_SPACESHIP.png"),(100,100))
PLAYER_X = PLAYER_START_X
PLAYER_Y = PLAYER_START_Y
PLAYER_X_CHANGE = 0
ENEMY_IMAGE = []
ENEMY_X = []
ENEMY_Y = []
ENEMY_X_CHANGE = []
ENEMY_Y_CHANGE = []
ENEMY_COUNT = 6
for _i in range(ENEMY_COUNT): # _i = THROW AWAY VARIABLE
    ENEMY_IMAGE.append(pygame.transform.scale(pygame.image.load("ENEMY_SPACESHIP.png"),(60,60)))  
    ENEMY_X.append(random.randint(0,SCREEN_WIDTH-50))
    ENEMY_Y.append(random.randint(ENEMY_START_Y_MIN,ENEMY_START_Y_MAX))
    ENEMY_X_CHANGE.append(ENEMY_SPEED_X)
    ENEMY_Y_CHANGE.append(ENEMY_SPEED_Y)
BULLET_IMAGE = pygame.transform.scale(pygame.image.load("BULLET.png"),(70,70))
BULLET_X = 0
BULLET_Y = PLAYER_START_Y
BULLET_X_CHANGE = 0
BULLET_Y_CHANGE = BULLET_SPEED_Y
BULLET_STATE = "ready"
SCORE_VALUE = 0
FONT = pygame.font.SysFont("Comic Sans MS",32)
TEXT_X = 10
TEXT_Y = 10
OVER_FONT = pygame.font.SysFont("Comic Sans MS",64)
def SHOW_SCORE(x,y):
    SCORE = FONT.render("SCORE : " + str(SCORE_VALUE),True,(255,255,255))
    SCREEN.blit(SCORE,(x,y))
def GAME_OVER_TEXT():
    OVER_TEXT = FONT.render("GAME OVER!",True,(255,255,255))
    SCREEN.blit(OVER_TEXT,(450,350))
def Player(x,y):
    SCREEN.blit(PLAYER_SPACESHIP,(x,y))
def Enemy(x,y,i):
    SCREEN.blit(ENEMY_IMAGE[i],(x,y))
def fire_bullet(x,y):
    global BULLET_STATE
    BULLET_STATE = "fire"
    SCREEN.blit(BULLET_IMAGE,(x + 16 ,y + 10))
def IS_COLLISION(ENEMY_X,ENEMY_Y,BULLET_X,BULLET_Y):
    DISTANCE = math.sqrt((ENEMY_X-BULLET_X)**2 + (ENEMY_Y - BULLET_Y)**2)
    return DISTANCE < COLLISION_DISTANCE
RUNNING = True
while RUNNING:
    SCREEN.fill((0,0,0))
    SCREEN.blit(BACKGROUND,(0,0)   )
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            RUNNING = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a:
                PLAYER_X_CHANGE = -5
            if event.key == pygame.K_d:
                PLAYER_X_CHANGE = 5
            if event.key == pygame.K_SPACE and BULLET_STATE == "ready":
                BULLET_X = PLAYER_X
                fire_bullet(BULLET_X,BULLET_Y)
        if event.type == pygame.KEYUP and event.key in [pygame.K_a,pygame.K_d]:
            PLAYER_X_CHANGE = 0
    PLAYER_X += PLAYER_X_CHANGE
    PLAYER_X = max(0,min( PLAYER_X,SCREEN_WIDTH- 64 ))
    for i in range(ENEMY_COUNT):
        if ENEMY_Y[i] > 340 :
            for j in range(ENEMY_COUNT):
                ENEMY_Y[j] = 2000
            GAME_OVER_TEXT()
            break
        ENEMY_X[i] += ENEMY_X_CHANGE[i]
        if ENEMY_X[i] <= 0 or ENEMY_X[i] >= SCREEN_WIDTH -16:
            ENEMY_X_CHANGE[i] *= -1
            ENEMY_Y[i] += ENEMY_Y_CHANGE[i] 
        if IS_COLLISION(ENEMY_X[i],ENEMY_Y[i],BULLET_X,BULLET_Y):
            BULLET_Y = PLAYER_START_Y
            BULLET_STATE = "ready" 
            SCORE_VALUE += 1
            ENEMY_X[i] = random.randint(0,SCREEN_WIDTH - 50)
            ENEMY_Y[i] = random.randint(ENEMY_START_Y_MIN,ENEMY_START_Y_MAX)
        Enemy(ENEMY_X[i],ENEMY_Y[i],i)
    if BULLET_Y <= 0 :
        BULLET_Y = PLAYER_START_Y
        BULLET_STATE = "ready"
    elif BULLET_STATE == "fire":
        fire_bullet(BULLET_X,BULLET_Y) 
        BULLET_Y -= BULLET_Y_CHANGE
    Player(PLAYER_X,PLAYER_Y)
    SHOW_SCORE(TEXT_X,TEXT_Y)
    pygame.display.update()
