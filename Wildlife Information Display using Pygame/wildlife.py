import pygame
pygame.init()
screen_width = 500
screen_height = 500
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Wildlife Information Display")
background = pygame.transform.scale(pygame.image.load("background.jpeg").convert(), (screen_width, screen_height))
character = pygame.transform.scale(pygame.image.load("tiger.jpeg").convert_alpha(), (150, 150))
character_rect = character.get_rect(center= (screen_width // 2, screen_height // 2 - 30))
head_font = pygame.font.Font(None, 42)
face_font = pygame.font.Font(None, 28)
head_text = head_font.render("Wildlife Spotlight: Tiger", True, pygame.Color("white"))
head_rect = head_text.get_rect(center= (screen_width // 2, 45))
face_text = face_font.render("Tigers are big powerful wild cats", True, pygame.Color("white"))
face_rect = face_text.get_rect(center= (screen_width // 2, 420))
def game_loop():
    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
           if event.type == pygame.QUIT:
               running = False
        screen.blit(background, (0, 0))
        screen.blit(character, character_rect)
        screen.blit(head_text, head_rect)
        screen.blit(face_text, face_rect)
        pygame.display.flip()
        clock.tick(30)
    pygame.quit()
if __name__ == "__main__":
    game_loop()


