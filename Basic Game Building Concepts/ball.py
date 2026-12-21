#Write a program to create a Pygame window with two circles, one solid and another hollow circle with #border width 3. Keep the background colour as - white RGB(255, 255, 255) and the colour of the #rectangle as green (0, 255, 0). Try changing the values of centre and radius to see how the position #
# and size of the balls change.
# 1) Import the `pygame` library to create a window and draw shapes.
import pygame


# 2) Initialize pygame using `pygame.init()`.
pygame.init()

# 3) Create a display surface (window) of size 400x400 using `pygame.display.set_mode(...)`
#    and store it in `window`.
screen = pygame.display.set_mode((400, 400))

# 4) Fill the window with white color using `window.fill((255, 255, 255))`.
screen.fill((255, 255, 255))

# 5) Define a color constant `GREEN = (0, 255, 0)` using RGB format.
GREEN = (0, 255, 0)

# 6) Draw a solid (filled) circle on the window:
#    a) Use `pygame.draw.circle(window, GREEN, (300, 300), 50)`
#    b) Center is at (300, 300) and radius is 50.
pygame.draw.circle(screen, GREEN, (300, 300), 50)

# 7) Draw an outlined circle on the window:
#    a) Use `pygame.draw.circle(window, GREEN, (100, 100), 50, 3)`
#    b) The last value `3` is the thickness of the circle border.
pygame.draw.circle(screen, GREEN, (100, 100), 50, 3)

# 8) Update the screen to show drawings using `pygame.display.update()`.
pygame.display.update()

# 9) Start the game loop with `running = True` to keep the window open.
running = True

# 10) Inside the loop, handle events:
#     a) Use `pygame.event.get()` to read events.
#     b) If the user clicks the close button (`pygame.QUIT`), set `running = False`.
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    pygame.display.flip()
pygame.quit()

# 11) After the loop ends, close pygame using `pygame.quit()`.