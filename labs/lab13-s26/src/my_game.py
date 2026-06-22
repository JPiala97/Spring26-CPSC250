"""_____________Code Design_____________
import pygame

class DodgeSquare:
    def __init__(self, screen_size=(1280, 720)):
        self.screen_size = screen_size
        .....
        initialize pygame()
        initialize sounds()
        initialize image()
        initialize screen()()
        .....
        .....
        .....

    def new_game(self):
    .....

    def loop():
    ......

    def event_handler(self):
    .....

    def player_char(self):
    Configures the player's character in-game
    .....

    def move_player_char(self):
    Configures the player's movement in-game
    .....

    def game_over(self):
    .....

if __name__ == '__main__':
    game = DodgeGame()
    game.run()
"""

import pygame
import time, math
from pygame.locals import *
import random


class DodgeSquare:

    #Setting the windows size to 1080p
    def __init__(self, screen_size=(1600, 800)):
        self.screen_size = screen_size

        #Pauses game
        self.pause = False


        # Places thematic background for my game
        self.background = pygame.image.load("images/aliendesert.jpg")
        self.background = pygame.transform.scale(self.background, self.screen_size)

        #Sets my mouse clicks area effect
        self.click_position = (-100, -100)

        #Sets my default mouse position
        self.mouse_position = (0, 0)

        # Initializes pygame
        pygame.init()
        self.screen = pygame.display.set_mode(screen_size)
        pygame.display.set_caption("Welcome To DodgeSquare")
        self.clock = pygame.time.Clock()
        self.running = True

        # Player
        self.player = pygame.Rect(375, 500, 50, 50)
        self.player_speed = 6

        # Enemy
            # List helps loop faster and more enemies than pygame.Rect()
        self.enemies = []
        for difficulty in range(10):
            enemy = {
                "rect": pygame.Rect(
                    random.randint(0, self.screen_size[0] - 50),
                    random.randint(-600, 0),
                    50, 50
                ),

                # Gives specific enemies its own random speed than synchronized speed
                "speed": random.randint(5, 15)

            }

            self.enemies.append(enemy)

        # Game Default State
        self.score = 0
        self.font = pygame.font.SysFont(None, 36)
        self.game_over = False

    def run(self):

        while self.running:
            # FPS Cap
            self.clock.tick(60)

            # updated scoring, points accumalate at 1 per second at 60FPS
            self.score += 1 / 60

            # Creates a loop to run window and GUI for Game
            # pygame.QUIT event
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            #PLAYER MOVEMENT initializes WASD movement
            keys = pygame.key.get_pressed()

            if keys[pygame.K_a] or keys[pygame.K_LEFT]:
                self.player.x -= self.player_speed
            if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
                self.player.x += self.player_speed
            if keys[pygame.K_w] or keys[pygame.K_UP]:
                self.player.y -= self.player_speed
            if keys[pygame.K_s] or keys[pygame.K_DOWN]:
                self.player.y += self.player_speed


            # Obstacles/Enemy movement
                # Moves the obstacle downward frame by frame
            for enemy in self.enemies:
                difficulty_multiplier = min(3, 1 + (self.score / 500))  # tweak this value
                enemy["rect"].y += enemy["speed"] * difficulty_multiplier
                # Checks if the obstacle has gone past the bottom of the screen
                if enemy["rect"].top > self.screen_size[1]:
                    # If so moves enemy back to the top (respawn)
                    enemy["rect"].y = random.randint(-800, -50)
                    # Random respawn x-position for enemy
                    enemy["rect"].x = random.randint(0, self.screen_size[0] - enemy["rect"].width)

            # Checks fort Collision
            for enemy in self.enemies:
                if self.player.colliderect(enemy["rect"]):
                    print("Game Over!")
                    #Stops the game loop
                    self.running = False

            # Placing background image per frame
            self.screen.blit(self.background, (0,0))
                # Green square for player 255 in middle for full intensity of R'G'B
            pygame.draw.rect(self.screen, (0, 255, 0), self.player)
                # Red Square for enemy/obstacles 255 in first digit for 'R'GB
            for enemy in self.enemies:
                pygame.draw.rect(self.screen, (255, 0, 0), enemy["rect"])

            # Visualizes score in window
            score_text = self.font.render(f"Score: {int(self.score)}", True, (255, 255, 255))
            self.screen.blit(score_text, (10, 10))

            pygame.display.flip()

        pygame.quit()



                    
if __name__ == "__main__":
    game = DodgeSquare()
    game.run()











"""Sources: 

Youtube: 
https://www.youtube.com/watch?v=y9VG3Pztok8&t=171s

Youtube (Starfield Game):
https://www.youtube.com/watch?v=QtYTy_hlppg
ddd
Personal Repo: 
https://student-gitlab.sec.cnu.edu/

Pygame Documentation: 
https://www.pygame.org/docs/ref/draw.html

Background Photos: 
https://www.freepik.com/free-photos-vectors/2d-game-space/2#uuid=b4e03ec4-6ef6-4b3a-b610-0709a0093e69

"""