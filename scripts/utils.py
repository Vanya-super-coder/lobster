import pygame
def load_image(path:str,scale:float) -> pygame.Surface:
    image = pygame.image.load(path).convert_alpha()
    scaled_image = pygame.transform.scale_by(image,scale)
    return scaled_image
def load_images(path:str,scale:float,amount:int) -> list[pygame.Surface]:
    images = load_image(path,scale)
    sprites = []
    w = images.get_width()/amount
    h = images.get_height()
    x = 0
    for i in range(amount):
        sub_image = images.subsurface(x,0,w,h)
        x+=w
        sprites.append(sub_image)
    return sprites
def rot_hit(image:pygame.Surface,x_start,y_start,step = 4):
    mask = pygame.mask.from_surface(image,127)
    hitboxes = []
    w = image.get_width()
    h = image.get_height()
    for x in range(0,w,step):
        y_top = None
        for y in range(0,h,1):
            if mask.get_at((x,y)):
                y_top = y
                break
        if y_top == None:
            continue
        else:
            y_bot = None
            for y in range(h-1,0,-1):
                 if mask.get_at((x,y)):
                    y_bot = y
                    break
            if y_bot != None:
                hit = pygame.Rect(x_start+x,y_start+y_top,step,y_bot-y_top)
                #print(y_top,y_bot,hit)
                hitboxes.append(hit)
    return hitboxes

