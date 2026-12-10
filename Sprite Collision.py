# 1) Import required modules:
#    a) Import `pygame` to create the game window, sprites, and handle events.
#    b) Import `random` to place sprites at random positions.
import pygame
import random

# 2) Create constants for easy changes:
#    a) `SCREEN_WIDTH`, `SCREEN_HEIGHT` for window size.
#    b) `MOVEMENT_SPEED` for how fast the sprite moves.
#    c) `FONT_SIZE` for the win message size.
SCREEN_WIDTH, SCREEN_HEIGHT = 500, 400
MOVEMENT_SPEED = 5
FONT_SIZE = 72
# 3) Initialize pygame using `pygame.init()`.
pygame.init()
# 4) Load the background image `bg.jpg` and scale it to fit the screen size
#    using `pygame.transform.scale(...)`.
background_image = pygame.transform.scale(pygame.image.load('bg.jpg'), (SCREEN_WIDTH, SCREEN_HEIGHT))
# 5) Load the font once using `pygame.font.SysFont("Times New Roman", FONT_SIZE)`.
font = pygame.font.SysFont("Times New Roman", FONT_SIZE)
# 6) Create a class `Sprite` that inherits from `pygame.sprite.Sprite`.
class Sprite(pygame.sprite.Sprite):
# 7) Define the constructor `__init__(self, color, height, width)`:
#    a) Call the parent constructor using `super().__init__()`.
#    b) Create a surface for the sprite using `pygame.Surface([width, height])`.
#    c) Fill the sprite background with "dodgerblue".
#    d) Draw a rectangle of the given `color` on top of the sprite surface.
#    e) Create a rectangle (`self.rect`) to store the sprite’s position using `get_rect()`.
    def __init__(self, colour, height, width):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(pygame.Color('dodgerblue'))
        pygame.draw.rect(self.image, colour, pygame.Rect(0, 0, width, height))
        self.rect = self.image.get_rect()
# 8) Define a method `move(self, x_change, y_change)`:
#    a) Update `self.rect.x` by adding `x_change`.
#    b) Update `self.rect.y` by adding `y_change`.
#    c) Clamp the sprite inside the screen boundaries so it cannot move outside the window.
    def move(self, x_change, y_change):
        self.rect.x = max(min(self.rect.x + x_change, SCREEN_WIDTH - self.rect.width), 0)
        self.rect.y = max(min(self.rect.y + y_change, SCREEN_HEIGHT - self.rect.height), 0)
# 9) Create the game window using `pygame.display.set_mode(...)`
#    and set the title to "Sprite Collision".
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Sprite Collision")
# 10) Create a sprite group `all_sprites = pygame.sprite.Group()` to store and draw sprites.
all_sprites = pygame.sprite.Group()
# 11) Create `sprite1` (black sprite):
#     a) Create the sprite with size 20x30.
#     b) Set its starting position randomly inside the screen.
#     c) Add it to `all_sprites`.
sprite1 = Sprite(pygame.Color('black'), 20, 30)
sprite1.rect.x, sprite1.rect.y = random.randint(0, SCREEN_WIDTH - sprite1.rect.width), random.randint(0, SCREEN_HEIGHT - sprite1.rect.height)
all_sprites.add(sprite1)
# 12) Create `sprite2` (red sprite):
#     a) Create the sprite with size 20x30.
#     b) Set its starting position randomly inside the screen.
#     c) Add it to `all_sprites`.
sprite2 = Sprite(pygame.Color('red'), 20, 30)
sprite2.rect.x, sprite2.rect.y = random.randint(0, SCREEN_WIDTH - sprite2.rect.width), random.randint(0, SCREEN_HEIGHT - sprite2.rect.height)
all_sprites.add(sprite2)
# 13) Initialize game control variables:
#     a) `running = True` to keep the game loop running.
#     b) `won = False` to track if the player has won.
#     c) Create a `clock` object using `pygame.time.Clock()` to control FPS.
running, won = True, False
Clock = pygame.time.Clock()
# 14) Start the main game loop `while running`:
while running:
# 15) Handle events:
#     a) If the user closes the window (`pygame.QUIT`), stop the loop.
#     b) If the user presses the 'X' key, stop the loop.
    for event in pygame.event.get():
        if pygame.event == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_x):
            running = False
# 16) If the game is not won yet (`if not won`):
#     a) Detect arrow key presses using `pygame.key.get_pressed()`.
#     b) Calculate `x_change` and `y_change` based on key presses and speed.
#     c) Move `sprite1` using `sprite1.move(x_change, y_change)`.
    if not won:
        key = pygame.key.get_pressed()
        x_change = (key[pygame.K_RIGHT] - key[pygame.K_LEFT]) * MOVEMENT_SPEED
        y_change = (key[pygame.K_DOWN] - key[pygame.K_UP]) * MOVEMENT_SPEED
        sprite1.move(x_change, y_change)
# 17) Check collision between `sprite1` and `sprite2` using `colliderect()`:
#     a) If they collide, remove `sprite2` from the sprite group.
#     b) Set `won = True`.
        if sprite1.rect.colliderect(sprite2.rect):
            all_sprites.remove(sprite2)
            won = True
# 18) Draw everything:
#     a) Draw the background image using `screen.blit(background_image, (0, 0))`.
#     b) Draw all sprites using `all_sprites.draw(screen)`.
    screen.blit(background_image, (0, 0))
    all_sprites.draw(screen)
# 19) If the player has won:
#     a) Render the text "You win!" using the font.
#     b) Display the text at the center of the screen using `blit`.
    if won:
        win_text = font.render("You Win!", True, pygame.Color('black'))
        screen.blit(win_text, ((SCREEN_WIDTH - win_text.get_width())//2, (SCREEN_HEIGHT - win_text.get_height())//2))
# 20) Update the screen using `pygame.display.flip()`.
    pygame.display.flip()
# 21) Limit the frame rate to 90 FPS using `clock.tick(90)`.
    Clock.tick(90)
# 22) When the game loop ends, close pygame using `pygame.quit()`.
pygame.quit()