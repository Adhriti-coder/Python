# 1) Import the required modules:
#    a) Import `pygame` to create the game window and handle sprites/events.
#    b) Import `random` to generate random colors, directions, and positions.
import pygame
import random

# 2) Initialize pygame using `pygame.init()`.
pygame.init()
# Create the game window
screen = pygame.display.set_mode((500, 400))
# Set the window title
pygame.display.set_caption("Boundary Sprite")


# 3) Create two custom event IDs using `pygame.USEREVENT`:
#    a) `SPRITE_COLOR_CHANGE_EVENT` for changing the sprite color.
#    b) `BACKGROUND_COLOR_CHANGE_EVENT` for changing the background color.
SPRITE_COLOR_CHANGE_EVENT = pygame.USEREVENT + 1
BACKGROUND_COLOR_CHANGE_EVENT = pygame.USEREVENT + 2

# 4) Define color constants using `pygame.Color()`:
#    a) Background colors: BLUE, LIGHTBLUE, DARKBLUE
#    b) Sprite colors: YELLOW, MAGENTA, ORANGE, WHITE
BLUE = pygame.Color('blue')
LIGHT_BLUE = pygame.Color('lightblue')
DARK_BLUE = pygame.Color('darkblue')



# Sprite colors
YELLOW = pygame.Color('yellow')
MAGENTA = pygame.Color('magenta')
ORANGE = pygame.Color('orange')
WHITE = pygame.Color('white')

# 5) Create a `Sprite` class that inherits from `pygame.sprite.Sprite`.
class Sprite(pygame.sprite.Sprite):
# 6) Define the constructor `__init__(self, color, height, width)` for the Sprite:
#    a) Call the parent constructor using `super().__init__()`.
#    b) Create a surface for the sprite using `pygame.Surface([width, height])`.
#    c) Fill the sprite surface with the given `color`.
#    d) Create a rectangle (`self.rect`) for positioning using `self.image.get_rect()`.
#    e) Set an initial velocity with random direction in x and y:
#       `self.velocity = [random.choice([-1, 1]), random.choice([-1, 1])]`.
    def __init__(self, color, height, width):
        # Call to the parent class (Sprite) constructor
        super().__init__()
        # Create the sprite's surface with dimensions and color
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        # Get the sprite's rect defining its position and size
        #get_rect() creates a rectangle representing the position and dimensions of the image.
        #- self.image represents how the sprite looks.
        #- self.rect represents where the sprite is located and its dimensions.
        self.rect = self.image.get_rect()
        #Set initial velocity with random direction
        self.velocity = [random.choice([-1, 1]), random.choice([-1, 1])]

# 7) Define an `update(self)` method to move the sprite and detect boundary hits:
#    a) Move the sprite by its velocity using `self.rect.move_ip(self.velocity)`.
#    b) Set `boundary_hit = False` to track collisions.
#    c) If the sprite touches left/right edges (0 or 500):
#       - reverse x direction (`self.velocity[0] = -self.velocity[0]`)
#       - set `boundary_hit = True`
#    d) If the sprite touches top/bottom edges (0 or 400):
#       - reverse y direction (`self.velocity[1] = -self.velocity[1]`)
#       - set `boundary_hit = True`
#    e) If `boundary_hit` is True, post two events:
#       - `SPRITE_COLOR_CHANGE_EVENT`
#       - `BACKGROUND_COLOR_CHANGE_EVENT`
    def update(self):
        self.rect.move_ip(self.velocity)
        # Flag to track if the sprite hits a boundary
        boundary_hit = False
        # Check for collision with left or right boundaries and reverse direction
        if self.rect.left <= 0 or self.rect.right >= 500:
            self.velocity[0] = -self.velocity[0]
            boundary_hit = True
         # Check for collision with top or bottom boundaries and reverse direction
        if self.rect.top <= 0 or self.rect.bottom >= 400:
            self.velocity[1] = -self.velocity[1]
            boundary_hit = True
        # If a boundary was hit, post events to change colors
        if boundary_hit:
            pygame.event.post(pygame.event.Event(SPRITE_COLOR_CHANGE_EVENT))
            pygame.event.post(pygame.event.Event(BACKGROUND_COLOR_CHANGE_EVENT))


# 8) Define a method `change_color(self)` in Sprite:
#    a) Fill the sprite surface with a random choice of sprite colors
#       (YELLOW, MAGENTA, ORANGE, WHITE).
       # Method to change the sprite's color
    def change_color(self):
        self.image.fill(random.choice([YELLOW, MAGENTA, ORANGE, WHITE]))

    

# 9) Define a function `change_background_color()`:
#    a) Use `global bg_color` so the background color can be updated.
#    b) Set `bg_color` to a random choice of (BLUE, LIGHTBLUE, DARKBLUE).

# 10) Create a sprite group `all_sprites_list = pygame.sprite.Group()`
#     to store and manage sprites.
all_sprites_group = pygame.sprite.Group()

# 11) Create one sprite object `sp1 = Sprite(WHITE, 20, 30)`.
sp1 = Sprite(WHITE, 20, 30)


# 12) Set the sprite’s starting position randomly:
#     a) `sp1.rect.x` between 0 and 480
#     b) `sp1.rect.y` between 0 and 370
sp1.rect.x = random.randint(0, 480)
sp1.rect.y = random.randint(0, 370)
# 13) Add the sprite to the group using `all_sprites_list.add(sp1)`.

all_sprites_group.add(sp1)
# 14) Create the game window (screen) of size 500x400 and set the title.

# Set the initial background color
bg_color = BLUE
# Apply the background color
screen.fill(bg_color)
# 16) Create a loop control variable `exit = False`
#     and create a `clock` object to control the FPS.
exit = False
clock = pygame.Clock()

# 
#If `SPRITE_COLOR_CHANGE_EVENT` occurs, call `sp1.change_color()`.
# If `BACKGROUND_COLOR_CHANGE_EVENT` occurs, call `change_background_color()`.
while not exit:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit = True
        elif event.type == SPRITE_COLOR_CHANGE_EVENT:
            sp1.change_color()
        elif event.type == BACKGROUND_COLOR_CHANGE_EVENT:
            bg_color = random.choice([BLUE, LIGHT_BLUE, DARK_BLUE])
   # Update all sprites
    all_sprites_group.update()
  # Fill the screen with the current background color
    screen.fill(bg_color)
  # Draw all sprites to the screen
    all_sprites_group.draw(screen)

  # Refresh the display
    pygame.display.flip()
  # Limit the frame rate to 240 fps
    clock.tick(240)

# Uninitialize all pygame modules and close the window
pygame.quit()
