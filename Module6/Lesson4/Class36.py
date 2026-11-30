# Let's Level Up The Game 
import pygame
import random
pygame.init()
SCREEN_WIDTH  = 700
SCREEN_HEIGHT = 600
SCREEN = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
FONT = pygame.font.SysFont("Comic Sans MS",72)
pygame.display.set_caption("SPRITE COLLISION")
class Sprite(pygame.sprite.Sprite):
    def __init__(self,color,height,width):
        super().__init__()
        self.image = pygame.Surface([width,height])
        self.image.fill(pygame.Color("blue"))
        pygame.draw.rect(self.image,color,pygame.Rect(0,0,width,height))
        self.rect = self.image.get_rect()
    def Move(self,x_change,y_change):
        self.rect.x = max(min(self.rect.x + x_change,SCREEN_WIDTH - self.rect.width),0)
        self.rect.y = max(min(self.rect.y + y_change,SCREEN_HEIGHT - self.rect.height),0)
ALL_SPRITES = pygame.sprite.Group()
SP1 = Sprite(pygame.Color("black"),20,30)
SP1.rect.x,SP1.rect.y = random.randint(0,SCREEN_WIDTH -SP1.rect.width),random.randint(0,SCREEN_HEIGHT -SP1.rect.height)
ALL_SPRITES.add(SP1)
SP2 = Sprite(pygame.Color("white"),20,30)
SP2.rect.x,SP2.rect.y = random.randint(0,SCREEN_WIDTH -SP2.rect.width),random.randint(0,SCREEN_HEIGHT -SP2.rect.height)
ALL_SPRITES.add(SP2)
Running,Won = True,False
CLOCK = pygame.time.Clock()
while Running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_q):
            Running = False
    if not Won : 
        KEYS = pygame.key.get_pressed()
        x_change = (KEYS[pygame.K_RIGHT]-KEYS[pygame.K_LEFT]) * 5 
        y_change = (KEYS[pygame.K_DOWN]-KEYS[pygame.K_UP]) * 5 
        SP1.Move(x_change,y_change)
        if SP1.rect.colliderect(SP2.rect):
            ALL_SPRITES.remove(SP2)
            Won = True
    SCREEN.fill(pygame.Color("orange"))
    ALL_SPRITES.draw(SCREEN)
    if Won :
        Win_Text = FONT.render("VRISHANK WIN'S",True,pygame.Color("red"))
        SCREEN.blit(Win_Text,((SCREEN_WIDTH - Win_Text.get_width())// 2 ,
        (SCREEN_HEIGHT - Win_Text.get_height())// 2))
    pygame.display.flip()
    CLOCK.tick(90)
pygame.quit()