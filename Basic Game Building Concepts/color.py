import pygame

pygame.init()

screen = pygame.display.set_mode((500, 500))
screen_width = 500
screen_height = 500
pygame.display.set_caption("Color Changing Sprite")

# 4) Create a dictionary `colors` to map color names to RGB values using `pygame.Color(...)`.
# Mapping of color names to RGB values
colors = {
        'red': pygame.Color('red'),
        'green': pygame.Color('green'),
        'blue': pygame.Color('blue'),
        'yellow': pygame.Color('yellow'),
        'white': pygame.Color('white')
    }
# 5) Set the initial sprite color to white using:
#    `current_color = colors['white']`.
current_color =  colors['white']
# 6) Set the starting position of the sprite:
#    a) `x, y = 30, 30`
x, y = 30, 30

# 7) Set the sprite size:
#    a) `sprite_width, sprite_height = 60, 60`
sprite_width, sprite_height = 60, 60

# 8) Create a clock object using `pygame.time.Clock()` to control the frame rate.
clock = pygame.time.Clock()

# 9) Create a loop control variable `done = False`.
running = True

# 10) Start the main game loop `while not done`:
#     a) Handle events using `pygame.event.get()`.
#     b) If the event is `pygame.QUIT`, set `done = True` to exit the loop.
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
# 11) Read keyboard inputs using `pygame.key.get_pressed()`:
    pressed = pygame.key.get_pressed()
    #a) If LEFT key is pressed, move sprite left by decreasing `x`.
    if pressed[pygame.K_LEFT]: x -= 3
    #     b) If RIGHT key is pressed, move sprite right by increasing `x`.
    if pressed[pygame.K_RIGHT]: x += 3
    #     c) If UP key is pressed, move sprite up by decreasing `y`.
    if pressed[pygame.K_UP]: y -= 3
    #     d) If DOWN key is pressed, move sprite down by increasing `y`.
    if pressed[pygame.K_DOWN]: y += 3
    # 12) Restrict the sprite to stay inside the screen boundaries:
    #     a) Clamp `x` between 0 and `screen_width - sprite_width`.
    #     b) Clamp `y` between 0 and `screen_height - sprite_height`.
    x = min(max(0, x), screen_width - sprite_width)
    y = min(max(0, y), screen_height - sprite_height)
    # 13) Change the sprite color based on which boundary it touches:
    #     a) If `x == 0`, change to blue (left wall).
    #     b) Else if `x == screen_width - sprite_width`, change to yellow (right wall).
    #     c) Else if `y == 0`, change to red (top wall).
    #     d) Else if `y == screen_height - sprite_height`, change to green (bottom wall).
    #     e) Otherwise, keep it white (not touching any boundary).
    if x == 0: current_color = colors['blue']
    elif x == screen_width - sprite_width: current_color = colors['yellow']
    elif y == 0: current_color = colors['red']
    elif y == screen_height - sprite_height: current_color = colors['green']
    else: current_color = colors['white']
    # 14) Draw everything on the screen:
#     a) Fill the background with black using `screen.fill((0, 0, 0))`.
#     b) Draw the sprite as a rectangle using `pygame.draw.rect(...)`.
    
    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, current_color, (x, y,sprite_width, sprite_height))
    pygame.display.flip()
    # 16) Limit the frame rate using `clock.tick(90)`.
    clock.tick(90)
    
pygame.quit()



