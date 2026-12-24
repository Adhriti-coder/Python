import pygame
import random
pygame.init()
screen = pygame.display.set_mode((500, 400))
screen_width = 500
screen_height = 400
speed = 5
pygame.display.set_caption("Sprite Collision")
background = pygame.transform.scale(pygame.image.load("background.jpeg"), (500, 400))
font = pygame.font.SysFont("Times New Roman", 72)
class Sprite(pygame.sprite.Sprite):
    def __init__(self, color, width, height):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        pygame.draw.rect(self.image, color, pygame.Rect(0, 0, width, height))
        self.rect = self.image.get_rect()
    def move(self, x_change, y_change):
        self.rect.x = self.rect.x + x_change
        self.rect.y = self.rect.y + y_change

        # Stop at left and right boundaries
        if self.rect.x < 0:
            self.rect.x = 0

        if self.rect.x > 500 - self.rect.width:
            self.rect.x = 500 - self.rect.width

        # Stop at top and bottom boundaries
        if self.rect.y < 0:
            self.rect.y = 0

        if self.rect.y > 400 - self.rect.height:
            self.rect.y = 400 - self.rect.height
        

s1 = Sprite(pygame.Color('black'), 20, 30)
s1.rect.x = random.randint(0, screen_width - s1.rect.width)
s1.rect.y = random.randint(0, screen_height - s1.rect.height)
all_sprites_group = pygame.sprite.Group()
all_sprites_group.add(s1)
s2 = Sprite(pygame.Color('red'), 20, 30)
s2.rect.x = random.randint(0, screen_width - s2.rect.width)
s2.rect.y = random.randint(0, screen_height - s2.rect.height)
all_sprites_group.add(s2)

done = False
won = False
clock=pygame.time.Clock()
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done =  True
    if not won:
        key = pygame.key.get_pressed()
        x_change = key[pygame.K_RIGHT] - key[pygame.K_LEFT] * speed
        y_change = key[pygame.K_DOWN] - key[pygame.K_UP] * speed
        s1.move(x_change, y_change)
        if s1.rect.colliderect(s2.rect):
            all_sprites_group.remove(s2)
            won = True
    screen.blit(background, (0, 0))
    all_sprites_group.draw(screen)
    pygame.display.flip()
    clock.tick(90)
pygame.quit()
