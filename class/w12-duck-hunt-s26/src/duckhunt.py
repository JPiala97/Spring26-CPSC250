import pygame
import time, math
from pygame.locals import *
import random
from src.image_manager import ImageManager
from src.sound_manager import SoundManager

"""
    This is the main class for the game.
    It handles the main game loop and the game state.
"""

class DuckHunt:

    def __init__(self, screensize= (1200, 768) ):
        self.verbose = True
        self.screensize = screensize

        pygame.init()

        self.black, self.white = (0,0,0) , (255,255,255)
        self.screenrect = pygame.Rect(0,0,self.screensize[0],self.screensize[1])

        pygame.display.set_caption("Duck Hunt")

        self.screen = pygame.display.set_mode(self.screensize)
        self.images = ImageManager()
        self.sounds = SoundManager()
        self.mouse_position = (0,0)
        self.click_position = (-100, -100)

        self.shell, self.capacity, self.reloading_time = 3,3,0
        self.is_reloading , self.is_game_over = False, False

        self.duck_position = 0,0

        self.new_game()

    def new_game(self):
        self.score = 0
        self.duck_velocity = 1
        self.duck_angle = -math.radians(60)
        self.is_alive = False

        self.new_duck()
        self.lives = 3
        self.is_game_over = False

    def new_duck(self):
        self.is_alive = True
        x = int(self.screensize[0]*.2)
        y = int(self.screensize[1]*.66)

        if random.randint(0,2) == 0:
            self.duck_angle = -math.radians(random.randint(5,35))
        else:
            x = int(self.screensize[0]*.8)
            self.duck_angle = -math.radians(random.randint(145,175))

        self.duck_position = x,y
        self.images_duck_rect.center = self.duck_posn

        if self.verbose:
            print(f"Duck center: {self.images.duck_rect.center}")

    def move_duck(self):
        x = self.duck_position[0] + self.duck_velocity * math.cos(self.duck_angle)
        y = self.duck_position[1] + self.duck_velocity * math.sin(self.duck_angle)

        self.duck_position = x,y
        self.images.duck_rect.center = self.duck_position
        if not self.screenrect.colliderect(self.images.duck_rect):
            self.lives = -1
            if self.lives > 0 and not self.is_game_over:
                self.new_duck()

    def loop(self):
        self.handle_events()
        pygame.mouse.set_visible()
        if self.lives <= 0 and not self.is_game_over:
            self.game_over()
        elif not self.is_alive:
            self.new_duck()
        elif not self.is_game_over:
            self.move_duck()

        self.handle_reloading()


    def handle_reloading(self):
        if self.is_reloading:
            if self.relaoding_time > 0:
                self.reloading_time -= 1
            else:
                self.sounds.racking.play()
                self.shells = self.capacity
                self.is_reloading = False




    def handle_events(self):
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                exit()
            elif event.type == MOUSEMOTION:
                self.mouse_position = pygame.mouse.get_pos()
                self.images.sight_rect.center = self.mouse_position

            elif event.type == MOUSEBUTTONDOWN:
                self.click_position = pygame.mouse.get_pos()
                print(f"fire at {self.click_position}")

            elif event.type == KEYDOWN:
                print(f'Key"{pygame.key.name(event.key)}"({event.key}) {event}')

    def fire(self):
        if self.shells >  0 and not self.is_reloading:
            self.sounds.blast.play()
            self.shells -= 1
            if self.images.duck_rect.colliderect(self.images.sight_rect):
                self.score += 1
                self.duck_velocity *= 1
                self.new_duck()

        else:
            self.sounds.click.play()




    def run(self):
        while True:
            self.loop()

if __name__ == "__main__":
    game = DuckHunt()
    game.run()