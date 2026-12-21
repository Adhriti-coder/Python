#Write a program to create a Pygame window with a rectangle in it. Keep the background colour as - black #RGB(0,0,0) and color of the rectangle as blue (0, 125, 255). Position the rectangle anywhere on the #screen. Try changing the values of top, left, height and width to see how the position and size of the #rectangle changes.
import pygame
pygame.init()
screen = pygame.display.set_mode((400, 300))
done = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
# 7) Draw a rectangle on the screen using `pygame.draw.rect()`:
#    a) Draw it on `screen`.
#    b) Use the color `(0, 125, 255)` (RGB).
#    c) Use `pygame.Rect(30, 30, 60, 60)` to set the rectangle position and size:
#       - x = 30, y = 30
#       - width = 60, height = 60

    pygame.draw.rect(screen, (0, 125, 255), pygame.Rect(50, 50, 60, 60))
# 8) Update the display using `pygame.display.flip()` to show the rectangle
#    and any changes on the window.
    pygame.display.flip()
pygame.quit()