# # Basic Concepts Of Game Building.
# # Sequence Of Colour : Red, Green , Blue
# # DRAWING A RECTANGLE WITH pygame.draw.rect :
# import pygame
# pygame.init()
# Screen = pygame.display.set_mode((500,500))
# Done = False
# while not Done :
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             Done = True
#     pygame.draw.rect(Screen,(0,125,255),pygame.Rect(100,150,150,100))
#     pygame.display.flip()                      #(Top,Left,Height,Width)
# # DRAWING A CIRCLE WITH pygame.draw.circle :
import pygame
pygame.init()
Screen = pygame.display.set_mode((500,500))
Screen.fill((135,206,250)) # WHITE COLOR CODE
GREEN = (250,250,0)
pygame.draw.circle(Screen,GREEN,(250,250),60,3)
pygame.draw.circle(Screen,(250,250,0),(250,250),50)
pygame.display.update()
Running = True
while Running :
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            Running = False
pygame.quit()