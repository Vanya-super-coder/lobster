import pygame
from scripts import animation
from scripts import utils
from scripts import level
from scripts import particles
import pytmx
class Player():
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.direction = "right"
        self.mr = False
        self.ml = False
        self.speed = 6
        self.sy = 0
        self.gravity = 0.74
        self.max_jumps = 2
        self.jumps = 0
        self.jump_power = -16
        self.in_air = 0
        self.hp = 3
        self.inv = 0
        self.push = 0
        self.strike = 0
        self.max_hp = 3
        self.sped_up = 0
        self.heart = utils.load_image("platformer_metroidvania asset pack v1.01/hud elements/hearts_hud.png",5)
        self.lost_heart = utils.load_image("platformer_metroidvania asset pack v1.01/hud elements/no_hearts_hud.png",5)
        self.state = "idle"
        self.animations = {}
        self.animations["idle"] = animation.Animations("platformer_metroidvania asset pack v1.01/herochar sprites(new)/herochar_idle_anim_strip_4.png",5,4,10)
        self.animations["run"] = animation.Animations("platformer_metroidvania asset pack v1.01/herochar sprites(new)/herochar_run_anim_strip_6.png",5,6,10)
        self.animations["jump down"] = animation.Animations("platformer_metroidvania asset pack v1.01/herochar sprites(new)/herochar_jump_down_anim_strip_3.png",5,3,10)
        self.animations["jump up"] = animation.Animations("platformer_metroidvania asset pack v1.01/herochar sprites(new)/herochar_jump_up_anim_strip_3.png",5,3,10)
        self.animations["double jump"] = animation.Animations("platformer_metroidvania asset pack v1.01/herochar sprites(new)/herochar_jump_double_anim_strip_3.png",5,3,10)
        self.animations["hit"] = animation.Animations("platformer_metroidvania asset pack v1.01/herochar sprites(new)/herochar_hit_anim_strip_3.png",5,3,10,False)
        self.animations["strike"] = animation.Animations("platformer_metroidvania asset pack v1.01/herochar sprites(new)/herochar_sword_attack_anim_strip_4.png",5,4,3,False)
    def render(self,screen):
        if self.state != "strike":
            self.animations[self.state].render(screen,self.x,self.y,self.direction)
        if self.state == "strike" and self.direction == "left":
            self.animations[self.state].render(screen,self.x-75,self.y,self.direction)
        if self.state == "strike" and self.direction == "right":
                     self.animations[self.state].render(screen,self.x,self.y,self.direction)   
        hx = 30
        for i in range(self.hp):
            screen.blit(self.heart,[hx,50])
            hx+=90
        for i in range(self.max_hp-self.hp):
            screen.blit(self.lost_heart,[hx,50])
            hx+=90
        #pygame.draw.rect(screen,[255,0,0],self.get_hb(),1)
    def update(self):
        self.animations[self.state].update()
        self.in_air+=1
        if self.sped_up>0 and self.state != "strike" and self.state != "hit":
            self.speed = 9
            self.sped_up-=1
        elif self.sped_up>0 and (self.state == "strike" or self.state == "hit"):
            self.speed = 6.5
            self.sped_up-=1
        elif self.state != "strike" and self.state != "hit":
            self.speed = 6
        if self.max_hp < self.hp:
            self.hp = self.max_hp
        if self.mr == True and self.ml == False:
            self.x+=self.speed
            self.state = "run"
            self.col_x()
            self.direction = "right"
        if self.mr == False and self.ml == True:
            self.x-=self.speed
            self.state = "run"
            self.col_x()
            self.direction = "left"
        if self.mr == True and self.ml == True:
            self.state = "idle"
        if self.mr == False and self.ml == False:
            self.state = "idle"
        if self.inv>0:
            self.speed = 0
            self.inv-=1
            self.state = "hit"
        if self.push==0:
            self.speed = 6
        if self.push>0:
            self.x-=10
            self.y-=10
            self.push-=1
        if self.push<0:
            self.x+=10
            self.y-=10
            self.push+=1
        if self.strike>0:
            self.state = "strike"
            self.strike-=1
            self.speed = 3.5
            if self.direction == "right":
                self.direction = "right"
            if self.direction == "left":
                self.direction = "left"
        if self.in_air>3:
            if self.sy>0:
                self.state = "jump down"
            if self.sy<0 and self.jumps == 1:
                self.state = "jump up"
            if self.jumps == 2:
                self.state = "double jump"
        self.sy+=self.gravity
        self.y+=self.sy
        self.col_y()
    def get_hb(self):
        hb = pygame.Rect(self.x+17,self.y+19,50,60)
        return hb
    def col_x(self):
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
                        if self.push == 0 and self.mr == True and self.ml == False or self.push>0:
                            self.phb.right = self.hb.left
                        if self.push == 0 and self.mr == False and self.ml == True or self.push<0:
                            self.phb.left = self.hb.right
        self.x = self.phb.x-17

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
                            if self.in_air>3:
                                dust = particles.Dust_up(self.x+20,self.y+20)
                                particles.dusts.append(dust)
                            self.sy = 0
                            self.jumps = 0
                            self.in_air = 0
                        if self.sy<0:
                            self.phb.top = self.hb.bottom
        self.y = self.phb.y-19
    def jump(self):
        if self.max_jumps > self.jumps:
            self.sy = self.jump_power
            self.jumps+=1
            self.state = "jump up"
            dust = particles.Dust(self.x+20,self.y+30)
            particles.dusts.append(dust)
    def back(self,enemy):
        if self.direction == "right" and enemy.direction == "left":
            self.push = 15
        if self.direction == "left" and enemy.direction == "left":
            self.push = 15
        if self.direction == "right" and enemy.direction == "right":
            self.push = 15
        if self.direction == "left" and enemy.direction == "right":
            self.push = -15
    def tback(self,trap):
        if trap.animation.anim_i<7:
            self.push = -30
        if trap.animation.anim_i<16 and trap.animation.anim_i > 6:
            self.push = 30
        if trap.animation.anim_i<=18 and trap.animation.anim_i>15:
            self.push = -30
        

def get_pos():
    map = pytmx.load_pygame("tiled/map 1.tmx")
    for x,y, id in map.get_layer_by_name("spawn"):
        if id!=0:
            return x*32*2.5,y*32*2.5
