import pygame
from scripts import utils
from scripts import setting
pygame.init()
screen = pygame.display.set_mode((0,0),pygame.FULLSCREEN)
clock = pygame.time.Clock()
sprites = utils.load_images("platformer_metroidvania asset pack v1.01/herochar sprites(new)/herochar_idle_anim_strip_4.png",4,4)

while True:
    screen.fill((0,5,67))
    clock.tick(setting.FPS)
    events = pygame.event.get()
    for i in events:
        if i.type == pygame.KEYDOWN:
            if i.key == pygame.K_ESCAPE:
                exit()
    pygame.display.update()   

