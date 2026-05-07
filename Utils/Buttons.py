from cmath import e
import pygame
pygame.init()

class Button:
    instances = []
    id = 0
    def __init__(self, pos, text, bgcolor=(255,255,255), fgcolor=(0,0,0), font="freesansbold.ttf", fontsize=32, centered=True, id=0, onPress=lambda: print("no function"), onRelease=lambda: print("no function"), allowedInputs=[1, 3]):
        self.text = text
        self.fgcolor = fgcolor
        self.bgcolor = bgcolor
        self.font = pygame.font.Font(font, fontsize)
        self.pyText = self.font.render(self.text, True, self.fgcolor, self.bgcolor)
        
        self.rect = self.pyText.get_rect()
        self.changePos(pos)

        self.isPressed = False
        self.onPress = onPress
        self.onRelease = onRelease

        self.allowedInputs = allowedInputs

        self.id = id
        self.instances.append(self)
    
    def changePos(self, pos):
        self.rect.centerx, self.rect.centery = pos
    
    def draw(self, win, id):
        if self.id == id:win.blit(self.pyText, self.rect)
    
    def update(self, mousePos, button, id=0):
        if self.id == id:
            if self.rect.collidepoint(mousePos) and button in self.allowedInputs:
                self.isPressed = True
    
    def updateAll(mousePos, event, button, id=0):
        if event == pygame.MOUSEBUTTONDOWN:
            for i in Button.instances:
                i.update(mousePos, button, id)
                if i.isPressed:i.onPress()
        elif event == pygame.MOUSEBUTTONUP:
            for i in Button.instances:
                if i.isPressed:
                    i.isPressed = False
                    i.onRelease()
    
    
    # def unpressAll():
    #     for i in Button.instances:
    #         i.isPressed = False
    
    # def onPress(self, mousePos):
    #     if self.rect.collidepoint(mousePos):
