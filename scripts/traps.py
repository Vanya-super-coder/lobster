import pygame
import pytmx
from scripts import animation
from scripts import utils
from scripts import level
from scripts import particles
class F_S():
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.state = "patient"
        self.gravity = 0.74
        self.sy = 0
        self.spike = utils.load_image("platformer_metroidvania asset pack v1.01/miscellaneous sprites/spikes.png",4)
    def render(self,screen):
        screen.blit(self.spike,[self.x,self.y])
        pygame.draw.rect(screen,[255,0,0],self.get_dhb(),2)
        pygame.draw.rect(screen,[255,255,0],self.get_hb(),2)
    def update(self,hb,pl):
        if self.state == "patient" and self.get_dhb().colliderect(hb):
            self.state = "wrath"
        if self.state == "wrath":
            self.sy+=self.gravity
            self.y+=self.sy
            self.col_y()
            if self.ehb.colliderect(hb):
                traps.remove(self)
                pl.hp-=1

    def get_dhb(self):
        return pygame.Rect(self.x,self.y,60,1200)
    def get_hb(self):
        return pygame.Rect(self.x,self.y,60,60)
    def col_y(self):
        self.ehb = self.get_hb()
        self.x_start = int(self.x//level.tile_size)
        self.y_start = int(self.y//level.tile_size)
        self.x_end = int(self.ehb.right//level.tile_size+2)
        self.y_end = int(self.ehb.bottom//level.tile_size+2)
        for x in range(self.x_start,self.x_end):
            for y in range(self.y_start,self.y_end):
                if (x,y) in level.ground_hb:
                    self.hb = level.ground_hb[(x,y)]
                    if self.ehb.colliderect(self.hb):
                        pygame.draw.rect(pygame.display.get_surface(),[0,255,0],self.hb,2)
                        particles.dusts.append(particles.C_D(self.x,self.y+25))
                        traps.remove(self)
        self.y = self.ehb.y


def load_traps():
    map = pytmx.load_pygame("tiled/map 1.tmx")
    for x,y,id in map.get_layer_by_name("spikes"):
        if id!=0:
            traps.append(F_S(x*32*2.5,y*32*2.5))
traps = []
