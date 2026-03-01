class SceneRenderer:
    def __init__(self, screen, scene):
        self.scene = scene
        self.screen = screen

    def render(self):
        self.screen.fill((0, 0, 0))
        self.scene.render(self.screen)
        for sprite in self.scene.sprites:
            if sprite.display:
                sprite.render(self.screen)
