import pygame
from scripts import level
from scripts import animation
import pytmx
class Enemy():
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.direction = "right"
        self.mr = False
        self.ml = False
        self.speed = None
        self.sy = 0
        self.gravity = 0.74
        self.max_jumps = 0
        self.jumps = 0
        self.jump_power = -14
        self.in_air = 0
        self.state = "idle"
        self.animations = {}
    def render(self,screen):
        self.animations[self.state].render(screen,self.x,self.y,self.direction)
        pygame.draw.rect(screen,[255,0,0],self.get_hb(),1)
    def update(self):
        self.animations[self.state].update()
        if self.mr == True and self.ml == False:
            self.x+=self.speed
            self.state = "run"
            self.direction = "right"
            self.col_x()
        if self.mr == False and self.ml == True:
            self.x-=self.speed
            self.state = "run"
            self.direction = "left"
            self.col_x()
        if self.mr == True and self.ml == True:
            self.state = "idle"
        if self.mr == False and self.ml == False:
            self.state = "idle"
        self.sy+=self.gravity
        self.y+=self.sy
        self.col_y()
    def col_x(self):
        self.phb = self.get_hb()
        self.x_start = self.x//level.tile_size
        self.y_start = self.y//level.tile_size
        self.x_end = self.phb.right//level.tile_size+2
        self.y_end = self.phb.bottom//level.tile_size+2
        for x in range(self.x_start,self.x_end):
            for y in range(self.y_start,self.y_end):
                if (x,y) in level.ground_hb:
                    self.hb = level.ground_hb[(x,y)]
                    if self.phb.colliderect(self.hb):
                        if self.mr == True and self.ml == False:
                            self.phb.right = self.hb.left
                        if self.mr == False and self.ml == True:
                            self.phb.left = self.hb.right
        self.calibration_x(self.phb)

    def col_y(self):
        self.phb = self.get_hb()
        self.x_start = int(self.x//level.tile_size)
        self.y_start = int(self.y//level.tile_size)
        self.x_end = int(self.phb.right//level.tile_size+2)
        self.y_end = int(self.phb.bottom//level.tile_size+2)
        for x in range(self.x_start,self.x_end):
            for y in range(self.y_start,self.y_end):
                if (x,y) in level.ground_hb:
                    self.hb = level.ground_hb[(x,y)]
                    if self.phb.colliderect(self.hb):
                        if self.sy>0:
                            self.phb.bottom = self.hb.top
                            self.sy = 0
                            self.jumps = 0
                            self.in_air = 0
                        if self.sy<0:
                            self.phb.top = self.hb.bottom
        self.calibration_y(self.phb)
    def ai(self):
        self.mr = False
        self.ml = False

class Slime(Enemy):
    def __init__(self, x, y):
        super().__init__(x, y)
        self.speed = 3
        self.animations["idle"] = animation.Animations("platformer_metroidvania asset pack v1.01/enemies sprites/slime/slime_idle_anim_strip_5.png",5,5,10)
        self.animations["run"] = animation.Animations("platformer_metroidvania asset pack v1.01/enemies sprites/slime/slime_walk_anim_strip_15.png",5,15,10)
    def get_hb(self):
        return pygame.Rect(self.x,self.y,70,120)
    def calibration_x(self,phb):
        self.x = phb.x
    def calibration_y(self,phb):
        self.y = phb.y
enemies = []
def load_enemies():
    map = pytmx.load_pygame("tiled/map 1.tmx")
    for x,y,id in map.get_layer_by_name("slimes"):
        if id!=0:
            enemies.append(Slime(int(x*32*2.5),int(y*32*2.5)))