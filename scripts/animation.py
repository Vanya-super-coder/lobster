from scripts import utils
import pygame
class Animations():
    def __init__(self,path,scale,numb,slowness,loop = True):
        self.images = utils.load_images(path,scale,numb)
        self.anim_i = 0
        self.timer = 0
        self.slowness = slowness
    def render(self,screen,x,y,direction):
        if direction == "right":
            screen.blit(self.images[self.anim_i],[x,y])
        if direction == "left":
            flipped_image = pygame.transform.flip(self.images[self.anim_i],True,False)
            screen.blit(flipped_image,[x,y])
    def update(self):
        self.timer+=1
        if self.slowness==self.timer:
            self.anim_i+=1
            self.timer = 0
        if self.anim_i == len(self.images):
            self.anim_i=0
    def reset(self):
        self.anim_i=0
        self.timer = 0