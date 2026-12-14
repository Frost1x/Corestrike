import pygame 
import pygame_menu as pm

class Settings:
    def __init__(self, screen):
        self.screen = screen
        self.graphics = [("Low", "low"), ("Medium", "medium"), ("High", "high"), ("Ultra High", "ultra high")]
        self.graphicsLevel = "low"

    def setGraphics(self, value, graphics):
        self.graphicsLevel = value[1]

    def displaySettings(self):
        WIDTH, HEIGHT = 800, 600
        settings = pm.Menu(title="Settings", width=WIDTH, height=HEIGHT, theme=pm.themes.THEME_GREEN)
        settings.add.dropselect(title = "Graphics Level", items=self.graphics, dropselect_id="graphics level", default=0, onchange=self.setGraphics)
        settings.add.button(title="Return To Main Menu",  action=pm.events.BACK, align=pm.locals.ALIGN_CENTER)
        settings.mainloop(self.screen)

