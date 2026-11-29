# Adding Sprite
# Sprite : It is a Charactar or A Game Object That Has A Position And Image On The Screen..
# USEREVENT : It Is Everything the user does. 
import pygame 
import random 
pygame.init()
Color_Change_Event = pygame.USEREVENT + 1 
Background_Change_Event = pygame.USEREVENT + 2
SCREEN = pygame.display.set_mode((500,400))
pygame.display.set_caption("Boundary Sprite")
BLUE   = pygame.Color('blue')
YELLOW = pygame.Color("yellow")
ORANGE = pygame.Color('orange')
RED    = pygame.Color('red')
WHITE  = pygame.Color("white")
BLACK  = pygame.Color('black')
GREEN  = pygame.Color('green')
class Sprite(pygame.sprite.Sprite) :
    def __init__(self,color,height,width):
        super().__init__()
        self.image = pygame.Surface([width,height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.velocity = [random.choice([-1,1]),random.choice([-1,1])] # Velocity = Speed
    def update(self):
        self.rect.move_ip(self.velocity)  #ip = in place
        Boundary_Hit = False
        if self.rect.left <= 0 or self.rect.right >= 500 :
            self.velocity[0] = -self.velocity[0]
            Boundary_Hit = True
        if self.rect.top <= 0 or self.rect.bottom >= 400 :
            self.velocity[1] = -self.velocity[1]
            Boundary_Hit = True
        if Boundary_Hit :
            pygame.event.post(pygame.event.Event(Color_Change_Event))
            pygame.event.post(pygame.event.Event(Background_Change_Event))
    def Color_Change(self):
        self.image.fill(random.choice([ORANGE,YELLOW,BLUE,RED]))
def Change_Background_Color():
        global bg_color 
        bg_color = random.choice([BLACK,WHITE,GREEN])
Sprites_list = pygame.sprite.Group()
SP1 = Sprite(YELLOW,20,30)
SP1.rect.x = random.randint(0,480)
SP1.rect.y = random.randint(0,370)
Sprites_list.add(SP1)
bg_color = BLACK
SCREEN.fill(bg_color)
Exit = False
clock = pygame.time.Clock()
while not Exit :
    for event in pygame.event.get():
        if event.type == pygame.QUIT :
            Exit = True
        elif event.type == Color_Change_Event :
            SP1.Color_Change()
        elif event.type == Background_Change_Event:
            Change_Background_Color()
    Sprites_list.update()
    SCREEN.fill(bg_color)
    Sprites_list.draw(SCREEN)
    pygame.display.flip()
    clock.tick(240)
pygame.quit()