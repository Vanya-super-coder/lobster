import pygame
pygame.init()
class Point():
    def __init__(self):
        self.pos = pygame.mouse.get_pos()
        self.mx = self.pos[0]
        self.my = self.pos[1]
    def render(self,screen):
        pygame.draw.circle(screen,(255,0,0),(self.mx,self.my),40)      
screen = pygame.display.set_mode((0,0),pygame.FULLSCREEN)
points = []
while True:
    screen.fill((50,50,50))
    events = pygame.event.get()
    for i in points:
        i.render(screen)
    for i in events:
        if i.type == pygame.KEYDOWN:
            if i.type == pygame.K_ESCAPE:
                exit()
            if i.type == pygame.QUIT:
                quit()
        if i.type == pygame.MOUSEBUTTONDOWN:
            p = Point()
            points.append(p)
        if i.type == pygame.KEYUP:
            None
    pygame.display.update()