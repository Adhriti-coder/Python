import pygame
#initializing pygame module
pygame.init()
#setting up the screen with the proper width and height
screen = pygame.display.set_mode((400, 500))
done = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    pygame.display.flip()
pygame.quit()