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
        self.walled = False
        self.gravity = 0.74
        self.max_jumps = 0
        self.jumps = 0
        self.jump_power = -14
        self.in_air = 0
        self.state = "idle"
        self.animations = {}
    def render(self,screen):
        self.animations[self.state].render(screen,self.x,self.y,self.direction)
        #pygame.draw.rect(screen,[255,0,0],self.get_hb(),1)
        #pygame.draw.rect(screen,[255,255,0],self.get_detection(),1)
    def update(self):
        if self.max_hp < self.hp:
            self.hp = self.max_hp
        self.animations[self.state].update()
        self.walled = False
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
        if self.inv>0:
            self.inv-=1
            self.state = "hit"
        if self.hp <= 0:
            self.state = "death"
            self.inv = 999
            self.speed = 0
            self.dead_timer-=1
            if self.dead_timer == 0:
                enemies.remove(self)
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
                        self.walled = True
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
        pass
    def get_detection(self):
        pass

class Slime(Enemy):
    def __init__(self, x, y):
        super().__init__(x, y)
        self.speed = 3
        self.hp = 3
        self.max_hp = 3
        self.inv = 0
        self.dead_timer = 0
        self.mr =False
        self.animations["idle"] = animation.Animations("platformer_metroidvania asset pack v1.01/enemies sprites/slime/slime_idle_anim_strip_5.png",5,5,5)
        self.animations["run"] = animation.Animations("platformer_metroidvania asset pack v1.01/enemies sprites/slime/slime_walk_anim_strip_15.png",5,15,5)
    def get_hb(self):
        if self.state == "run":
            return pygame.Rect(self.x,self.y,70,120)
        if self.state == "idle":
            return pygame.Rect(self.x,self.y+10,70,70)
    def calibration_x(self,phb):
        self.x = phb.x
    def calibration_y(self,phb):
        if self.state == "idle":
            self.y = phb.y-10
        if self.state == "run":
            self.y = phb.y
    def ai(self):
        pass
    def get_detection(self):
        if self.direction == "right":
            return pygame.Rect(self.x-390,self.y,390,130)
        if self.direction == "left":
            return pygame.Rect(self.x+390,self.y,-390,130)
enemies = []
def load_enemies():
    map = pytmx.load_pygame("tiled/map 1.tmx")
    for x,y,id in map.get_layer_by_name("slimes"):
        if id!=0:

            enemies.append(Slime(int(x*32*2.5),int(y*32*2.5)))
    for x,y,id in map.get_layer_by_name("mushroom"):
        if id!=0:
    
            enemies.append(Mushroom(int(x*32*2.5),int(y*32*2.5)))
class Mushroom(Enemy):
    def __init__(self, x, y):
        super().__init__(x, y)
        self.speed = 7
        self.hp = 2
        self.max_hp = 2
        self.inv = 0
        self.ml = True
        self.dead_timer = 30
        self.walled = False
        self.state = "run"
        self.animations["crushed"] = animation.Animations("platformer_metroidvania asset pack v1.01/enemies sprites/mushroom/mushroom_crushed_anim_strip_6.png",5,6,5)
        self.animations["run"] = animation.Animations("platformer_metroidvania asset pack v1.01/enemies sprites/mushroom/mushroom_walk_anim_strip_8.png",5,8,5)
        self.animations["hit"] = animation.Animations("platformer_metroidvania asset pack v1.01/enemies sprites/mushroom/mushroom_hit_anim_strip_3.png",5,3,3)
        self.animations["death"] = animation.Animations("platformer_metroidvania asset pack v1.01/enemies sprites/mushroom/mushroom_death_anim_strip_6.png",5,6,5)
    def get_hb(self):
        return pygame.Rect(self.x,self.y+5,76,76)
    def calibration_x(self,phb):
        self.x = phb.x
    def calibration_y(self,phb):
        self.y = phb.y-5
    def ai(self):
        if self.walled == True and self.mr == True and self.ml == False:
            self.mr = False
            self.ml = True
        elif self.walled == True and self.mr == False and self.ml == True:
            self.mr = True
            self.ml = False 