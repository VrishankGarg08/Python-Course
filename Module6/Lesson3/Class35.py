# Adding Sprite
# Sprite : It is a Charactar or A Game Object That Has A Position And Image On The Screen..
# USEREVENT : It Is Everything the user does. 
import pygame 
import random 
pygame.init()
Color_Change_Event = pygame.USEREVENT + 1 
Background_Change_Event = pygame.USEREVENT + 2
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
    def color_change(self):
        self.image.fill(random.choice([ORANGE,YELLOW,BLUE,RED]))
    def change_background_color():
        global bg_color 
        bg_color = random.choice([BLACK,WHITE,GREEN])
Sprites_list = pygame.sprite.Group()
