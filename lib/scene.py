
import pygame

class Scene:
    
    def __init__(self, width, height, main_loop_interval, update_loop_interval):
        
        self.sprites = []
        self.width = width
        self.height = height
        self.offset = [0, 0]
        
        
        self.fill_colour = (0, 0, 0, 0)
        self.stroke_colour = (0, 0, 0, 0)
        
        self.main_loop_interval = main_loop_interval
        self.update_loop_interval = update_loop_interval
        self.loop_counter = 0
        self.interval_ratio = update_loop_interval / main_loop_interval
        
    def update(self):
        if self.loop_counter % self.interval_ratio != 0:
            self.loop_counter += 1
            return
        for sprite in self.sprites:
            sprite.update()
        self.loop_counter += 1

    def render(self, destination):
        rect = pygame.rect.Rect(self.offset[0], self.offset[1], self.width, self.height)
        pygame.draw.rect(destination, self.fill_colour, rect, 0)
        pygame.draw.rect(destination, self.stroke_colour, rect, 1)