from Buttons import Button
import pygame
pygame.init()

WIN = pygame.display.set_mode((500, 500))
b = Button((250,250), "Test", onPress=lambda: exec("Button.id = 1"))

run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:run = False
        elif event.type in (pygame.MOUSEBUTTONDOWN, pygame.MOUSEBUTTONUP):
            Button.updateAll(pygame.mouse.get_pos(), event.type, event.button, Button.id)
    
    WIN.fill((0,0,0))
    b.draw(WIN, Button.id)
    pygame.display.update()

pygame.quit()