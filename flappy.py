import pygame,random,time,pyautogui
pygame.init()
WIDTH,HEIGHT = pyautogui.size()

bg = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption('FLAPPY BIRD')

flappycity = pygame.image.load('pygame/bgflappy.png')
flappycity = pygame.transform.scale(flappycity,(WIDTH* 1.5,HEIGHT))

ground = pygame.image.load('pygame/ground.png')
ground = pygame.transform.scale(ground,(WIDTH * 1.5,HEIGHT/4))

groundscrool = 0
scrollspeed = 5

cityx = 0

game_over = False
flying = False

class Flappy(pygame.sprite.Sprite):
    def __init__(self,x,y):
        pygame.sprite.Sprite.__init__(self)
        self.images = []
        self.index = 0
        self.counter = 0
        self.velocity = 0
        for i in range(1,4):
            img = pygame.image.load(f'pygame/bird{i}.png')
            self.images.append(img)
        self.image = self.images[self.index]
        self.rect = self.image.get_rect()
        self.rect.center = [x,y]
        
    
    def update(self):
        if flying:
            self.velocity += 0.5
            if self.velocity > 8:
                self.velocity = 8
            print(self.velocity, self.rect.y)
            if self.rect.bottom < HEIGHT - HEIGHT/4:
                self.rect.y += self.velocity

        if not game_over:
            cooldown = 10
            self.counter += 1
            
            if self.counter > cooldown:
                self.counter = 0
                self.index += 1
                if self.index > 2:
                    self.index = 0 

            self.image = self.images[self.index]
            self.image = pygame.transform.rotate(self.image,self.velocity * 2)
        else:
            self.image = pygame.transform.rotate(self.image,-90)

        
bird_group = pygame.sprite.Group()
bird = Flappy(100,HEIGHT/2)
bird_group.add(bird)


run = True
while run:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:  
            running = False
        if e.type == pygame.MOUSEBUTTONDOWN and not flying and not game_over:
            flying = True

    bg.blit(flappycity,(cityx,0))
    bg.blit(ground,(groundscrool,HEIGHT - HEIGHT/4))
    bird_group.draw(bg)
    bird_group.update()
    groundscrool -= scrollspeed
    if groundscrool < -100:
        groundscrool = 0
    cityx -= scrollspeed
    if cityx < -100:
        cityx = 0


    pygame.display.update()
