import pygame
import pytmx
from scripts import utils

background_image = utils.load_image("tiled/map 1.png",2.5)
tile_size = int(32*2.5)
ground_hb = {}

def load_level():
    world = pytmx.load_pygame("tiled/map 1.tmx")
    for x,y,id in world.get_layer_by_name("ground"):
        if id!=0:
            hb = pygame.Rect(x*tile_size,y*tile_size,tile_size,tile_size)
            ground_hb[(x,y)] = hb
def render(screen):
    screen.blit(background_image,[0,0])
    #for i in ground_hb.values():
        #pygame.draw.rect(screen,[255,0,0],i,1)