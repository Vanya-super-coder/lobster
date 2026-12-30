import pygame
from scripts import utils
from scripts import uls
from scripts import ui
def __init__():
    global potions,current,images,big_images,potion_cap,hohma
    potions = [
        uls.HP_potion(),uls.Antidote(),uls.Apple()
    ]
    current = 0
    images = [
        utils.load_image("platformer_metroidvania asset pack v1.01/miscellaneous sprites/health_potion.png",5),utils.load_image("platformer_metroidvania asset pack v1.01/miscellaneous sprites/antidote_potion.png",5),
        utils.load_image("platformer_metroidvania asset pack v1.01/miscellaneous sprites/apple_item.png",5)
    ]
    big_images = [
        utils.load_image("platformer_metroidvania asset pack v1.01/miscellaneous sprites/health_potion.png",6),utils.load_image("platformer_metroidvania asset pack v1.01/miscellaneous sprites/antidote_potion.png",5.5),
        utils.load_image("platformer_metroidvania asset pack v1.01/miscellaneous sprites/apple_item.png",6)
    ]
    potion_cap = 3
    hohma = {
        "hp_potion":1,"antidote":1,"apple":2
    }

def render(screen):
    global amount
    shift = 50
    amount = list(hohma.values())
    for i in range(0,len(potions)):
        if amount[i] == 0:
            continue
        if amount[i] != 0:
            if current == i:
                screen.blit(big_images[i],(shift,140))
                shift+=60
                ui.render_number(screen,amount[i],1.75,shift-35,180)
            else:
                screen.blit(images[i],(shift,145))
                shift+=60
                ui.render_number(screen,amount[i],1.75,shift-35,180)

def next():
    global amount,current
    step = 0
    while True:
        if len(potions)-1!=current:
                                    step+=1
                                    current+=1
        else:
            current=0
        if step>=50:
              break
        if amount[current] != 0:
            break