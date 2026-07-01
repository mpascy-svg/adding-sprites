# 1) Import the required modules:
import pygame
import random
# a) Import pygame to create the game window and handle sprites/events.
pygame.init()
# b) Import random to generate random colors, directions, and positions.

# 2) Initialize pygame using pygame.init().

# 3) Create two custom event IDs using pygame.USEREVENT:
SPRITE_COLOR_CHANGE_EVENT = pygame.USEREVENT + 1
BACKGROUND_COLOR_CHANGE_EVENT = pygame.USEREVENT + 2
# a) SPRITE_COLOR_CHANGE_EVENT for changing the sprite color.
BLUE = pygame.Color('blue')
LIGHTBLUE = pygame.Color('lightblue')
DARKBLUE = pygame.Color('darkblue')
# b) BACKGROUND_COLOR_CHANGE_EVENT for changing the background color.

# 4) Define color constants using pygame.Color():
yellow = pygame.Color('yellow')
magenta = pygame.Color('magenta')
orange = pygame.Color('orange')
white = pygame.Color('white')
# a) Background colors: BLUE, LIGHTBLUE, DARKBLUE

# b) Sprite colors: YELLOW, MAGENTA, ORANGE, WHITE

class sprite(pygame.sprite.Sprite):
    def __init__(self, color, width, height):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.velocity = [random.choice([-1, 1]), random.choice([-1, 1])]
    def update(self):
     self.rect.move_ip(self.velocity)
     boundary_hit = False
     if self.rect.left < 0 or self.rect.right >= 500:
         self.velocity[0] = -self.velocity[0]
         boundary_hit = True
     if self.rect.top < 0 or self.rect.bottom >= 400:
         self.velocity[1] = -self.velocity[1]
         boundary_hit = True
     if boundary_hit:
        pygame.event.post(pygame.event.Event(SPRITE_COLOR_CHANGE_EVENT))
        pygame.event.post(pygame.event.Event(BACKGROUND_COLOR_CHANGE_EVENT))

    def change_color(self):
        self.image.fill(random.choice([yellow, magenta, orange, white]))


def change_background_color():
   global background_color
   background_color = random.choice([BLUE, LIGHTBLUE, DARKBLUE])

all_sprites = pygame.sprite.Group()
sp1 =sprite(white, 20, 30)
sp1 .rect.x = random.randint(0, 480)
sp1.rect.y = random.randint(0, 370)
all_sprites.add(sp1)


screen = pygame.display.set_mode((500, 400))
pygame.display.set_caption("boundary sprite")

background_color = BLUE
screen.fill(background_color)
exit_game = False
clock = pygame.time.Clock()
while not exit_game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit_game = True
        elif event.type == SPRITE_COLOR_CHANGE_EVENT:
            sp1.change_color()
        elif event.type == BACKGROUND_COLOR_CHANGE_EVENT:
            change_background_color()

all_sprites.update()
screen.fill(background_color)
all_sprites.draw(screen)
pygame.display.flip()
clock.tick(240)

pygame.quit()












































