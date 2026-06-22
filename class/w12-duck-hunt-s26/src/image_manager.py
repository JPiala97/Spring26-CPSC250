import pygame


class ImageManager:

    def __init__(self):
        self.load_images()



    def load_images(self):

        pygame.image.load("images/background.png")
        pygame.image.load("images/sight.gif")
        pygame.image.load("images/dog.gif")
        pygame.image.load("images/greenduck.gif")

        # Optimize images for faster drawing
        self.background.convert()
        self.sight.convert()
        self.dog.convert()
        self.duck.convert()

        self.duck_rect = self.duck.get_rect()
        self.sight_rect = self.sight.get_rect()
        self.dog_rect = self.dog.get_rect()


    def __str__(self):
        return "Instance manages images in duck hunt to game"
