import pygame
pygame.init()
screen = pygame.display.set_mode((500, 500))
pygame.display.set_caption("Adding background and image")
background = pygame.transform.scale(
    pygame.image.load("pygame.jpeg").convert(),(500, 500)
)
character = pygame.transform.scale(pygame.image.load("character.jpeg").convert_alpha(),(150,150))
done = False
while not done:
    for events in pygame.event.get():
        if events.type == pygame.QUIT:
            done = True
    screen.blit(background, (0, 0))
    screen.blit(character)
    pygame.display.flip()
    pygame.display.update()
pygame.quit()
