import pygame
from scripts import animation
class Dust():
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.timer = 28
        self.animation = animation.Animations("platformer_metroidvania asset pack v1.01/herochar sprites(new)/herochar_before_jump_dust_anim_strip_4.png",3,4,7)
    def render(self,screen):
        self.animation.render(screen,self.x,self.y,"right")
    def update(self):
        self.animation.update()
        self.timer-=1
        if self.timer == 0:
            dusts.remove(self)
class Dust_up(Dust):
        def __init__(self,x,y):
            self.x = x
            self.y = y
            self.timer = 28
            self.animation = animation.Animations("platformer_metroidvania asset pack v1.01/herochar sprites(new)/herochar_after_jump_dust_anim_strip_4.png",3,4,7)
dusts = []
class C_D(Dust):
     def __init__(self, x, y):
        self.x = x
        self.y = y
        self.timer = 21
        self.animation = animation.Animations("platformer_metroidvania asset pack v1.01/miscellaneous sprites/spikes_trap_hit_wall_dust_effect_strip_3.png",3,3,7)