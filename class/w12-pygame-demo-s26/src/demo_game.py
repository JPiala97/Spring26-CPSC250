import pygame
import math
from pygame.locals import *
import random


class DemoGame:

    def __init__(self, screen_size=(1280, 720)):
        self.screen_size = screen_size
        self.circle_radius = 75
        self.circle_position = (250, 250)
        pass

        pygame.init()
        self.screen = pygame.display.set_mode(screen_size)
        pygame.display.set_caption("My Second Game")

        self.white = (255, 255, 255)
        self.cnu_blue = (0, 44, 118)
        self.black = (0, 0 ,0)
        self.score = 0


    def loop(self):
        pass  # @todo - follow along and fix this in class

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                print("Quitting The Game")
                pygame.quit()
                exit()
            if event.type == MOUSEBUTTONDOWN:
                self.click_position = pygame.mouse.get_pos()
                deltax = self.click_position[0] - self.circle_position[0]
                deltay = self.click_position[1] - self.circle_position[1]
                click_distance = math.sqrt(deltax ** 2 + deltay ** 2)

                if click_distance < self.circle_radius:
                    self.score += 1
                    print(f"hit! {self.score}")
                    self.click_position()

                else:
                    print("missed")

            self.screen.fill(self.white)
            pygame.draw.circle(self.screen, self.cnu_blue, self.circle_radius, self.circle_position)
            score_string = f"Score: {self.score}"
            screen_position = (self.screen_size[0] * 0.75, self.screen_size[1] * 0.75)
            self.screen.blit(pygame.font.SysFont('event', 48).render(score_string, True, self.black, screen_position))
            pygame.display.update()


    def new_circle(self):
        #Randomly generate circle position and radius
        self.circle_position = (random.random()*self.screen_size[0],
                                random.random()*self.screen_size[1])
        self.circle_radius = random.randint(10, 75)  # Make min smaller later


    def run(self):
        while True:
            self.loop()


if __name__ == '__main__':
    game = DemoGame((800, 600))
    game.run()
