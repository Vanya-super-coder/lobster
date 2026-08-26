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



