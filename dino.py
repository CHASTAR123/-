import pygame,random,time,pyautogui
pygame.init()
WIDTH,HEIGHT = pyautogui.size()

bg = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption('TREXRUNNER')

trexwrld = pygame.image.load('pygame/bgflappy.png')
trexwrld = pygame.transform.scale(trexwrld,(WIDTH* 1.5,HEIGHT))

ground = pygame.image.load('pygame/ground.png')
ground = pygame.transform.scale(ground,(WIDTH * 1.5,HEIGHT/4))

groundscrool = 0
scrollspeed = 5

cityx = 0


class Trex(pygame.sprite.Sprite):
    def __init__(self,x,y):
        pygame.sprite.Sprite.__init__(self)
        self.images = []
        self.index = 0
        self.counter = 0
        for i in range(1,4):
            img = pygame.image.load(f'pygame/dinos{i}.png')
            self.images.append(img)
        self.image = self.images[self.index]
        self.rect = self.image.get_rect()
        self.rect.center = [x,y]
    
    def update(self):
        self.index += 1
        if self.index > 2:
            self.index = 0 
        self.image = self.images[self.index]
dino_group = pygame.sprite.Group()
dino = Trex(100,HEIGHT/2)   
dino_group.add(dino)


run = True
while run:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:  
            running = False

    bg.blit(trexwrld,(cityx,0))
    bg.blit(ground,(groundscrool,HEIGHT - HEIGHT/4))
    dino_group.draw(bg)
    dino_group.update()
    groundscrool -= scrollspeed
    if groundscrool < -100:
        groundscrool = 0
    cityx -= scrollspeed
    if cityx < -100:
        cityx = 0


    pygame.display.update()
