
import math
import random
import pygame

pygame.init()

Screen = pygame.display.set_mode((800, 500))
pygame.display.set_caption("Add more Sprites")

Background = pygame.image.load("background.png")
PlayerImg = pygame.image.load("player.png")
EnemyImg = pygame.image.load("enemy.png")

Font = pygame.font.Font("freesansbold.ttf", 32)

# Player
PlayerX = 370
PlayerY = 380
PlayerX_Change = 0
PlayerY_Change = 0
Score = 0

# TODO 1: Make 7 enemies
Num_Of_Enemies = 7

EnemyX = []
EnemyY = []

for I in range(Num_Of_Enemies):
    EnemyX.append(random.randint(0, 736))
    EnemyY.append(random.randint(50, 400))


# TODO 2: Collision Function
def IsCollision(X1, Y1, X2, Y2):
    Distance = math.sqrt((X1 - X2) ** 2 + (Y1 - Y2) ** 2)

    if Distance < 40:
        return True
    else:
        return False


Running = True

while Running:

    Screen.blit(Background, (0, 0))

    for Event in pygame.event.get():

        if Event.type == pygame.QUIT:
            Running = False

        # TODO 3: Keyboard Controls
        if Event.type == pygame.KEYDOWN:

            if Event.key == pygame.K_LEFT:
                PlayerX_Change = -5

            if Event.key == pygame.K_RIGHT:
                PlayerX_Change = 5

            if Event.key == pygame.K_UP:
                PlayerY_Change = -5

            if Event.key == pygame.K_DOWN:
                PlayerY_Change = 5

        if Event.type == pygame.KEYUP:
            PlayerX_Change = 0
            PlayerY_Change = 0

    # TODO 4: Move Player
    PlayerX = PlayerX + PlayerX_Change
    PlayerY = PlayerY + PlayerY_Change

    # Keep Player Inside Window
    if PlayerX < 0:
        PlayerX = 0

    if PlayerX > 736:
        PlayerX = 736

    if PlayerY < 0:
        PlayerY = 0

    if PlayerY > 436:
        PlayerY = 436

    # TODO 5: Check Enemies and Collisions
    for I in range(Num_Of_Enemies):

        if IsCollision(PlayerX, PlayerY, EnemyX[I], EnemyY[I]):

            Score = Score + 1

            EnemyX[I] = random.randint(0, 736)
            EnemyY[I] = random.randint(50, 400)

        Screen.blit(EnemyImg, (EnemyX[I], EnemyY[I]))

    # Draw Player
    Screen.blit(PlayerImg, (PlayerX, PlayerY))

    # Display Score
    Screen.blit(Font.render("Score : " + str(Score), True, (255, 255, 255)), (10, 10))

    pygame.display.update()

pygame.quit()
