import pygame
from scripts import utils
digits = []
def load_digits():
    aut = utils.load_image("platformer_metroidvania asset pack v1.01/hud elements/fonts.png",2)
    wid = aut.get_width()//10
    hig = aut.get_height()//4-3
    x = 0
    for i in range(10):
       au = aut.subsurface(x,0,wid,hig)
       digits.append(au)
       x+=wid

def render_number(screen,number,scale,x,y):
    number = str(number)
    for i in number:
        i = int(i)
        digit_image = digits[i]
        digit_image = pygame.transform.scale_by(digits[i],scale)
        screen.blit(digit_image,(x,y))
        x+=digit_image.get_width()

