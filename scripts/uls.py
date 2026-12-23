import pygame
from scripts import inventory
from scripts import utils

class HP_potion():
    def use(self,player):
        if player.hp<player.max_hp:
            if inventory.hohma["hp_potion"]>0:
                player.hp+=2
                inventory.hohma["hp_potion"]-=1
                if player.max_hp < player.hp:
                    player.hp = player.max_hp
class Antidote():
    def use(self,player):
        if inventory.hohma["antidote"]>0:
            inventory.hohma["antidote"]-=1
            player.sped_up = 300
class Apple():
    def use(self,player):
        if player.hp<player.max_hp:
            if inventory.hohma["apple"]>0:
                player.hp+=1
                inventory.hohma["apple"]-=1
                if player.max_hp < player.hp:
                    player.hp = player.max_hp