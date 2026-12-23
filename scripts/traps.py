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
       # pygame.draw.rect(screen,[255,0,0],self.get_dhb(),2)
        #pygame.draw.rect(screen,[255,255,0],self.get_hb(),2)
    def update(self,hb,pl):
        if self.state == "patient" and self.get_dhb().colliderect(hb):
            self.state = "wrath"
        if self.state == "wrath":
            self.sy+=self.gravity
            self.y+=self.sy
            self.col_y()
            if self.ehb.colliderect(hb):
                if pl.inv==0:
                    traps.remove(self)
                    pl.hp-=1
                    pl.inv = 30
                    pl.state = "hit"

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
                        #pygame.draw.rect(pygame.display.get_surface(),[0,255,0],self.hb,2)
                        particles.dusts.append(particles.C_D(self.x,self.y+25))
                        traps.remove(self)
        self.y = self.ehb.y


def load_traps():
    map = pytmx.load_pygame("tiled/map 1.tmx")
    for x,y,id in map.get_layer_by_name("spikes"):
        if id!=0:
            traps.append(F_S(x*32*2.5,y*32*2.5))
    for x,y,id in map.get_layer_by_name("good_Spike"):
            if id!=0:
                P_S(x*32*2.5,y*32*2.5)
traps = []

class P_S(F_S):
    def __init__(self, x, y):
        self.x = x
        self.y = y+20
        self.spikes = []
        self.state = "wait"
        self.timer = 30
        self.timer2 = 0
        traps.append(self)
        self.spike = utils.load_images("platformer_metroidvania asset pack v1.01/miscellaneous sprites/trap_spikes_anim_strip_7.png",4,7)[0:5]
        for i in range(5):
            #print(self.spike)
            self.d_spike = pygame.transform.flip(self.spike[i],0,1)
            self.spikes.append(self.d_spike)
        self.spikes = self.spikes[1:]
        self.animationUP = animation.Animations("platformer_metroidvania asset pack v1.01/herochar sprites(new)/herochar_after_jump_dust_anim_strip_4.png",4,4,5,False)
        self.animationUP.images = self.spikes
        self.animationDOWN = animation.Animations("platformer_metroidvania asset pack v1.01/herochar sprites(new)/herochar_after_jump_dust_anim_strip_4.png",4,4,5,False)
        self.animationDOWN.images = self.spikes[::-1]
    def render(self,screen):
        pygame.draw.rect(screen,[255,0,0],self.get_hb(),1)
        if self.state == "up":
            self.animationUP.render(screen,self.x,self.y,"right")
        if self.state == "down":
            self.animationDOWN.render(screen,self.x,self.y,"right")
        if self.state == "wait":
            screen.blit(self.animationUP.images[0],(self.x,self.y))
    def update(self,hb,pl):
        if self.timer == 0:
            self.timer = 30
            self.state = "up"
            self.timer2 = 20
        if self.state == "wait":
            self.timer-=1
        if self.state == "up":
            self.animationUP.update()
            self.timer2-=1
            if self.timer2 == 0:
                self.state = "down"
                self.timer2 = 20
        if self.state == "down":
            self.animationDOWN.update()
            self.timer2-=1
            if self.timer2 == 0:
                self.state = "wait"
                self.timer = 30
        if self.get_hb().colliderect(hb):
                if pl.inv==0:
                    pl.hp-=1
                    pl.inv = 30
                    pl.state = "hit"
    def get_hb(self):
        if self.state == "up":
            return pygame.Rect(self.x,self.y-60*self.animationUP.anim_i/3+60,60,60*self.animationUP.anim_i/3)
        if self.state == "down":
            return pygame.Rect(self.x,self.y+60*self.animationDOWN.anim_i/3,60,60-60*self.animationDOWN.anim_i/3)
        else:
            return pygame.Rect(self.x,self.y,0,0)