import pygame
screen = pygame.display.set_mode((0,0),pygame.FULLSCREEN)
from scripts import utils
from scripts import setting
from scripts import player
from scripts import enemy
from scripts import particles
from scripts import traps
from scripts import inventory
from scripts import ui
pygame.init()
from scripts import level
clock = pygame.time.Clock()
sprites = utils.load_images("platformer_metroidvania asset pack v1.01/herochar sprites(new)/herochar_idle_anim_strip_4.png",4,4)
inventory.__init__()
ui.load_digits()
#ещё лучше
def restart():
    global players
    enemy.enemies.clear()
    traps.traps.clear()
    level.load_level()
    x,y = player.get_pos()
    players = player.Player(int(x),int(y))
    enemy.load_enemies()
    traps.load_traps()
restart()
while True:
    if players.hp <= 0:
        restart()
    level.render(screen)
    clock.tick(setting.FPS)
    players.render(screen)
    players.update()
    for n in enemy.enemies:
        n.render(screen)
        n.update()
        n.ai()
        if n.get_hb().colliderect(players.phb):
            if players.inv==0:
                players.hp-=1
                players.inv = 40
                players.state = "hit"
                players.back(n)
    for n in particles.dusts:
        n.render(screen)
        n.update()
    for n in traps.traps:
        n.render(screen)
        n.update(players.phb,players,enemy.enemies)
    inventory.render(screen)
    events = pygame.event.get()
    for i in events:
        if i.type == pygame.KEYDOWN:
            if i.key == setting.keybind_mr:
                players.mr = True
            if i.key == setting.keybind_ml:
                players.ml = True
            if i.key == setting.keybind_space:
                players.jump()
            if i.key == setting.keybind_r_ctrl:
                players.strike = 12
            if i.key == setting.keybind_tab:
                inventory.next()
            if i.key == setting.keybind_g:
                inventory.potions[inventory.current].use(players)
            if i.key == pygame.K_F1:
                enemy.enemies[1].mr = True
                enemy.enemies[1].ml = False
        if i.type == pygame.KEYUP:
            if i.key == setting.keybind_mr:
                players.mr = False
            if i.key == setting.keybind_ml:
                players.ml = False
            if i.key == pygame.K_ESCAPE:
                exit()
    pygame.display.update()   
